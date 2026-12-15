#!/usr/bin/env python3
"""Interpolation x2 RIFE 4.26 ONNX sur CPU (onnxruntime, aucun GPU/Vulkan).
Modèle : models-rife-onnx/rife_v2/rife_v4.26.onnx (22 Mo) — poids Practical-RIFE
MIT, conversion ONNX vs-mlrt (AmusementClub, external-models). Entrée 7 canaux
[img0 RGB, img1 RGB, plan timestep], padding interne (implémentation v2).
Usage: venv-image/bin/python interpolate-rife-onnx.py entree.mp4 sortie.mp4 [--threads 4]
Insère une frame médiane par paire (fps x2). Détecter les coupes avant :
interpoler à travers un cut produit un fondu fantôme.
"""
import argparse, os, subprocess, sys
import cv2, numpy as np, onnxruntime as ort

MODEL = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "models-rife-onnx", "rife_v2", "rife_v4.26.onnx")

def to_tensor(bgr):
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    return rgb.transpose(2, 0, 1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input"); ap.add_argument("output")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--model", default=MODEL)
    a = ap.parse_args()
    so = ort.SessionOptions()
    so.intra_op_num_threads = a.threads
    sess = ort.InferenceSession(a.model, so, providers=["CPUExecutionProvider"])
    cap = cv2.VideoCapture(a.input)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
        "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(fps * 2), "-i", "-",
        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", a.output],
        stdin=subprocess.PIPE)
    ok, prev = cap.read()
    if not ok: sys.exit("entrée illisible")
    proc.stdin.write(prev.tobytes()); n = 1
    tplane = np.full((1, h, w), 0.5, dtype=np.float32)
    while True:
        ok, cur = cap.read()
        if not ok: break
        x = np.concatenate([to_tensor(prev), to_tensor(cur), tplane], axis=0)[None]
        y = sess.run(None, {"input": x})[0][0]
        mid_rgb = (np.clip(y, 0, 1).transpose(1, 2, 0) * 255).astype(np.uint8)
        mid = cv2.cvtColor(mid_rgb, cv2.COLOR_RGB2BGR)
        proc.stdin.write(mid.tobytes()); proc.stdin.write(cur.tobytes()); n += 2
        prev = cur
    proc.stdin.close(); proc.wait(); cap.release()
    print(f"{n} frames écrites, fps {fps}->{fps*2}, {w}x{h}, RIFE 4.26 ONNX CPU")

if __name__ == "__main__":
    main()
