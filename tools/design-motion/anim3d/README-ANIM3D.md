# Animation 2D/3D + capture web — installé 2026-12-12 (1,9 Go total, preuves ../proofs-anim3d/)

## Blender 4.5.17 LTS (GPL) — 1,1 Go extrait (archive 360 Mio, sha256 vérifié, supprimée après extraction)
Source: miroir officiel ftp.halifax.rwth-aachen.de/blender (download.blender.org = 403 "Your request was blocked" depuis cette IP).
Cycles CPU OK headless. Eevee/Workbench IMPOSSIBLES ici: libEGL absent du système, et avec libEGL locale (syslibs/) EGL_BAD_PARAMETER + crash epoxy, même blender-softwaregl / EGL_PLATFORM=surfaceless / LIBGL_ALWAYS_SOFTWARE=1. -> Cycles peu d'échantillons + denoise uniquement.
Preuve: ../proofs-anim3d/blender-render-720p.png (1280x720, texte 3D [prénom] or, 32 samples, 180,5 s sous charge load~11 des autres installations; pic RAM Cycles 147 Mo).
    ~/workspace/tools/design-motion/anim3d/blender-4.5.17-linux-x64/blender -b --factory-startup -noaudio --python script.py

## Playwright 1.62.1 (Apache-2.0) — 19 Mo + Chromium headless shell 151 préexistant ~/.cache/ms-playwright (262 Mo, révision 1234 = celle de playwright 1.62.1)
Installé npm local, PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 (réutilise le cache existant).
Preuves: playwright-screenshot-720x1280.png (glassmorphism vérifié visuellement) + playwright-anim-2s-720x1280.mp4 (48 frames @24fps, h264 720x1280, 2,0 s). Capture 48 frames = 76,6 s (backdrop-filter blur en logiciel, contention CPU) -> prévoir ~1,6 s/frame en 720x1280 avec blur, beaucoup moins sans.
    cd ~/workspace/tools/design-motion/anim3d/playwright && node capture.mjs   # HTML: ../proofs-anim3d/playwright-anim.html, frames déterministes via document.getAnimations().currentTime

## Natron 2.5.0 (GPL-2.0, nov. 2022, dernière stable) — 590 Mo extrait (archive 140 Mio supprimée)
Source officielle github.com/NatronGitHub/Natron. Nécessite libGLU.so.1 + libOpenGL.so.0 absents du système: fournis localement dans syslibs/extracted (debs Ubuntu officiels libglu1-mesa, libopengl0, libegl1... extraits sans sudo, 9,7 Mo).
Preuve: natron-frames/natron-001..012.png (1920x1080 RGBA natif, Radial->Transform keyframé->WritePNG, frames 1 et 12 différentes) + natron-test-720p.mp4. ATTENTION: en mode script, NatronRenderer rend la plage projet complète (250 frames @3 fps = 88 s) en plus de app.render(1,12): régler la plage du projet/writer avant de lancer.
    LD_LIBRARY_PATH=~/workspace/tools/design-motion/anim3d/syslibs/extracted/usr/lib/x86_64-linux-gnu ~/workspace/tools/design-motion/anim3d/natron/Natron-2.5.0-Linux-x86_64-no-installer/NatronRenderer script.py

## VapourSynth R82 (LGPL-2.1+) — venv 32 Mo (wheel manylinux 6,4 Mo)
Preuve: vapoursynth-test-720p.mp4 (1280x720, 48 frames, BlankClip->Invert->resize, vspipe 41 fps).
    ~/workspace/tools/design-motion/anim3d/vapoursynth-venv/bin/vspipe -c y4m script.vpy - | ffmpeg -i - out.mp4
    (vapoursynth config a écrit ~/.config/vapoursynth/vapoursynth.toml)

## Différés / impossibles (prouvé)
- Synfig Studio 1.4.5 stable (GPL-3.0, AppImage officielle GitHub 110 Mio, téléchargée, sha256 2f2f073a...): NON utilisable ici. AppImage type 1 (ISO9660+zisofs, ancien runtime): libfuse.so.2 absent, /dev/fuse absent -> "fuse: device not found / Could not mount AppImage" même avec libfuse locale; --appimage-extract non supporté par ce runtime; extraction ISO via 7z donne des binaires zisofs illisibles (Exec format error). Fichier conservé: SynfigStudio-1.4.5-linux64.appimage (111 Mo) si FUSE devient dispo. Alternative future: build 1.5.x dev ou Flatpak (runtime lourd).
- OpenToonz: aucun binaire Linux officiel upstream (1.8.0 = Windows/macOS + sources); seule AppImage = Morevna Edition 1.4.0 de 2020, non officielle, GUI sans CLI headless réel -> différé. Flatpak Flathub 1.8.0 (53 Mio + runtime) possible si besoin GUI, pas testé (pas de display).
- Rive: éditeur web/desktop macOS+Windows avec compte, pas de Linux local; runtimes JS déjà couverts ailleurs. Non installable dans le périmètre.
- Cavalry: macOS/Windows seulement (compte Canva), pas de Linux. After Effects: payant abonnement, macOS/Windows, pas de Linux. Non installables.
