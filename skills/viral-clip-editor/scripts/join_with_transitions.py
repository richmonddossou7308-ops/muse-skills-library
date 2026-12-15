#!/usr/bin/env python3
"""Join multiple clips with transitions into a single video."""
import argparse
import json
import os
import subprocess
import sys
import tempfile


TRANSITIONS = {
    "none": {
        "description": "Hard cut, no re-encode of transitions. Fastest option.",
        "needs_reencode": False,
    },
    "fade": {
        "description": "Quick crossfade between clips (default).",
        "needs_reencode": True,
        "xfade_duration": 0.5,
    },
    "dip_black": {
        "description": "Brief black dip between clips.",
        "needs_reencode": True,
        "xfade_duration": 0.4,
    "transition": "fadeblack",
    },
    "dip_white": {
        "description": "Brief white flash between clips.",
        "needs_reencode": True,
        "xfade_duration": 0.4,
        "transition": "fadewhite",
    },
    "wipe_left": {
        "description": "Wipe transition from right to left.",
        "needs_reencode": True,
        "xfade_duration": 0.5,
        "transition": "wipeleft",
    },
    "slide_left": {
        "description": "Slide transition.",
        "needs_reencode": True,
        "xfade_duration": 0.5,
        "transition": "slideleft",
    },
}


def join_clips(clip_paths, output_path, transition="fade", duration=0.5):
    """Join clips with a transition."""
    if len(clip_paths) < 2:
        print("Need at least 2 clips to join")
        return False

    t_info = TRANSITIONS.get(transition, TRANSITIONS["fade"])
    xfade_dur = t_info.get("xfade_duration", duration)
    transition_type = t_info.get("transition", "fade")

    if transition == "none":
        # Simple concat (no re-encode)
        concat_file = output_path + ".concat.txt"
        with open(concat_file, "w") as f:
            for path in clip_paths:
                # Escape single quotes in path
                escaped = path.replace("'", "'\\''")
                f.write(f"file '{escaped}'\n")

        cmd = [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0",
            "-i", concat_file,
            "-c", "copy",
            "-movflags", "+faststart",
            output_path,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        os.remove(concat_file)
        return os.path.exists(output_path) and os.path.getsize(output_path) > 1000

    # xfade filter chain
    # Build up: input0 xfade input1 → intermediate xfade input2 → ...
    n = len(clip_paths)

    # Build input arguments
    inputs = []
    for path in clip_paths:
        inputs.extend(["-i", path])

    # Build complex filter
    # We need to calculate offsets for each xfade
    # First, get duration of each clip
    durations = []
    for path in clip_paths:
        probe = subprocess.run(
            ["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
             "-of", "csv=p=0", path],
            capture_output=True, text=True, timeout=30
        )
        dur = float(probe.stdout.strip())
        durations.append(dur)

    # Build xfade chain
    filter_parts = []
    # Track accumulated offset
    # For n clips, we need n-1 xfade operations
    offset = durations[0] - xfade_dur

    if n == 2:
        filter_parts.append(
            f"[0:v][1:v]xfade=transition={transition_type}:duration={xfade_dur}:offset={offset:.3f}[v]"
        )
        filter_parts.append(
            f"[0:a][1:a]acrossfade=d={xfade_dur}[a]"
        )
    else:
        # Chain: [0:v][1:v]xfade→[vt0], [vt0][2:v]xfade→[vt1], ...
        prev_v = "0:v"
        prev_a = "0:a"
        for i in range(1, n):
            next_v = f"{i}:v"
            next_a = f"{i}:a"

            if i < n - 1:
                out_v = f"vt{i}"
                out_a = f"at{i}"
            else:
                out_v = "v"
                out_a = "a"

            filter_parts.append(
                f"[{prev_v}][{next_v}]xfade=transition={transition_type}"
                f":duration={xfade_dur}:offset={offset:.3f}[{out_v}]"
            )
            filter_parts.append(
                f"[{prev_a}][{next_a}]acrossfade=d={xfade_dur}[{out_a}]"
            )

            prev_v = out_v
            prev_a = out_a
            if i < n - 1:
                offset += durations[i] - xfade_dur

    filter_complex = ";".join(filter_parts)

    cmd = [
        "ffmpeg", "-y",
        *inputs,
        "-filter_complex", filter_complex,
        "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-preset", "ultrafast", "-crf", "26",
        "-c:a", "aac", "-b:a", "96k",
        "-movflags", "+faststart",
        output_path,
    ]

    print(f"Joining {n} clips with '{transition}' transition...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)

    if os.path.exists(output_path) and os.path.getsize(output_path) > 10000:
        mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"OK: {output_path} ({mb:.1f} MB)")
        return True
    else:
        print(f"FAILED. stderr: {result.stderr[-500:]}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Join clips with transitions")
    parser.add_argument("--clips", nargs="+", required=True, help="Clip files to join")
    parser.add_argument("--output", required=True, help="Output file path")
    parser.add_argument("--transition", default="fade",
                        choices=list(TRANSITIONS.keys()),
                        help="Transition type")
    parser.add_argument("--transition-duration", type=float, default=0.5,
                        help="Transition duration in seconds")
    args = parser.parse_args()

    # Sort clips by filename for consistent ordering
    sorted_clips = sorted(args.clips)
    print(f"Clips to join ({len(sorted_clips)}):")
    for c in sorted_clips:
        print(f"  {os.path.basename(c)}")

    ok = join_clips(sorted_clips, args.output, args.transition, args.transition_duration)
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()