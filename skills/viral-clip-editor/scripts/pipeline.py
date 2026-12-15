#!/usr/bin/env python3
"""
Viral Clip Editor — Full Pipeline Orchestrator
Downloads (optional) → Transcribes → Analyzes → Crops → Cuts → Captions → Joins (optional)

Usage:
  python3 pipeline.py --input video.mp4 --output-dir ./output --num-clips 5
  python3 pipeline.py --url "https://youtube.com/..." --output-dir ./output
  python3 pipeline.py --input video.mp4 --output-dir ./output --join --join-transition fade
"""
import argparse
import json
import os
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def run_step(description, cmd_args):
    """Run a script step and report result."""
    print(f"\n{'='*60}")
    print(f"STEP: {description}")
    print(f"{'='*60}")

    result = subprocess.run(
        [sys.executable] + cmd_args,
        capture_output=True, text=True, timeout=1200
    )

    if result.stdout:
        # Print last 20 lines of stdout
        lines = result.stdout.strip().split("\n")
        for line in lines[-20:]:
            print(f"  {line}")

    if result.returncode != 0 and result.stderr:
        err_lines = result.stderr.strip().split("\n")
        print(f"  STDERR (last 5):")
        for line in err_lines[-5:]:
            print(f"    {line}")

    return result.returncode == 0


def check_deps():
    """Verify all dependencies are available."""
    print("Checking dependencies...")
    deps_ok = True

    # ffmpeg
    r = subprocess.run(["ffmpeg", "-version"], capture_output=True, timeout=10)
    if r.returncode != 0:
        print("  MISSING: ffmpeg")
        deps_ok = False
    else:
        print("  OK: ffmpeg")

    # Python packages
    for pkg in ["faster_whisper", "cv2"]:
        try:
            __import__(pkg)
            print(f"  OK: {pkg}")
        except ImportError:
            print(f"  MISSING: {pkg}")
            if pkg == "faster_whisper":
                print("    Install: pip install --break-system-packages faster-whisper")
            elif pkg == "cv2":
                print("    Install: pip install --break-system-packages opencv-python-headless")
            deps_ok = False

    # yt-dlp (optional)
    try:
        r = subprocess.run(["yt-dlp", "--version"], capture_output=True, timeout=10)
        if r.returncode != 0:
            print("  OPTIONAL: yt-dlp (install for URL support)")
        else:
            print("  OK: yt-dlp")
    except FileNotFoundError:
        print("  OPTIONAL: yt-dlp (install for URL support)")

    # Fonts
    r = subprocess.run(
        ["fc-list", "-f", "%{file}\n"],
        capture_output=True, text=True, timeout=10
    )
    if "DejaVu" in r.stdout:
        print("  OK: DejaVu fonts (for captions)")
    else:
        print("  WARNING: DejaVu fonts not found, captions may look different")

    return deps_ok


def main():
    parser = argparse.ArgumentParser(
        description="Viral Clip Editor — Full Pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # From local file, 5 clips, viral style
  python3 pipeline.py --input video.mp4 --output-dir ./out --num-clips 5 --style viral

  # From YouTube URL, join into recap
  python3 pipeline.py --url "https://youtube.com/watch?v=..." --output-dir ./out --join

  # Custom clip selection (model reads transcript and picks moments)
  python3 pipeline.py --input podcast.mp4 --output-dir ./out --num-clips 3 --style bold
        """
    )

    # Input sources
    parser.add_argument("--input", help="Local video file path")
    parser.add_argument("--url", help="Video URL (YouTube, Twitter/X, etc.)")

    # Output
    parser.add_argument("--output-dir", required=True, help="Output directory")

    # Clip selection
    parser.add_argument("--num-clips", type=int, default=5,
                        help="Number of clips to extract (default: 5)")
    parser.add_argument("--clip-min-duration", type=float, default=15,
                        help="Minimum clip duration in seconds (default: 15)")
    parser.add_argument("--clip-max-duration", type=float, default=60,
                        help="Maximum clip duration in seconds (default: 60)")

    # Style
    parser.add_argument("--style", default="viral",
                        choices=["viral", "clean", "minimal", "bold"],
                        help="Caption style (default: viral)")

    # Transcription
    parser.add_argument("--whisper-model", default="base.en",
                        help="Whisper model name (default: base.en)")
    parser.add_argument("--language", default=None,
                        help="Language code (default: auto-detect)")

    # Crop
    parser.add_argument("--crop-method", default="auto",
                        choices=["auto", "motion", "center"],
                        help="Crop analysis method (default: auto)")

    # Joining
    parser.add_argument("--join", action="store_true",
                        help="Join all clips into one recap video")
    parser.add_argument("--join-transition", default="fade",
                        choices=["none", "fade", "dip_black", "dip_white",
                                 "wipe_left", "slide_left"],
                        help="Transition between joined clips")

    # Format
    parser.add_argument("--resolution", default="1080x1920",
                        help="Output resolution (default: 1080x1920 for 9:16)")
    parser.add_argument("--horizontal", action="store_true",
                        help="Output horizontal (16:9) instead of vertical")

    args = parser.parse_args()

    # ── Validate ──
    if not args.input and not args.url:
        parser.error("Either --input or --url is required")
    if args.input and not os.path.exists(args.input):
        parser.error(f"Input file not found: {args.input}")

    os.makedirs(args.output_dir, exist_ok=True)
    workdir = os.path.join(args.output_dir, "workdir")
    os.makedirs(workdir, exist_ok=True)

    # ── Check dependencies ──
    if not check_deps():
        print("\nERROR: Missing dependencies. Install them and retry.")
        sys.exit(1)

    # ── Determine video path ──
    video_path = args.input
    if args.url:
        video_path = os.path.join(workdir, "source.mp4")
        ok = run_step("Download video", [
            os.path.join(SCRIPT_DIR, "download.py"),
            "--url", args.url,
            "--output", video_path,
        ])
        if not ok:
            print("ERROR: Download failed")
            sys.exit(1)

    # ── Step 1: Transcribe ──
    ok = run_step("Transcribe audio (Whisper)", [
        os.path.join(SCRIPT_DIR, "transcribe.py"),
        "--input", video_path,
        "--output-dir", workdir,
        "--model", args.whisper_model,
        "--language", args.language or "en",
    ])
    if not ok:
        print("ERROR: Transcription failed")
        sys.exit(1)

    # ── Step 2: Analyze transcript → clip plan ──
    # The model using this skill should have already created clip_plan.json
    # by analyzing the transcript. If not, the pipeline stops here with guidance.
    plan_path = os.path.join(workdir, "clip_plan.json")
    if not os.path.exists(plan_path):
        print(f"\n{'='*60}")
        print("CLIP PLAN NEEDED")
        print(f"{'='*60}")
        print(f"""
The transcript is at: {workdir}/transcript.json

Read it and create a clip plan with {args.num_clips} clips.
Each clip needs: clip_num, name, label, start, end, reason, words[]

Save to: {plan_path}

Rules for clip selection:
- {args.clip_min_duration}-{args.clip_max_duration}s per clip
- First clip MUST be a strong hook
- Each clip should be self-contained and tell a mini-story
- Prefer segments with high info density and emotional resonance
- Include the 'words' array (from transcript segments in that time range)

Once you create clip_plan.json, re-run this pipeline to continue.
""")
        sys.exit(0)

    # ── Step 3: Smart crop analysis ──
    crop_path = os.path.join(workdir, "crop_data.json")

    if args.horizontal:
        # No crop needed for horizontal
        print("\nHorizontal mode — skipping crop analysis")
        with open(plan_path) as f:
            plan = json.load(f)

        # Get video dimensions
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height", "-of", "csv=s=x:p=0", video_path],
            capture_output=True, text=True, timeout=10
        )
        w, h = probe.stdout.strip().split("x")
        w, h = int(w), int(h)

        crops = []
        for clip in plan:
            crops.append({
                "clip_num": clip["clip_num"],
                "name": clip.get("name", ""),
                "crop_x": 0, "crop_y": 0,
                "crop_w": w, "crop_h": h,
                "method": "none",
            })
        with open(crop_path, "w") as f:
            json.dump(crops, f, indent=2)
    else:
        # Get target crop width from resolution
        target_w = int(args.resolution.split("x")[0])
        # For 1080x1920 from 1280x720 source: 405px wide crop
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height", "-of", "csv=s=x:p=0", video_path],
            capture_output=True, text=True, timeout=10
        )
        src_w, src_h = probe.stdout.strip().split("x")
        aspect = int(src_h) / int(src_w)  # source aspect
        target_h = int(src_h)
        target_w = int(target_h / (1920 / 1080))  # maintain source height, calc width for 9:16

        run_step("Smart crop analysis (OpenCV)", [
            os.path.join(SCRIPT_DIR, "smart_crop.py"),
            "--input", video_path,
            "--plan", plan_path,
            "--output", crop_path,
            "--target-width", str(target_w),
            "--method", args.crop_method,
        ])

    # ── Step 4: Cut clips with captions ──
    clips_dir = os.path.join(args.output_dir, "clips")
    os.makedirs(clips_dir, exist_ok=True)

    run_step("Cut clips with captions", [
        os.path.join(SCRIPT_DIR, "cut_and_caption.py"),
        "--input", video_path,
        "--plan", plan_path,
        "--crops", crop_path,
        "--output-dir", clips_dir,
        "--style", args.style,
    ])

    # ── Step 5: Join (optional) ──
    if args.join:
        clips_json = os.path.join(clips_dir, "clips.json")
        if os.path.exists(clips_json):
            with open(clips_json) as f:
                clip_files = json.load(f)

            recap_path = os.path.join(args.output_dir, "Recap.mp4")
            run_step(f"Join clips → Recap (transition: {args.join_transition})", [
                os.path.join(SCRIPT_DIR, "join_with_transitions.py"),
                "--clips", *clip_files,
                "--output", recap_path,
                "--transition", args.join_transition,
            ])

    # ── Done ──
    print(f"\n{'='*60}")
    print("PIPELINE COMPLETE")
    print(f"{'='*60}")
    print(f"  Output: {args.output_dir}")
    if os.path.exists(os.path.join(args.output_dir, "clips")):
        for f in sorted(os.listdir(os.path.join(args.output_dir, "clips"))):
            if f.endswith(".mp4"):
                path = os.path.join(args.output_dir, "clips", f)
                mb = os.path.getsize(path) / (1024 * 1024)
                print(f"  clips/{f} ({mb:.1f} MB)")
    recap = os.path.join(args.output_dir, "Recap.mp4")
    if os.path.exists(recap):
        mb = os.path.getsize(recap) / (1024 * 1024)
        print(f"  Recap.mp4 ({mb:.1f} MB)")


if __name__ == "__main__":
    main()