#!/usr/bin/env python3
"""
Smart crop analysis using OpenCV.
Finds the best horizontal region to crop for 9:16 vertical output.
Uses motion tracking (frame differencing) and content analysis.
"""
import argparse
import json
import cv2
import numpy as np
import sys
import os


def analyze_clip_crop(video_path, t_start, t_end, target_w, method="auto"):
    """
    Find the best crop x-position for a clip segment.

    Methods:
    - motion: Frame differencing to find where action/cursor is
    - center: Simple center crop (best for screen recordings)
    - auto: Detect content type and choose (motion for talking head, center for screen)
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"ERROR: Cannot open {video_path}", file=sys.stderr)
        return None

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    start_frame = int(t_start * fps)
    end_frame = min(int(t_end * fps), total_frames)
    step = max(1, int(0.5 * fps))  # sample every 0.5 seconds

    if method == "center":
        cap.release()
        return max(0, (width - target_w) // 2)

    # ── Motion tracking ──
    prev_gray = None
    motion_map = np.zeros(width, dtype=np.float64)
    frame_count = 0
    color_variance_map = np.zeros(width, dtype=np.float64)

    for fno in range(start_frame, end_frame, step):
        cap.set(cv2.CAP_PROP_POS_FRAMES, fno)
        ret, frame = cap.read()
        if not ret:
            continue

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        if prev_gray is not None:
            diff = cv2.absdiff(prev_gray, gray)
            _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
            col_motion = np.sum(thresh, axis=0).astype(np.float64)
            motion_map += col_motion
            frame_count += 1

        # Track color variance (colorful = more interesting)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        sat = hsv[:, :, 1]
        for x in range(0, width - target_w + 1, 40):
            region_sat = np.mean(sat[:, x:x+target_w])
            color_variance_map[x] += region_sat

        prev_gray = gray

    cap.release()

    if frame_count == 0:
        return max(0, (width - target_w) // 2)

    # ── Detect content type ──
    if method == "auto":
        # Check if the video looks like a screen recording:
        # Screen recordings have less motion overall and more uniform color
        total_motion = np.sum(motion_map)
        avg_motion = total_motion / (width * frame_count) if frame_count else 0

        # Check color distribution: screen recordings often have distinct colored regions
        color_std = np.std(color_variance_map[color_variance_map > 0]) if np.any(color_variance_map > 0) else 0

        # Low motion + high color variance = likely screen recording
        if avg_motion < 15 and color_std > 5:
            method = "center"
        else:
            method = "motion"
        print(f"  Auto-detected method: {method} (avg_motion={avg_motion:.1f})")

    if method == "center":
        return max(0, (width - target_w) // 2)

    # ── Process motion map ──
    # Smooth with large kernel
    kernel_size = 60
    kernel = np.ones(kernel_size) / kernel_size
    motion_smooth = np.convolve(motion_map, kernel, mode='same')

    # Find peak
    peak_x = int(np.argmax(motion_smooth))

    # Weighted window around peak for stability
    window = 80
    lo = max(0, peak_x - window)
    hi = min(width, peak_x + window)
    region = motion_smooth[lo:hi]
    if region.sum() > 0:
        center = lo + int(np.average(range(len(region)), weights=region))
    else:
        center = peak_x

    crop_x = center - target_w // 2
    crop_x = max(0, min(crop_x, width - target_w))

    return crop_x


def main():
    parser = argparse.ArgumentParser(description="Smart crop analysis")
    parser.add_argument("--input", required=True, help="Input video file")
    parser.add_argument("--plan", required=True, help="Clip plan JSON")
    parser.add_argument("--output", required=True, help="Output crop data JSON")
    parser.add_argument("--target-width", type=int, default=405, help="Target crop width")
    parser.add_argument("--method", default="auto", choices=["auto", "motion", "center"],
                        help="Crop method")
    args = parser.parse_args()

    with open(args.plan) as f:
        clip_plan = json.load(f)

    video_path = args.input
    target_w = args.target_width

    # Get video dimensions for validation
    cap = cv2.VideoCapture(video_path)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()

    print(f"Video: {width}x{height}")
    print(f"Target crop: {target_w}x{height} → scale to 1080x1920")

    crop_data = []
    for clip in clip_plan:
        name = clip.get("name", f"clip_{clip['clip_num']}")
        print(f"\nAnalyzing {name} [{clip['start']:.1f}s - {clip['end']:.1f}s]...")
        cx = analyze_clip_crop(
            video_path, clip["start"], clip["end"],
            target_w, method=args.method
        )
        if cx is not None:
            crop_data.append({
                "clip_num": clip["clip_num"],
                "name": name,
                "crop_x": cx,
                "crop_y": 0,
                "crop_w": target_w,
                "crop_h": height,
                "method": args.method,
            })
            print(f"  → x={cx} (captures {cx}-{cx+target_w} of {width})")

    with open(args.output, "w") as f:
        json.dump(crop_data, f, indent=2)

    print(f"\nCrop data saved: {args.output}")


if __name__ == "__main__":
    main()