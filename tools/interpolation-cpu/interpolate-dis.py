#!/usr/bin/env python3
"""Interpolation x2 CPU légère : flux optique dense OpenCV DIS + warping bidirectionnel.
Usage: interpolate-dis.py entree.mp4 sortie.mp4 [--preset ultrafast|fast|medium]
Insère une frame au milieu de chaque paire (fps x2, durée inchangée).
Licence : script local ; OpenCV Apache-2.0. Aucun modèle, aucun compte.
Limites honnêtes : occlusions = halos/fantômes ; grands mouvements et texte
fin = déformations. Qualité inférieure à RIFE/FILM (GPU), supérieure au blend.
"""
import argparse, subprocess, sys
import cv2, numpy as np

def warp(img, flow, scale):
    h, w = img.shape[:2]
    xs, ys = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    mapx = xs - flow[..., 0] * scale
    mapy = ys - flow[..., 1] * scale
    return cv2.remap(img, mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input"); ap.add_argument("output")
    ap.add_argument("--preset", default="fast", choices=["ultrafast", "fast", "medium"])
    a = ap.parse_args()
    cap = cv2.VideoCapture(a.input)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    preset = {"ultrafast": cv2.DISOPTICAL_FLOW_PRESET_ULTRAFAST,
              "fast": cv2.DISOPTICAL_FLOW_PRESET_FAST,
              "medium": cv2.DISOPTICAL_FLOW_PRESET_MEDIUM}[a.preset]
    dis = cv2.DISOpticalFlow_create(preset)
    dis.setUseSpatialPropagation(True)
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
        "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(fps * 2), "-i", "-",
        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", a.output],
        stdin=subprocess.PIPE)
    ok, prev = cap.read()
    if not ok: sys.exit("entrée illisible")
    prev_g = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)
    proc.stdin.write(prev.tobytes()); n = 1
    while True:
        ok, cur = cap.read()
        if not ok: break
        cur_g = cv2.cvtColor(cur, cv2.COLOR_BGR2GRAY)
        fwd = dis.calc(prev_g, cur_g, None)   # prev -> cur
        bwd = dis.calc(cur_g, prev_g, None)   # cur -> prev
        mid = cv2.addWeighted(warp(prev, fwd, 0.5), 0.5, warp(cur, bwd, 0.5), 0.5, 0)
        proc.stdin.write(mid.tobytes()); proc.stdin.write(cur.tobytes()); n += 2
        prev, prev_g = cur, cur_g
    proc.stdin.close(); proc.wait(); cap.release()
    print(f"{n} frames écrites, fps {fps}->{fps*2}, {w}x{h}")

if __name__ == "__main__":
    main()
