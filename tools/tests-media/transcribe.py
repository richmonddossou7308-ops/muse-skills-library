#!/usr/bin/env python3
"""Transcription faster-whisper CPU int8, modèle local hors-ligne.
Usage: transcribe.py <audio> [langue=fr] [modele=small]"""
import os, sys, time
from faster_whisper import WhisperModel

audio = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else "fr"
size = sys.argv[3] if len(sys.argv) > 3 else "small"
root = os.path.expanduser("~/workspace/tools/models/faster-whisper")
t0 = time.time()
model = WhisperModel(size, device="cpu", compute_type="int8", download_root=root)
segments, info = model.transcribe(audio, language=lang, vad_filter=True)
print(f"langue={info.language} prob={info.language_probability:.2f} duree_audio={info.duration:.1f}s")
for s in segments:
    print(f"[{s.start:5.2f} -> {s.end:5.2f}] {s.text.strip()}")
print(f"temps_total={time.time()-t0:.1f}s")
