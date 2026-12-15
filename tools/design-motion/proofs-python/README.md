# Motion design Python + typographie — preuves

Venv : `~/workspace/tools/design-motion/venv-motion/` (491 Mo)
Polices : `~/workspace/tools/design-motion/fonts/` (2,0 Mo, OFL 1.1)

## Commandes de réutilisation
```bash
PY=~/workspace/tools/design-motion/venv-motion/bin/python
cd ~/workspace/tools/design-motion/proofs-python
~/workspace/tools/design-motion/venv-motion/bin/manim render -qm --format=mp4 -o manim-proof-720p.mp4 manim_scene.py MotionProof
$PY make_lottie.py
$PY make_typo.py
xvfb-run -a -s "-screen 0 1280x720x24" $PY make_shader.py
```

## Résultats prouvés
- Manim 0.22.1 : manim-proof-720p.mp4, H.264 1280x720, 30 fps, 144 frames, 4,8 s, 207152 octets (ffprobe).
- lottie 0.7.2 (python-lottie, AGPLv3+) : lottie-proof.json valide, 720x720, 30 fps, 60 frames, 2 calques animés, 2357 octets ; frame SVG exportée. GIF différé : exige glaxnimate (Qt lourd), erreur ImportError PngRenderer prouvée.
- fonttools 4.69.1 + Pillow 13.0.0 : typo-glass-720x1280.png (720x1280, glassmorphism, Bebas Neue + Montserrat variable + Poppins).
- ModernGL 5.13.0 : moderngl-shader-1280x720.png via Xvfb + llvmpipe (Mesa 25.2.8, OpenGL 4.5). Sans Xvfb : libEGL absente, osmesa absent, XOpenDisplay échoue (prouvé).
- glslViewer 3.5.2 : .deb officiel téléchargé (SHA256 fb0a3ee4...b05363) et extrait dans ../glslviewer/, mais différé : exige libavcodec.so.60/libavformat.so.60/libOpenGL.so.0, système en .62, erreur de chargement prouvée. ModernGL couvre le besoin shader.
- LaTeX absent (which latex/xelatex/pdflatex vide) : Manim Text OK, MathTex/Tex non testés.
