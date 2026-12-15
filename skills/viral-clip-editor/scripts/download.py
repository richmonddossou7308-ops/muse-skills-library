#!/usr/bin/env python3
"""Download videos from URLs using yt-dlp."""
import argparse
import subprocess
import sys
import os

def download(url, output, format_id=None):
    """Download a video from a URL using yt-dlp."""
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)

    cmd = ["yt-dlp", "-f", format_id or "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
           "--merge-output-format", "mp4",
           "--concurrent-fragments", "4",
           "-o", output, url]

    print(f"Downloading: {url}")
    print(f"Output: {output}")

    result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)

    if result.returncode != 0:
        # Try without format selection
        cmd_simple = ["yt-dlp", "-o", output, url]
        result2 = subprocess.run(cmd_simple, capture_output=True, text=True, timeout=600)
        if result2.returncode != 0:
            print(f"ERROR: {result2.stderr[-500:]}", file=sys.stderr)
            sys.exit(1)
        return output

    if os.path.exists(output):
        size_mb = os.path.getsize(output) / (1024 * 1024)
        print(f"Downloaded: {output} ({size_mb:.1f} MB)")
        return output
    else:
        print(f"ERROR: File not found after download", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download video from URL")
    parser.add_argument("--url", required=True, help="Video URL")
    parser.add_argument("--output", required=True, help="Output file path")
    parser.add_argument("--format", default=None, help="yt-dlp format ID")
    args = parser.parse_args()
    download(args.url, args.output, args.format)