#!/usr/bin/env python3
"""Convert video format, resolution, or codec."""
import argparse
import os
import subprocess
import sys


def convert(input_path, output_path, resolution=None, crf=24, preset="medium",
            codec="libx264", audio_bitrate="128k"):
    """Convert a video file."""
    cmd = ["ffmpeg", "-y", "-i", input_path]

    vf_parts = []
    if resolution:
        vf_parts.append(f"scale={resolution}:flags=lanczos")
    if vf_parts:
        cmd.extend(["-vf", ",".join(vf_parts)])

    cmd.extend([
        "-c:v", codec,
        "-preset", preset,
        "-crf", str(crf),
        "-c:a", "aac",
        "-b:a", audio_bitrate,
        "-movflags", "+faststart",
        output_path,
    ])

    print(f"Converting: {input_path} → {output_path}")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)

    if os.path.exists(output_path) and os.path.getsize(output_path) > 1000:
        mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"OK: {output_path} ({mb:.1f} MB)")
        return True
    else:
        print(f"FAILED: {result.stderr[-300:]}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Convert video format")
    parser.add_argument("--input", required=True, help="Input video file")
    parser.add_argument("--output", required=True, help="Output file path")
    parser.add_argument("--resolution", default=None,
                        help="Resolution (e.g. 1080x1920 or 1920x1080)")
    parser.add_argument("--crf", type=int, default=24, help="CRF quality (18-28, lower=better)")
    parser.add_argument("--preset", default="medium",
                        help="Encoding preset (ultrafast/fast/medium/slow)")
    args = parser.parse_args()

    if not convert(args.input, args.output, args.resolution, args.crf, args.preset):
        sys.exit(1)


if __name__ == "__main__":
    main()