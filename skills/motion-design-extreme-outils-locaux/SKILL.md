---
name: motion-design-extreme-outils-locaux
description: "Use when producing extreme/impressive design or motion design LOCALLY on this machine (no account, no payment, no watermark): choose among the actually installed and proof-tested tools — Remotion, HyperFrames, GSAP, three.js, Motion Canvas, Manim, python-lottie, ModernGL shaders, Blender Cycles, Playwright capture, Natron, VapourSynth, resvg, Inkscape, vtracer, potrace, ImageMagick, sharp, OFL fonts — with exact paths, commands, licences and measured limits. Not for: hosted AI video generation (Veo/Kling/Runway/HeyGen cloud), paid editors (After Effects, Cavalry), or design theory without rendering — use ultramotion/motion-direction for creative direction, then this skill to execute locally."
---

# Motion design extrême — outils locaux installés

Registre complet : `~/workspace/tools/REGISTRE-OUTILS.md` §8.
Outils sous `~/workspace/tools/design-motion/` (4,0 Go, installés et testés
par mini-rendus le 12 déc. 2026). Machine : 4 cœurs partagés, ~2,7 Go RAM
dispo, aucun GPU. Règles utilisateur : **720p par défaut, aucun filigrane,
glassmorphism blanc quand demandé, voix synchronisée aux animations,
aucun paiement sans accord.**

## Choisir l'outil selon le livrable

| Livrable | Outil n°1 | Alternative |
|---|---|---|
| Pub/titre motion 720×1280, texte ressort, glass | Remotion | HyperFrames (HTML+GSAP) |
| Animation web existante → vidéo | Playwright capture | HyperFrames |
| Fond shader / effet GLSL | ModernGL + Xvfb | three.js via Playwright |
| Texte 3D, scène 3D | Blender Cycles (8-32 éch.) | three.js |
| Animation mathématique/explainer | Manim | Motion Canvas |
| Lottie générée par code | python-lottie | lottie-web (lecture) |
| Affiche SVG → PNG rapide | resvg | Inkscape (actions/PDF) |
| Logo PNG → vecteur | vtracer (couleur) | potrace (N&B) |
| Compositing nodal | Natron | ffmpeg filtres |
| Filtres vidéo scriptés | VapourSynth | ffmpeg |
| Composition image rapide | sharp | ImageMagick `magick` |

Direction créative d'abord avec `ultramotion` / `motion-direction`,
exécution ensuite avec les commandes ci-dessous.

## Commandes prouvées

```bash
# Remotion (gratuit si individuel / entreprise ≤3 employés / non-profit)
cd ~/workspace/tools/design-motion/js
npx remotion render src/index.jsx GlassTitle out.mp4 --codec=h264 --crf=20 --concurrency=2

# HyperFrames (Apache-2.0, rendu local sans compte) — env complet dans js/README.md
# Manim (MIT ; LaTeX absent → Text OK, MathTex interdit)
~/workspace/tools/design-motion/venv-motion/bin/manim render -qm --format=mp4 -o out.mp4 scene.py Scene

# Shader GLSL headless (Xvfb obligatoire, pas de libEGL)
xvfb-run -a ~/workspace/tools/design-motion/venv-motion/bin/python make_shader.py

# Blender 4.5.17 LTS (GPL) — Cycles CPU seulement, Eevee impossible ici (prouvé)
~/workspace/tools/design-motion/anim3d/blender-4.5.17-linux-x64/blender -b --factory-startup -noaudio --python script.py

# Capture animation HTML (screenshot + frames déterministes → ffmpeg)
cd ~/workspace/tools/design-motion/anim3d/playwright && node capture.mjs

# Vectoriel
export PATH="$HOME/workspace/tools/design-motion/graphic/bin:$PATH"
resvg -w 720 -h 1280 in.svg out.png
vtracer --input logo.png --output logo.svg
inkscape in.svg --export-type=png --export-filename=out.png --export-width=720 --export-height=1280
magick fond.png \( logo.png -resize 200x200 \) -gravity southeast -composite out.png
```

Polices libres (SIL OFL 1.1) : `~/workspace/tools/design-motion/fonts/`
Inter, Montserrat, Poppins, Bebas Neue.

## Limites mesurées (ne pas promettre plus)

- Remotion ~85 s pour 3 s en 720×1280 à chaud ; HyperFrames ~1,4 s/frame.
  Compositions courtes, concurrency 2, jamais de long rendu sans prévenir.
- Blender Cycles ~1-3 min/frame 720p selon charge ; 8-16 échantillons +
  denoise pour itérer. Eevee/Workbench impossibles (libEGL absente).
- Playwright ~1,6 s/frame avec backdrop-blur logiciel ; réduire le blur
  ou capturer en frames déterministes.
- Inkscape ~12,6 s/export : resvg pour les séries.
- python-lottie est AGPLv3+ : usage interne OK, redistribution encadrée.
- Motion Canvas : compilation prouvée, rendu vidéo via éditeur non testé.
- Non installables ici : After Effects, Cavalry, Rive (compte/web),
  Synfig (AppImage sans FUSE), OpenToonz (pas de binaire Linux officiel),
  GIMP/Krita/Scribus différés (GUI lourdes, headless fragile).
- /tmp est petit : TMPDIR et caches dans le dossier du projet pour les
  rendus navigateur.

## Preuves de référence

`proofs-js/` (Remotion + HyperFrames 720×1280, sharp), `proofs-python/`
(Manim 720p, Lottie JSON, typo glass, shader), `proofs-graphic/`
(affiche resvg/Inkscape, logo vtracer), `proofs-anim3d/` (Blender 720p,
Playwright MP4, Natron, VapourSynth) — tous sous
`~/workspace/tools/design-motion/`.

## Critères de qualité avant livraison

1. ffprobe : résolution 720p, durée, fps conformes à la demande.
2. Frame extraite vérifiée visuellement (texte contenu, aucun débordement).
3. Aucun filigrane, licence de l'outil compatible avec l'usage.
4. Voix synchronisée aux apparitions si voix off ; fichier sous la limite
   de taille demandée (WhatsApp < 16 Mo) via CRF adapté.
