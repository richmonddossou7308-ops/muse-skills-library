#!/usr/bin/env python3  # lancer avec le python de venv-image (voir README)
"""Upscale x4 CPU Real-ESRGAN (ONNX, hors-ligne). Usage: upscale-realesrgan-onnx.py in.png out.png
Modèle: ~/workspace/tools/models/realesrgan-x4plus.onnx (BSD-3, poids officiels xinntao v0.1.0 convertis ONNX).
Conseil CPU: tuiler les grandes images (ex. 256x256) pour limiter RAM/temps."""
import os, sys, time
import numpy as np
import onnxruntime as ort
from PIL import Image

MODEL = os.path.expanduser("~/workspace/tools/models/realesrgan-x4plus.onnx")

def main(inp, outp):
    img = Image.open(inp).convert("RGB")
    x = np.asarray(img).astype(np.float32) / 255.0
    x = x.transpose(2, 0, 1)[None]
    sess = ort.InferenceSession(MODEL, providers=["CPUExecutionProvider"])
    t = time.time()
    y = sess.run(None, {sess.get_inputs()[0].name: x})[0][0]
    dt = time.time() - t
    out = Image.fromarray((np.clip(y.transpose(1, 2, 0), 0, 1) * 255).round().astype(np.uint8))
    out.save(outp)
    print(f"{img.size} -> {out.size} en {dt:.1f}s CPU -> {outp}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
