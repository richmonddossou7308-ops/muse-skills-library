import vapoursynth as vs
core = vs.core
# 720p, 48 frames @24fps, gradient-ish blank + invert + resize roundtrip as filter proof
clip = core.std.BlankClip(width=1280, height=720, format=vs.YUV420P8, length=48, fpsnum=24, fpsden=1, color=[80, 160, 200])
clip = core.std.Invert(clip)
clip = core.resize.Bilinear(clip, width=640, height=360)
clip = core.resize.Bilinear(clip, width=1280, height=720)
clip.set_output()
