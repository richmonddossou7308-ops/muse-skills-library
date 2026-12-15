#!/usr/bin/env python3
"""Mini-tests réels du groupe média (venv-media)."""
import os, sys
BASE = os.path.expanduser("~/workspace/tools/tests-media")

def test_pydub():
    from pydub import AudioSegment
    a = AudioSegment.from_wav(os.path.join(BASE, "tone-440.wav"))
    cut = a[500:1500] + 3  # coupe 1 s + gain +3 dB
    out = os.path.join(BASE, "pydub-cut.wav")
    cut.export(out, format="wav")
    print(f"pydub OK: {len(a)}ms -> {len(cut)}ms, export {os.path.getsize(out)} octets")

def test_moviepy():
    import moviepy
    from moviepy import ColorClip
    clip = ColorClip(size=(320, 240), color=(200, 30, 30), duration=1.0).with_fps(12)
    out = os.path.join(BASE, "moviepy-test.mp4")
    clip.write_videofile(out, codec="libx264", audio=False, logger=None)
    print(f"moviepy {moviepy.__version__} OK: {out} {os.path.getsize(out)} octets")

if __name__ == "__main__":
    test_pydub()
    test_moviepy()
