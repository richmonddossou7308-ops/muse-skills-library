#!/usr/bin/env python3
"""
Cut clips from video with smart cropping and phrase-synced captions.
Each clip is extracted, cropped to 9:16, upscaled to 1080x1920, and
gets burned-in captions synced to the Whisper transcript.
"""
import argparse
import json
import os
import subprocess
import sys
import gc


# ── Caption Styles ──
STYLES = {
    "viral": {
        "fontsize": 40,
        "active_color": "#FFD700",
        "base_color": "white",
        "backdrop": "black@0.55",
        "backdrop_h": 300,
        "shadow_x": 2,
        "shadow_y": 2,
        "font": "DejaVuSans-Bold",
        "max_chars_per_line": 45,
    },
    "clean": {
        "fontsize": 36,
        "active_color": "#FFFFFF",
        "base_color": "#CCCCCC",
        "backdrop": "black@0.40",
        "backdrop_h": 250,
        "shadow_x": 1,
        "shadow_y": 1,
        "font": "DejaVuSans",
        "max_chars_per_line": 50,
    },
    "minimal": {
        "fontsize": 34,
        "active_color": "#FFFFFF",
        "base_color": "#AAAAAA",
        "backdrop": "black@0.30",
        "backdrop_h": 220,
        "shadow_x": 1,
        "shadow_y": 1,
        "font": "DejaVuSans",
        "max_chars_per_line": 55,
    },
    "bold": {
        "fontsize": 46,
        "active_color": "#00E5FF",
        "base_color": "white",
        "backdrop": "black@0.65",
        "backdrop_h": 340,
        "shadow_x": 3,
        "shadow_y": 3,
        "font": "DejaVuSans-Bold",
        "max_chars_per_line": 40,
    },
}

# Font paths
FONT_MAP = {
    "DejaVuSans-Bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "DejaVuSans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "LiberationSans-Bold": "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
}


def find_font(style_font):
    """Find the font file, with fallbacks."""
    # Try exact match
    if style_font in FONT_MAP and os.path.exists(FONT_MAP[style_font]):
        return FONT_MAP[style_font]
    # Try bold version
    for name, path in FONT_MAP.items():
        if os.path.exists(path):
            return path
    # System fallback
    return "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def words_to_phrases(words, max_chars=45):
    """Group words into readable phrases that fit on one line."""
    phrases = []
    current = []
    char_count = 0
    for w in words:
        wlen = len(w["word"].strip())
        if current and char_count + wlen > max_chars:
            phrases.append(current)
            current = [w]
            char_count = wlen
        else:
            current.append(w)
            char_count += wlen + 1
    if current:
        phrases.append(current)
    return phrases


def build_caption_filters(words, clip_start, style):
    """
    Build ffmpeg drawtext filters for phrase-synced captions.
    Shows 2 lines at a time. Active phrase in accent color, base in white.
    """
    phrases = words_to_phrases(words, style["max_chars_per_line"])
    if not phrases:
        return []

    filters = []
    font = find_font(style["font"])
    fs = style["fontsize"]
    active_col = style["active_color"]
    base_col = style["base_color"]
    sx, sy = style["shadow_x"], style["shadow_y"]

    # Pair phrases into pages (2 lines per page)
    pages = []
    for i in range(0, len(phrases), 2):
        page = [phrases[i]]
        if i + 1 < len(phrases):
            page.append(phrases[i + 1])
        pages.append(page)

    for page_idx, page in enumerate(pages):
        # Page timing
        first_w = page[0][0]
        last_w = page[-1][-1]
        t0 = max(0, first_w["start"] - clip_start - 0.15)
        t1 = last_w["end"] - clip_start + 0.5
        page_en = f"between(t,{t0:.2f},{t1:.2f})"

        for line_idx, phrase in enumerate(page):
            text = " ".join(w["word"].strip() for w in phrase)
            # Escape single quotes for ffmpeg
            text = text.replace("'", "'\\''")
            if not text.strip():
                continue

            # Line timing
            lt0 = max(0, phrase[0]["start"] - clip_start - 0.1)
            lt1 = phrase[-1]["end"] - clip_start + 0.3
            line_en = f"between(t,{lt0:.2f},{lt1:.2f})"

            y_pos = 1920 - int(style["backdrop_h"] * 0.55) + line_idx * (fs + 10)

            # White/base text
            filters.append(
                f"drawtext=fontfile={font}:text='{text}'"
                f":fontsize={fs}:fontcolor={base_col}"
                f":x=(w-text_w)/2:y={y_pos}"
                f":enable='{page_en}*{line_en}'"
                f":shadowcolor=black:shadowx={sx}:shadowy={sy}"
            )

            # Accent highlighted text (visible while words are spoken)
            ht0 = phrase[0]["start"] - clip_start
            ht1 = phrase[-1]["end"] - clip_start + 0.15
            hl_en = f"between(t,{ht0:.2f},{ht1:.2f})"
            filters.append(
                f"drawtext=fontfile={font}:text='{text}'"
                f":fontsize={fs}:fontcolor={active_col}"
                f":x=(w-text_w)/2:y={y_pos}"
                f":enable='{page_en}*{hl_en}'"
            )

    return filters


def cut_single_clip(video_path, clip_info, crop_info, style, output_path):
    """Cut a single clip with crop + captions."""
    ts = clip_info["start"]
    te = clip_info["end"]
    words = clip_info.get("words", [])
    cx = crop_info["crop_x"]
    cw = crop_info["crop_w"]
    ch = crop_info["crop_h"]

    # Base filters: crop + scale + backdrop
    vf_parts = [
        f"crop={cw}:{ch}:{cx}:0",
        "scale=1080:1920:flags=lanczos",
        f"drawbox=x=0:y=h-{style['backdrop_h']}:w=iw:h={style['backdrop_h']}:color={style['backdrop']}:t=fill",
    ]

    # Add captions
    caption_filters = build_caption_filters(words, ts, style)
    vf_parts.extend(caption_filters)

    vf = ",".join(vf_parts)

    cmd = [
        "ffmpeg", "-y",
        "-ss", str(ts), "-to", str(te),
        "-i", video_path,
        "-vf", vf,
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-crf", "26",
        "-threads", "1",
        "-c:a", "aac",
        "-b:a", "96k",
        "-movflags", "+faststart",
        output_path,
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)

    if os.path.exists(output_path) and os.path.getsize(output_path) > 10000:
        mb = os.path.getsize(output_path) / (1024 * 1024)
        return True, mb
    else:
        return False, 0


def main():
    parser = argparse.ArgumentParser(description="Cut clips with captions")
    parser.add_argument("--input", required=True, help="Input video file")
    parser.add_argument("--plan", required=True, help="Clip plan JSON")
    parser.add_argument("--crops", required=True, help="Crop data JSON")
    parser.add_argument("--output-dir", required=True, help="Output directory")
    parser.add_argument("--style", default="viral", choices=list(STYLES.keys()),
                        help="Caption style")
    parser.add_argument("--prefix", default="Clip", help="Output filename prefix")
    args = parser.parse_args()

    with open(args.plan) as f:
        clip_plan = json.load(f)
    with open(args.crops) as f:
        crop_data = json.load(f)

    os.makedirs(args.output_dir, exist_ok=True)
    style = STYLES[args.style]

    # Build crop lookup
    crop_lookup = {c["clip_num"]: c for c in crop_data}

    results = []
    for clip_info in clip_plan:
        num = clip_info["clip_num"]
        name = clip_info.get("name", f"clip_{num}")
        label = clip_info.get("label", name)
        crop = crop_lookup.get(num, {"crop_x": 0, "crop_w": 405, "crop_h": 720})

        out_file = os.path.join(args.output_dir, f"{args.prefix}{num}_{name}.mp4")

        print(f"\nClip {num}: {label} [{clip_info['start']:.1f}-{clip_info['end']:.1f}s]")
        print(f"  Crop x={crop['crop_x']} | Words: {len(clip_info.get('words', []))}")

        ok, mb = cut_single_clip(args.input, clip_info, crop, style, out_file)

        if ok:
            print(f"  OK: {mb:.1f} MB → {out_file}")
            results.append(out_file)
        else:
            print(f"  FAILED: {out_file}")

        gc.collect()

    # Save results list
    results_path = os.path.join(args.output_dir, "clips.json")
    with open(results_path, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n{len(results)}/{len(clip_plan)} clips created")
    print(f"Results: {results_path}")


if __name__ == "__main__":
    main()