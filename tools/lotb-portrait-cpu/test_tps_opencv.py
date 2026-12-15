#!/usr/bin/env python3
"""Classical TPS portrait animation test (OpenCV, already installed).
Synthetic cartoon portrait drawn in code -> thin-plate-spline warp driven by
synthetic talking keypoints (mouth open/close + slight head sway).
NOT a neural model: proof of the lightest CPU fallback only.
"""
import math, os, subprocess, time
import cv2
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))
W = H = 512
FPS, N = 25, 50  # 2 s

# --- synthetic portrait (no real person) ---
img = np.full((H, W, 3), (235, 220, 200), np.uint8)
cv2.ellipse(img, (256, 250), (130, 160), 0, 0, 360, (170, 200, 235), -1)  # face BGR-ish
cv2.ellipse(img, (256, 110), (135, 70), 0, 180, 360, (40, 40, 60), -1)    # hair
for ex in (205, 307):
    cv2.ellipse(img, (ex, 235), (26, 14), 0, 0, 360, (255, 255, 255), -1)
    cv2.circle(img, (ex, 235), 9, (30, 30, 30), -1)
cv2.line(img, (256, 250), (248, 300), (120, 140, 180), 5)                # nose
cv2.ellipse(img, (256, 345), (48, 16), 0, 0, 180, (60, 60, 160), 6)      # mouth
cv2.imwrite(os.path.join(OUT, "portrait-synthetique.png"), img)

# control points: border anchors + face points (mouth corners/center, eyes, chin, cheeks)
src = np.array([[0,0],[511,0],[0,511],[511,511],[256,0],[0,256],[511,256],[256,511],
                [205,235],[307,235],[256,300],[208,345],[304,345],[256,332],[256,362],
                [150,300],[362,300],[256,420]], np.float32)

# Manual TPS warp (OpenCV 5 removed createThinPlateSplineShapeTransformer)
# Inverse mapping: for each output pixel, TPS(dst->src) gives source coords for cv2.remap.
yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
grid = np.stack([xx.ravel(), yy.ravel()], 1)              # (H*W, 2)
def tps_basis(pts, ctrl):
    d2 = ((pts[:, None, :] - ctrl[None, :, :]) ** 2).sum(-1)
    return np.where(d2 > 0, d2 * np.log(d2 + 1e-12), 0.0)
K = len(src)
P = np.hstack([np.ones((K, 1)), src])                     # affine part
A = np.zeros((K + 3, K + 3)); A[:K, :K] = tps_basis(src, src)
A[:K, K:] = P; A[K:, :K] = P.T
A_inv = np.linalg.inv(A + 1e-6 * np.eye(K + 3))

t0 = time.time()
frames = []
mouth = []
for i in range(N):
    t = i / FPS
    open_amt = 14 * (0.5 + 0.5 * math.sin(2 * math.pi * 2.2 * t)) * (1 if t < 1.7 else max(0, (2-t)/0.3))
    sway = 6 * math.sin(2 * math.pi * 0.5 * t)
    dst = src.copy()
    dst[8:, 0] += sway * 0.6
    dst[13, 1] -= open_amt * 0.4   # upper lip up
    dst[14, 1] += open_amt         # lower lip down
    dst[11, 1] += open_amt * 0.25
    dst[12, 1] += open_amt * 0.25
    dst[16, 1] += open_amt * 0.3   # chin follows
    # solve TPS mapping dst -> src (inverse warp), basis depends on dst ctrl points
    Ad = np.zeros((K + 3, K + 3)); Ad[:K, :K] = tps_basis(dst, dst)
    Pd = np.hstack([np.ones((K, 1)), dst]); Ad[:K, K:] = Pd; Ad[K:, :K] = Pd.T
    coef = np.linalg.solve(Ad + 1e-6 * np.eye(K + 3),
                           np.vstack([src, np.zeros((3, 2))]))
    B = tps_basis(grid, dst)                               # (H*W, K)
    mapped = B @ coef[:K] + np.hstack([np.ones((len(grid), 1)), grid]) @ coef[K:]
    map_x = mapped[:, 0].reshape(H, W).astype(np.float32)
    map_y = mapped[:, 1].reshape(H, W).astype(np.float32)
    warped = cv2.remap(img, map_x, map_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    frames.append(warped)
    mouth.append(open_amt)
elapsed = time.time() - t0

raw = os.path.join(OUT, "proof-tps-opencv-muet.mp4")
vw = cv2.VideoWriter(raw, cv2.VideoWriter_fourcc(*"mp4v"), FPS, (W, H))
for f in frames:
    vw.write(f)
vw.release()
cv2.imwrite(os.path.join(OUT, "proof-frame-25.png"), frames[25])

# synthetic voice-like tone whose amplitude follows mouth openness (sync demo, NOT speech)
sr = 16000
tt = np.arange(int(sr * N / FPS)) / sr
env = np.interp(tt, np.arange(N) / FPS, np.array(mouth) / 14.0)
tone = (0.35 * env * np.sin(2 * np.pi * 140 * tt) + 0.15 * env * np.sin(2 * np.pi * 280 * tt))
wav = os.path.join(OUT, "proof-tone-sync.wav")
import wave
with wave.open(wav, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
    wf.writeframes((tone * 32767).astype(np.int16).tobytes())

final = os.path.join(OUT, "proof-tps-opencv-512.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-i", wav,
                "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-shortest", final], check=True)
print(f"frames={N} size={W}x{H} fps={FPS} warp_time={elapsed:.2f}s per_frame={elapsed/N*1000:.0f}ms")
print(final)
