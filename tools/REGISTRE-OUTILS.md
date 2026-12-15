# Registre des outils locaux installés — machine Muse

Dernière consolidation : 12 déc. 2026 (chantier « socle d'outils locaux », 4 groupes).
Machine : Ubuntu 24.04.5 LTS x86_64, 4 cœurs partagés, 7,8 Gio RAM (1,5–3,0 Gio
disponibles selon charge), disque 150 Go (120 Go libres au 12 déc.), **aucun GPU**.
Bibliothèque : 9729 skills classées en 14 catégories (vague 24 incluse).

## Vérité de base

Une skill est une méthode ; l'exécuter exige parfois un service payant, un compte,
une clé API, un GPU ou un logiciel propriétaire. **Tout installer littéralement
est impossible.** Ce registre couvre le socle local gratuit, sans compte, installé
et **testé** sur cette machine. Le reste est classé honnêtement en §6.

Espace consommé par ce chantier : **≈ 2,9 Go** (budget 25 Go) :
venv-media 1,1 Go + modèle Whisper 464 Mo + venv-image 765 Mo + modèles image
68 Mo + docs ≈ 525 Mo + binaires portables ≈ 10 Mo.
Note : `~/workspace/tools/design-motion/` (3,9 Go) relève d'un chantier parallèle
design/motion, non vérifié ici.

## 1. Déjà présents sur le système (vérifiés le 12 déc. 2026)

| Outil | Version | Usage skills |
|---|---|---|
| python3 | 3.12.3 | tout le scripting ; modules : PIL 10.2, numpy 1.26, scipy 1.11, pandas 2.1, matplotlib 3.6, requests, lxml, openpyxl, python-docx, PyYAML, sqlite3 |
| node / npm | v24.22.1 / 10.9.4 | web, Remotion/HyperFrames en théorie, JS des skills dev |
| ffmpeg / ffprobe | 8.1.2 | montage, filtres, loudnorm, sous-titres, chromakey… (26 skills ffmpeg) |
| libreoffice | 24.2.7.2 | Writer/Calc/Impress, conversions docx/xlsx/pptx/pdf |
| git / gh | 2.43.0 / 2.102.0 | dev, GitHub |
| jq / rg | 1.7 / 14.1.0 | JSON, recherche texte |
| sqlite3 | 3.45.1 | bases locales, analyse |

Absents du système : ImageMagick, docker, java, go, rustc/cargo, php, ruby,
blender, ollama (voir §6). cv2/torch/sklearn absents du python système
(torch 2.5.1+cpu existe uniquement dans `~/workspace/blomido-video-v3/.venv-lipsync`,
chantier Wav2Lip d'un autre chat — ne pas modifier ce venv).

## 2. Média / vidéo / audio — `venv-media` (1,5 Go avec modèle)

Python : `~/workspace/tools/venv-media/bin/python` (alias `bin/python-media`).

| Outil | Version | Test réel | Commande |
|---|---|---|---|
| yt-dlp | 2026.12.06 | métadonnées YouTube publique OK, 1754 extracteurs | `~/workspace/tools/bin/yt-dlp --no-check-certificate --js-runtimes node "<URL>"` ⚠️ `--no-check-certificate` requis sur cette VM (proxy egress, certificat auto-signé) ; à mettre explicitement, jamais dans un wrapper silencieux |
| faster-whisper | 1.2.1, modèle **small int8 CPU** hors-ligne (464 Mo, `models/faster-whisper/`) | voix FR 6 s transcrite exacte en 9,6 s, relancée hors-ligne | `~/workspace/tools/bin/transcribe-media <audio> fr small` |
| moviepy | 2.2.1 | clip 320×240 exporté MP4, durée vérifiée ffprobe | via python venv-media |
| pydub | 0.25.1 | coupe + gain + export wav OK | via python venv-media |
| librosa | 1.0.1 | STFT/chroma/beat sur wav 440 Hz, note dominante correcte | via python venv-media |
| sox | 14.4.2 portable (`opt/deb-extract/`, wrapper `bin/sox`) | conversion wav gain+resample OK | `~/workspace/tools/bin/sox in.wav out.wav gain -3 rate 22050` ⚠️ plugins flac/mp3/ogg indisponibles en portable → ffmpeg pour ces formats |
| mediainfo | 24.01 portable (wrapper `bin/mediainfo`) | analyse MP4 test correcte | `~/workspace/tools/bin/mediainfo fichier.mp4` |

⚠️ **Pin critique** : `av==18.1.1` dans venv-media. PyAV 19 casse faster-whisper
1.2.1. Ne pas upgrader `av` sans retester la transcription.

Catégories servies : Vidéo et cinéma, Motion design, Musique et audio (analyse,
montage, transcription, sous-titres — pas la génération IA hébergée).

## 3. Image / IA CPU légère — `venv-image` (834 Mo avec modèles)

Python : `~/workspace/tools/venv-image/bin/python`.

| Outil | Version | Test réel | Commande |
|---|---|---|---|
| opencv-python-headless | 5.1.0.95 | Canny + contours sur image 256×256 en 0,18 s. ⚠️ OpenCV 5 a retiré Haar `CascadeClassifier` → utiliser `FaceDetectorYN` | via python venv-image (`import cv2`) |
| onnxruntime CPU | 1.32.0 | providers CPU ; inférence prouvée par rembg + upscale | via python venv-image |
| rembg + u2netp | 2.0.92, modèle 4,4 Mo local `models/u2netp/` | détourage 256×256 : alpha correct, 75,6 % transparent ; hors-ligne avec `U2NET_HOME=~/workspace/tools` | `U2NET_HOME=~/workspace/tools ~/workspace/tools/venv-image/bin/python -c "from rembg import new_session, remove; ..."` |
| Real-ESRGAN x4plus ONNX | poids officiels xinntao v0.1.0, 64 Mo, sha256 vérifié | upscale 64×64→256×256 en 7,8 s CPU ; tuile 256×256 ≈ 2 min → tuiler les grandes images | `~/workspace/tools/bin/upscale-realesrgan-onnx.py entree.png sortie-x4.png` |

Différés prouvés : Real-ESRGAN ncnn-vulkan impossible (aucun GPU/Vulkan,
`vkCreateInstance failed`) remplacé par l'ONNX CPU ci-dessus ; GFPGAN/CodeFormer
différés (torch seulement dans le venv lipsync sans torchvision/basicsr ; dupliquer
torch ≈ 800 Mo+ et basicsr fragile sous Python 3.12 ; CodeFormer non commercial).

Catégories servies : Design et image, Vidéo (détourage, upscale, vision), réseaux
sociaux (visuels).

## 4. Docs / données / web — `bin/` + `venv-docs` (≈ 525 Mo)

`export PATH="$HOME/workspace/tools/bin:$PATH"` donne accès à tous les wrappers.
Détail : `~/workspace/tools/GROUPE3-DOCS-DONNEES-WEB.md`.

| Outil | Version | Test réel | Commande |
|---|---|---|---|
| pandoc | 3.14 | md → docx, html, pdf (via WeasyPrint, validé qpdf) | `pandoc doc.md -o doc.docx` ; PDF : `PATH="$HOME/workspace/tools/venv-docs/bin:$PATH" pandoc doc.md --pdf-engine=weasyprint -o doc.pdf` |
| tesseract OCR fra+eng+osd | 5.3.4 (deb Ubuntu extraits sans sudo) | OCR `-l fra` exact mot pour mot sur image test | `tesseract image.png stdout -l fra` |
| exiftool | 13.68 | écriture/relecture métadonnées JPEG OK | `exiftool -Artist -ImageDescription photo.jpg` |
| qpdf | 12.4.3, sha256 vérifié | `--check` + extraction pages OK | `qpdf --check doc.pdf` |
| ghostscript | 10.02.1 | rendu PDF→PNG + pdfwrite revalidé | `gs -dBATCH -dNOPAUSE -sDEVICE=png16m -r150 -sOutputFile=page-%d.png doc.pdf` |
| duckdb CLI | v2.0.1 | requête SQL sur CSV exacte | `duckdb -c "SELECT * FROM 'ventes.csv';"` |
| venv-docs : pikepdf 10.18, pypdf 7.3, Pillow 13, WeasyPrint 70 | pip | pikepdf lit PDF test ; WeasyPrint = moteur PDF pandoc (pas de LaTeX) | `~/workspace/tools/venv-docs/bin/python` |
| sqlite3 | 3.45.1 système | table/insert/select OK CLI + Python | `sqlite3 base.db "SELECT ..."` |

Catégories servies : Business et productivité, Recherche et écriture, Données et
analyse, Éducation, documents scolaires/rapports.

## 5. Cartographie catégories de skills → exécution locale

Brouillon détaillé : `~/workspace/tools/cartographie-brouillon.md`. Résumé honnête :
**aucune catégorie n'est 100 % locale de bout en bout.**

| Catégorie | Local ? | Outils | Blocage typique |
|---|---|---|---|
| Développement logiciel (2684) | Partiellement, le plus local | python, node, git, gh, sqlite | docker/java/go/rust/php/ruby absents ; cloud = comptes |
| Données et analyse (225) | Oui (cœur) | pandas, numpy, scipy, duckdb, sqlite | entrepôts cloud = compte+clé ; RAM 7,8 Gio |
| Business et productivité (1047) | Oui documents/calculs | LibreOffice, pandoc, openpyxl, docx | SaaS (Notion, Stripe…) = comptes |
| Vidéo et cinéma (1004) | Partiellement | ffmpeg, moviepy, whisper, opencv, rembg, Blender 4.5.17, Natron 2.5.0, ComfyUI 0.48.0 | génération IA (Veo/Kling/Runway) crédits ; Premiere/DaVinci absents (DaVinci impossible ici, voir §16) |
| Motion design (512) | Partiellement | ffmpeg, PIL, node, opencv | After Effects absent ; 3D lourde ; modèles IA payants |
| Design et image (752) | Partiellement | PIL, opencv, rembg, upscale ONNX | Midjourney/FLUX hébergé/Canva/Figma = comptes (connecteurs Muse hors local) ; diffusion CPU trop lente |
| Musique et audio (305) | Partiellement | ffmpeg, pydub, librosa, whisper | Suno/ElevenLabs crédits ; Ableton payant absent |
| IA et agents (806) | Partiellement | python, node, onnxruntime petits modèles | clés API LLM ; GPU entraînement/diffusion ; Ollama différé |
| Marketing et vente (897) | Partiellement | pandas, duckdb, rédaction locale | données SEO/ads réelles = APIs payantes |
| Réseaux sociaux (374) | Partiellement | visuels locaux, yt-dlp lecture | publication/analytics = comptes (connecteurs Muse) |
| Recherche et écriture (664) | Partiellement | pandoc, tesseract, requests | paywalls/clés ; rédaction = Muse hors local |
| Éducation (77), Science et santé (71), Divers (86) | Partiellement à Oui supports | LibreOffice, pandoc, numpy/scipy | tutorat = LLM ; données cliniques/capteurs = comptes ; jamais de diagnostic autonome |

## 6. Non installable ici / différé (raisons prouvées)

- **Blender** : archive officielle 4.5 LTS ≈ 360 Mio (disque OK) mais
  download.blender.org / mirror.blender.org répondent **403 Cloudflare** depuis
  cette machine (testé 12 déc.). Retenter plus tard depuis la source officielle,
  installer dans `tools/blender/`, tester headless. Eevee headless exige GPU/OpenGL ;
  Cycles CPU petites scènes seulement.
- **Ollama + modèle local** : archive 1,57 Gio + qwen2.5:1.5b 986 Mo = ≥ 2,67 Go ;
  RAM disponible 1,5–3,0 Gio, swap entamé, Wav2Lip en parallèle → risque OOM.
  Reprendre si RAM libre stable ≥ 4 Gio. Qualité très inférieure à Muse de toute façon.
- **GFPGAN/CodeFormer** : voir §3 (torch non duplicable proprement, licence CodeFormer).
- **Real-ESRGAN ncnn-vulkan** : aucun GPU/Vulkan, prouvé par échec du binaire officiel.
- **Modèles lip-sync/avatar supérieurs** (LatentSync, MuseTalk, InfiniteTalk…) :
  GPU requis prouvé par leurs docs (vague 24) ; sur ce CPU, DH_live_mini / Wav2Lip
  sont les voies réalistes (chantier autre chat).
- **Tout service à compte/clé/crédits** (Veo, Kling, Runway, Suno, ElevenLabs,
  HeyGen, Sync.so, APIs SEO/ads, cloud…) : une skill l'enseigne, elle ne le remplace
  pas. Jamais de paiement sans accord explicite de l'utilisateur.
- **Logiciels propriétaires** (Premiere, After Effects, CapCut desktop, Ableton,
  Photoshop) : absents, licences payantes.
- **Stacks absentes** : docker, java, go, rust, php, ruby — installables plus tard
  au cas par cas si une skill précise l'exige et que RAM/disque le permettent.

## 7. Règles d'utilisation

1. Toujours utiliser le python du bon venv (media/image/docs), jamais installer
   dans le python système.
2. Ne pas modifier `~/workspace/blomido-video-v3/.venv-lipsync` (autre chantier).
3. `av==18.1.1` figé dans venv-media (voir §2).
4. yt-dlp : `--no-check-certificate` explicite sur cette VM, jamais en silence.
5. Règles utilisateur : vidéos 720p, aucun filigrane, clips 5 s image-to-video
   pour longs montages, aucun paiement sans accord, consentement pour voix/visage.
6. Nouvel outil = source officielle, version + mini-test réel, entrée dans ce
   registre, budget disque surveillé (`du -sh ~/workspace/tools`).

## 8. Design et motion design extrême (12 déc. 2026, ~18:16 WAT)

Installé et testé par mini-rendus de preuve sous `~/workspace/tools/design-motion/`
(**4,0 Go** au total, budget 15 Go respecté). Aucun compte, aucun paiement, aucun
filigrane. Règles utilisateur : 720p par défaut, glassmorphism blanc quand demandé,
synchro voix/animations. Skill de liaison : `motion-design-extreme-outils-locaux`.

### Motion code JavaScript — `design-motion/js/` (1,1 Go, preuves `proofs-js/`)

| Outil | Version / licence | Commande | Rend possible / limites |
|---|---|---|---|
| Remotion | 4.0.549 — **gratuit si individuel, entreprise ≤3 employés ou non-profit** ; entreprise ≥4 = Company License payante ; revente de dérivé interdite | `cd ~/workspace/tools/design-motion/js && npx remotion render src/index.jsx GlassTitle out.mp4 --codec=h264 --crf=20 --concurrency=2` | Vidéo React frame-parfaite, titres ressort, glassmorphism. Preuve : `proofs-js/remotion-glass-720x1280.mp4` (720×1280, 3 s). Rendu ~85 s/3 s à chaud |
| HyperFrames | 0.10.39, Apache-2.0 (HeyGen) — rendu local **sans compte** | voir `js/README.md` (env TMPDIR/télémétrie off/Chrome Remotion réutilisé) | HTML+GSAP → MP4. Preuve : `proofs-js/hyperframes-720x1280.mp4` (720×1280, 2 s, rendu 1 min 39). Lent ~1,4 s/frame, compositions courtes |
| GSAP | 3.15.1, licence standard no-charge, plugins inclus | inclus dans `js/node_modules` | Animations web/ScrollTrigger/Flip/DrawSVG dans HTML, Remotion, HyperFrames, Playwright |
| three / p5 / lottie-web | 0.187.0 MIT / 2.4.0 LGPL-2.1 / 5.13.0 MIT | `js/node_modules` (libs navigateur pour p5/lottie) | 3D WebGL, art génératif, lecture Lottie |
| sharp | 0.35.6, Apache-2.0 (libvips 8.18.8) | `node test-sharp.js` | Composition image rapide. Preuve : `proofs-js/sharp-720x1280.png` |
| Motion Canvas | 3.17.2, MIT (`js/motion-canvas/`, 124 Mo) | `cd js/motion-canvas && npx vite build` (éditeur : `npx vite`) | Animation vectorielle par code ; compilation prouvée, rendu vidéo via éditeur navigateur non testé |

### Motion Python + typographie — `design-motion/venv-motion/`, `fonts/` (~502 Mo, preuves `proofs-python/`)

| Outil | Version / licence | Commande | Rend possible / limites |
|---|---|---|---|
| Manim Community | 0.22.1, MIT | `~/workspace/tools/design-motion/venv-motion/bin/manim render -qm --format=mp4 -o out.mp4 scene.py Scene` | Animation mathématique/titres dégradés. Preuve : `proofs-python/manim-proof-720p.mp4` (1280×720, 4,8 s). **LaTeX absent : pas de MathTex/Tex**, `Text` OK |
| python-lottie (`lottie`) | 0.7.2, **AGPLv3+** (copyleft fort) | `venv-motion/bin/python make_lottie.py` | Génère Lottie JSON + frames SVG. Preuve : `proofs-python/lottie-proof.json`. Export GIF exige glaxnimate/Qt : différé |
| ModernGL | 5.13.0, MIT | `xvfb-run -a venv-motion/bin/python make_shader.py` | Shaders GLSL plein écran headless (Xvfb+llvmpipe obligatoire, pas de libEGL). Preuve : `proofs-python/moderngl-shader-1280x720.png` |
| fonttools + polices | 4.69.1 MIT ; Inter/Montserrat/Poppins/Bebas Neue **SIL OFL 1.1** dans `design-motion/fonts/` | PIL avec les TTF du dossier | Titres premium. Preuve : `proofs-python/typo-glass-720x1280.png` (glassmorphism) |
| glslViewer | 3.5.2, BSD-3 — **non exécutable** (exige libavcodec.so.60, système en .62) | — | Différé ; ModernGL+Xvfb couvre le besoin shader |

### Design graphique/vectoriel — `design-motion/graphic/` (612 Mo, preuves `proofs-graphic/`)

`export PATH="$HOME/workspace/tools/design-motion/graphic/bin:$PATH"`

| Outil | Version / licence | Commande | Rend possible / limites |
|---|---|---|---|
| resvg (+usvg) | 0.51.0, Apache-2.0 | `resvg -w 720 -h 1280 in.svg out.png` | SVG→PNG rapide (1,3 s), dégradés/filtres. Preuve : `proofs-graphic/affiche-resvg-720x1280.png` |
| vtracer | 1.0.0, MIT | `vtracer --input logo.png --output logo.svg` | Vectorisation couleur. Preuve : `proofs-graphic/logo-vectorise-vtracer.svg` |
| potrace (+mkbitmap) | 1.16, GPL-2+ | `potrace logo.pbm -s -o logo.svg` | Vectorisation noir/blanc |
| ImageMagick `magick` | 7.1.2-37, licence permissive | `magick in.png -resize 360x640 out.png` | Resize/composite/effets, délégués webp/heic/jxl/rsvg |
| Inkscape | 1.4.4, GPL (AppImage extraite, pas de FUSE) | `inkscape in.svg --export-type=png --export-filename=out.png --export-width=720 --export-height=1280` | Actions vectorielles, PDF/EPS ; lent ~12,6 s/export → resvg en série |
| GIMP / Krita / Scribus | GPL — **différés** | — | GUI lourdes (234/364/133 Mo), headless fragile, RAM ; redondants avec magick+Inkscape pour l'automatisation. Voie apt prouvée bloquée (conflit libpoppler) |

### Animation 2D/3D + capture — `design-motion/anim3d/` (1,9 Go, preuves `proofs-anim3d/`)

| Outil | Version / licence | Commande | Rend possible / limites |
|---|---|---|---|
| **Blender** | **4.5.17 LTS, GPL — INSTALLÉ** (miroir officiel, download.blender.org en 403 sur cette IP ; corrige la note §6) | `~/workspace/tools/design-motion/anim3d/blender-4.5.17-linux-x64/blender -b --factory-startup -noaudio --python script.py` | 3D/texte 3D/motion. Preuve : `proofs-anim3d/blender-render-720p.png` (Cycles CPU 32 éch., 1280×720, 180 s sous charge). **Eevee/Workbench impossibles (pas de libEGL, prouvé)** → Cycles 8-32 échantillons + denoise, ~1-3 min/frame 720p |
| Playwright | 1.62.1, Apache-2.0 (Chromium headless shell préexistant réutilisé) | `cd ~/workspace/tools/design-motion/anim3d/playwright && node capture.mjs` | Screenshot + vidéo d'animation HTML/CSS/GSAP. Preuves : `proofs-anim3d/playwright-screenshot-720x1280.png`, `playwright-anim-2s-720x1280.mp4` (~1,6 s/frame avec backdrop-blur logiciel) |
| Natron | 2.5.0, GPL-2.0 (libs locales `anim3d/syslibs/`) | `LD_LIBRARY_PATH=~/workspace/tools/design-motion/anim3d/syslibs/extracted/usr/lib/x86_64-linux-gnu ~/workspace/tools/design-motion/anim3d/natron/Natron-2.5.0-Linux-x86_64-no-installer/NatronRenderer script.py` | Compositing nodal headless. Preuve : `proofs-anim3d/natron-test-720p.mp4`. Piège : régler la plage projet avant rendu script |
| VapourSynth | R82, LGPL-2.1+ | `~/workspace/tools/design-motion/anim3d/vapoursynth-venv/bin/vspipe -c y4m script.vpy - \| ffmpeg -i - out.mp4` | Filtres vidéo scriptés, 41 fps au test |
| Synfig / OpenToonz | GPL — **différés prouvés** | — | Synfig AppImage type 1 inutilisable sans FUSE ; OpenToonz aucun binaire Linux officiel |
| Rive / Cavalry / After Effects | **non installables** | — | Compte web / macOS-Windows / abonnement payant, pas de Linux local |

### Recettes extrêmes combinées (tout local, sans filigrane)

- **Pub motion 720×1280** : HyperFrames ou Remotion (titres GSAP/ressort, glassmorphism blanc) + polices OFL + voix synchronisée aux apparitions, export H.264 CRF 20.
- **Fond shader/3D** : ModernGL (Xvfb) ou Blender Cycles basse échantillonnage → frames → ffmpeg ; three.js via Playwright pour WebGL.
- **Affiche/logo** : SVG → resvg (rapide) ou Inkscape (actions/PDF) ; vectorisation logo via vtracer/potrace ; finitions magick/sharp.
- **Lottie** : génération python-lottie (AGPL : usage interne) → lecture lottie-web dans page capturée par Playwright.


## 9. Guide FLAMME — image/vidéo IA locale (12 déc. 2026, ~19:33 WAT)

Guide source : `~/workspace/guide-flamme/guide-texte.txt` — Open Generative AI
(gratuit, MIT, github.com/Anil-matcha/Open-Generative-AI). Mission 1 image :
moteur sd.cpp + modèle 2–7 Go (Z-Image Turbo / Dreamshaper 8) — **voir rapports
parallèles** (skills + sd.cpp image installés par d'autres groupes, résultats non
affirmés ici). Mission 2 vidéo : Wan2GP + Wan 2.1 1.3B, carte NVIDIA/AMD exigée
par le guide. Vérification vidéo ci-dessous sur docs officielles uniquement.

### Verdict vidéo sur cette machine : NON FAISABLE (aucun GPU, RAM mesurée 1,1 Gio disponible / 7,8 Gio total, swap 484 Mio entamé, 4 cœurs partagés)

| Modèle / outil | Exigence officielle documentée | Licence | Ici |
|---|---|---|---|
| **WanGP (ex-Wan2GP)** deepbeepmeep/Wan2GP | README actuel : « as little as 4 GB VRAM and 8 GB RAM », GTX 10XX→RTX 50XX ou AMD RDNA 2/3/3.5/4 ; install manuelle = torch CUDA (cu130/cu128), section Installation = Nvidia / AMD seulement, **aucun mode CPU-only documenté** (le CPU ne sert qu'à l'offload). Getting Started : ≥6 Go VRAM modèles de base, Wan 2.1 1.3B ≈6 Go VRAM | WanGP Community License 2.0 (gratuit maison/entreprise, sorties vendables avec crédit si vente directe, revente/hosting payant du logiciel interdits sans licence commerciale) | ❌ différé GPU |
| **Wan 2.1 T2V-1.3B** Wan-Video/Wan2.1 | 8,19 Go VRAM (config officielle, offload + T5 CPU), 5 s 480p en ~4 min sur RTX 4090 ; poids officiels 17,5 Go (transformer fp32 5,7 Go + UMT5-XXL bf16 11,4 Go + VAE 0,5 Go) — l'encodeur texte seul dépasse la RAM libre ×5 | Apache-2.0 (code + poids) | ❌ différé GPU |
| **FramePack** lllyasviel/FramePack | NVIDIA RTX 30/40/50 fp16/bf16, ≥6 Go VRAM, modèle 13B, téléchargement >30 Go ; poids ~42,9 Go (transformer 25,7 + encodeur ~15) chargés en RAM système en mode low-VRAM | Apache-2.0 (code) ; poids Hunyuan = licence Tencent | ❌ différé GPU (RAM ×20) |
| **LTX-Video 2B** Lightricks/LTX-Video | 2B distilled FP8 ≈4,5–4,8 Go de poids, ~8–12 Go VRAM documentés (Comfy-Org : 12 Go min / 16 reco, FP8 8–10), + T5-XXL ; 5 s 768×512 ~2 s sur H100. LTX-2.5 actuel : 32 Go VRAM min, 32 Go RAM, ~66 Gio poids | Code Apache-2.0 ; poids LTXV Open Weights License (OpenRAIL-M avant 0.9.6), licence commerciale payante si CA ≥10 M$ | ❌ différé GPU |
| **CogVideoX-2B** zai-org/CogVideo | diffusers FP16 dès 4 Go VRAM, INT8 torchao dès 3,6 Go VRAM (offload massif vers RAM, testé A100/H100, Ampere+) ; SAT FP16 18 Go ; poids + T5-XXL ≫ RAM libre | Apache-2.0 (code + poids 2B ; 5B = licence CogVideoX séparée) | ❌ différé GPU |
| **SVD / SVD-XT** stabilityai | Poids fp16 ~4,5 Go, <8 Go VRAM avec offload+chunking (diffusers), ~100 s (14 f.) / ~180 s (25 f.) sur A100 80 Go, 576×1024 | Stability AI Community License (non commercial par défaut, commercial sous conditions) | ❌ différé GPU + licence restrictive pour pubs clients |
| **AnimateDiff SD1.5** guoyww/AnimateDiff | Module mouvement ~1,6–1,7 Go + checkpoint SD1.5 (~4 Go) ; SDXL-beta officiel ~13 Go VRAM (1024×1024×16 f.), SD1.5 usuel 8–12 Go VRAM ; CPU théorique mais activations 16 frames + torch CPU ≫2 Go RAM et heures/clip sur 4 cœurs partagés | Code Apache-2.0 (+ mention « academic use » README) ; checkpoint SD1.5 = CreativeML OpenRAIL-M | ❌ différé GPU |
| **HunyuanVideo 13B** tencent/HunyuanVideo | Officiel : 45 Go VRAM (544×960×129 f.) / 60 Go (720×1280×129 f.), GPU NVIDIA CUDA, testé 80 Go ; poids FP8 = −~10 Go seulement | Tencent Hunyuan Community License (pas UE/UK/Corée du Sud, seuil 100 M MAU) | ❌ différé GPU 80 Go |

**Rien installé côté vidéo** (budget 7 Go non dépensé) : tout candidat exige
soit un GPU absent, soit des poids/encodeurs de 4,5 à 43 Go à charger en RAM
alors qu'il reste ~1,1 Gio disponible — installer forcerait swap/OOM et
saturerait les autres chats. La voie vidéo locale du guide FLAMME est donc
correcte pour un PC avec carte NVIDIA/AMD ≥6–8 Go VRAM + ≥16–32 Go RAM, et
inapplicable à cette VM. Alternatives en place ici : motion design local (§8),
clips hébergés gratuits sans filigrane selon règles utilisateur (§7.5).

### Commandes prêtes pour une machine GPU (≥8 Go VRAM, ≥32 Go RAM conseillés)

```bash
# WanGP + Wan 2.1 1.3B (voie du guide FLAMME)
git clone https://github.com/deepbeepmeep/Wan2GP.git && cd Wan2GP
conda create -n wan2gp python=3.11.14 && conda activate wan2gp
pip install torch==2.10.0 torchvision==0.25.0 torchaudio==2.10.0 --index-url https://download.pytorch.org/whl/cu130
pip install -r requirements.txt
python wgp.py --t2v-1-3B
# FramePack (RTX 30/40/50, ≥6 Go VRAM, >30 Go de poids)
git clone https://github.com/lllyasviel/FramePack && cd FramePack
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu126
pip install -r requirements.txt && python demo_gradio.py
# CogVideoX-2B / LTX-Video 2B / SVD via diffusers (≥8 Go VRAM, offload)
pip install -U diffusers transformers accelerate torch --index-url https://download.pytorch.org/whl/cu126
# puis CogVideoXPipeline / LTXPipeline / StableVideoDiffusionPipeline
# avec enable_model_cpu_offload() (voir docs officielles de chaque modèle)
# AnimateDiff SD1.5
git clone https://github.com/guoyww/AnimateDiff.git && cd AnimateDiff
conda env create -f environment.yaml && conda activate animatediff
python -m scripts.animate --config configs/prompts/v3/v3-1-T2V.yaml
# HunyuanVideo FP8 (GPU 80 Go recommandé)
git clone https://github.com/Tencent-Hunyuan/HunyuanVideo && cd HunyuanVideo
pip install -r requirements.txt  # poids FP8 depuis huggingface.co/tencent/HunyuanVideo
```


## 9. Image IA locale CPU — sd.cpp + DreamShaper 8 LCM (12 déc. 2026)

Guide FLAMME adapté à la machine (4 cœurs partagés, RAM disponible souvent
< 1,3 Gio, aucun GPU). Détail complet : `~/workspace/tools/sd-cpp/README.md`.
**Total 3,89 Go** (budget 8 Go), aucun compte/clé/paiement/filigrane.

| Outil | Version / licence | Commande | Test réel / limites |
|---|---|---|---|
| stable-diffusion.cpp (leejet) | release officielle `master-1234-066b4a5`, binaire Ubuntu 24.04 x86_64, sha256 GitHub vérifié, **MIT** | `~/workspace/tools/sd-cpp/bin/sd-cli` (+ `sd-server` Web UI locale) | backend CPU zen4 (AVX-512) chargé ; `--mmap --vae-tiling` pour RAM basse |
| DreamShaper 8 LCM (Lykon) GGUF Q4_0 | safetensors auteur HF `Lykon/dreamshaper-8-lcm` (2,13 Go, sha256 LFS vérifié) quantifié localement (1,63 Go), **CreativeML OpenRAIL-M** | `sd-cli -m ~/workspace/tools/sd-cpp/models/DreamShaper8_LCM-q4_0.gguf -p "<prompt EN>" -W 512 -H 512 --steps 6 --cfg-scale 1.5 --sampling-method lcm --seed 42 -t 4 --mmap --vae-tiling -o out.png` | 512×512 en **495 s** sous charge (sampling 314 s + VAE tuilé 179 s), RSS max 1 641 Mo, aucun OOM ; preuve `sd-cpp/tests/test-dreamshaper8-lcm-q4-512.png`. Lent : ne pas paralléliser avec un gros chantier |

Différés chiffrés : **Z-Image Turbo** (Apache-2.0, diffusion Q2_K 2,59 Go +
Qwen3-4B ~2,5 Go + VAE 0,34 Go, 16 Go RAM recommandés) jusqu'à RAM libre
stable ≥ 8-12 Gio ; **Open Generative AI** v2.1.0 AppImage 187 Mo (MIT,
GUI Electron headless fragile, pilote le même sd.cpp) — sd-cli/sd-server
couvrent le besoin. Complète rembg/Real-ESRGAN ONNX/OpenCV (§3), sans doublon.

## 10. Codacy, Verity, Biela.dev — ajoutés 12 déc. 2026, ~23:21 WAT

Demande utilisateur « ajoute ses outils dans ton ordinateur » (liens taaft).
Aucun compte créé, aucune clé saisie, aucun paiement. Skills installées
(ADMIS, catégorie « Développement logiciel ») : `codacy-local-analysis`,
`codacy-cloud-review`, `verity-codacy-agent-review`, `biela-dev-app-builder`.
Total skills : 9742 → 9746 dossiers.

### Codacy — analyse qualité/sécurité locale ✅ installé et testé

`~/workspace/tools/codacy/` (**1,6 Go** après purge caches), gratuit, sans
compte. Plateforme qualité/sécurité de code (SAST, secrets, SCA, complexité,
duplications). Prix officiels : **Developer 0 $ pour toujours = analyse
locale seulement** (CLI/IDE/agents, pas de dashboard cloud ni gates PR) ;
Team 18 $/dev/mois annuel (21 $ mensuel, ≤30 devs, 100 dépôts privés,
AI Reviewer, merge gates, gratuit open source, essai 14 j sans carte) ;
Business sur devis. Sources : codacy.com/pricing, docs.codacy.com.

| Outil | Version / licence | Commande | Test réel / limites |
|---|---|---|---|
| Codacy Analysis CLI (`@codacy/analysis-cli`) | 0.36.0, **MIT**, Node ≥20 + git ; ni Java ni Docker | `~/workspace/tools/codacy/bin/codacy-analysis init --auto` puis `analyze . --install-dependencies --parallel-tools 2` | Mini-projet Next.js/React+Python : 11 outils (ESLint 9, Ruff, Opengrep, Bandit, Pylint, Checkov, Trivy, Spectral, Prospector, Lizard, Jackson), 522 patterns, 2 issues sécurité trouvées, exit 1. Cloud/PR/gates = compte+token, ne pas créer sans accord |

Pièges mesurés : `analyze` sans chemin n'analyse rien (toujours `analyze .`) ;
premier run = 7 min 33 de téléchargements ; Trivy télécharge ~1,9 Go de base
de vulnérabilités dans `home/.codacy/cache/trivy` → supprimer après usage ;
wrapper confine HOME et pose `TAR_OPTIONS=--no-same-owner`. `container-scan`
exige Docker : absent. Usage : `analyze --diff`/`--staged` avant chaque
déploiement Vercel [boulangerie] / concours, code jamais envoyé. Le dépôt
officiel `codacy/codacy-skills` a déclenché une alerte de sécurité
d'exécution : aucun fichier copié, skills ci-dessus originales.

### Verity (Codacy) — CLI installé, revue impossible sur Linux ⚠️

`~/workspace/tools/verity/` (**35 Mo**). Porte qualité indépendante pour
agents de code : un modèle différent relit tour/commit/push avant PR, dans
Claude Code, + Trivy embarqué, verdict PASS/WARN/FAIL, mémoire Markdown.
Site https://verity.md/ ; CLI npm officiel `@codacy/verity-cli` 0.39.0,
licence propriétaire (Qamine Portugal, S.A.). **Free 0 $ sans carte**
(commit+push 10/session · 25/sem., tours 60/session · 300/sem., 1 vérif.
formelle/session) ; Pro 40 $/membre/mois ; Fleet 200 $/membre/mois. Aucun
compte Codacy requis, GitHub optionnel. Marketing « 2× plus de bugs » =
benchmark interne Codacy (23 tâches), pas une étude indépendante.
**Bloqué ici : Linux officiellement non supporté (macOS/Windows seulement)
et Claude Code absent** — `--version`, `--help`, `doctor` testés OK, aucune
revue réelle possible ; `verity init` non lancé (service + hooks + ~800 Mo
Trivy/Lean). Activation réelle : macOS/Windows + Claude Code.

### Biela.dev — AI App Builder SaaS, non installable localement

Builder d'apps IA hébergé type Lovable/Bolt (site/web/mobile/jeu/CRM/SaaS
par prompt, agents spécialisés, workspace cloud, JS/PHP/Python,
Supabase/Stripe/GitHub). Éditeur : TITAN LABS SOFTWARE DEVELOPMENT L.L.C
(Dubai, UAE). **Aucune installation locale officielle** : pas de
CLI/API/MCP/npm/pip/binaire/GitHub d'installation sur biela.dev — rien sous
`~/workspace/tools/biela/`, compte obligatoire, inutilisable hors ligne.
Ne télécharger aucun « installateur Biela » tiers. Prix officiels
(biela.dev/pricing) : **Free 0 $ = 1M tokens une seule fois, jamais
rechargé**, 1 h workspace, 3 projets, **aucun déploiement** ; LaunchPad
29 $/mois (10M tokens, 5 déploys Vercel) ; Creator Plus 59 $/mois ;
Builder Pro 199 $/mois ; packs 10M=39 $/40M=140 $/150M=450 $ (plan payant
requis). Sites arrêtés 30 jours après fin d'abonnement. Usage : prototype
rapide uniquement, prompt préparé avant d'ouvrir le compte Free ; ne
remplace pas Next.js+Neon+SASPay/Vercel ; 1 vidéo IA/mois max même en payant.

## 11. Vidéo locale SVD + Genmo Mochi — vérifiés 12 déc. 2026, ~23:54 WAT

Demande utilisateur : installer Stable Video Diffusion et Genmo Mochi en
local « gratuit illimité ». **Verdict : aucun des deux ne peut tourner sur
cette machine** (4 cœurs partagés, 7,8 Go RAM, ~0,7–2 Go libres selon
charge, **aucun GPU**). Aucun poids téléchargé, aucun compte créé.
19 skills installées (7 svd-*, 6 mochi-*/genmo-*, 6 video-locale-*),
total bibliothèque 10 044 dossiers / 10 043 skill.yaml.

### Stable Video Diffusion (SVD / SVD-XT 1.1, Stability AI)
- Image-to-video uniquement, 14 frames (XT : 25), 576×1024 (XT 1.1 :
  1024×576), ≤ 4 s, aucun contrôle texte. ~2,3 Md paramètres.
- Poids diffusers fp16 ~4,5 Go (> RAM libre) ; fp32 9,56 Go (> RAM totale) ;
  repo XT 32,6 Go. XT 1.1 gated Hugging Face (compte + licence + token).
- Plancher officiel diffusers : **< 8 Go VRAM** avec offload + chunking —
  GPU requis, aucun mode CPU officiel, aucun GGUF/ONNX CPU officiel.
  Référence officielle : ~100 s (SVD) / ~180 s (XT) par clip sur A100 80 Go.
- Licence **Stability AI Community License** : commercial gratuit sous
  1 000 000 USD de revenus annuels avec enregistrement obligatoire ;
  au-delà licence Enterprise. Pas MIT/Apache.
- PC requis : GPU NVIDIA 8 Go VRAM min pratique, 12–16 Go confortable,
  RAM 16–32 Go. Note : `~/workspace/tools/svd/README-VERIFICATION.md`.

### Genmo Mochi 1 Preview
- Text-to-video 10B (AsymmDiT) + VAE 362M + T5-XXL, **480p natif**
  (848×480, 30 fps, ≤ 163 frames ≈ 5,4 s) ; HD 720p annoncée non publiée.
- VRAM officielle : ~60 Go (≥1 H100) implémentation Genmo ; diffusers
  ≥42 Go pleine précision, ~22 Go bf16 ; ComfyUI FP8 <20 Go. Poids
  40–51,5 Go selon variante ; plus petit pack GGUF communautaire complet
  7,67 Go, toujours GPU CUDA en pratique. Aucun mode CPU officiel.
- Licence **Apache-2.0** confirmée : commercial permis, pas de filigrane.
- PC requis : 24 Go VRAM confortable (FP8/bf16), 12–16 Go limite basse
  GGUF lent, 80 Go voie officielle. Clone code officiel impossible sans
  authentification GitHub au contrôle ; aucun miroir non officiel pris.

### Correction « gratuit illimité »
Gratuit = licence/poids sans abonnement ni crédits. Pas illimité en
matériel : GPU, VRAM, électricité et minutes de calcul par clip restent
à la charge de l'utilisateur. Sur ce CPU, seules voies génération vidéo
réelles : AnimateDiff-Lightning SD1.5 (~2 min 40 de calcul par seconde de
vidéo, qualité SD1.5) ; FOMM/RIFE = transfert/interpolation, pas
génération. Recommandation : hébergé gratuit sans filigrane enchaîné +
motion design local (Remotion/HyperFrames) maintenant ; PC GPU équilibré
à viser : 16 Go VRAM + 32 Go RAM + NVMe 1 To (SVD facile, Mochi quantifié,
Wan/LTX 480–720p). Acheter pour SVD/Mochi seuls = mauvais calcul en 2026,
modèles figés dépassés à VRAM égale.

## 12. Vidéo locale HunyuanVideo-1.5 + CogVideoX — vérifiés 12 déc. 2026, ~23:58 WAT

Demande utilisateur : installer HunyuanVideo 1.5 et CogVideoX en local.
**Verdict : aucun des deux ne peut tourner sur cette machine** (4 cœurs
partagés, 7,8 Go RAM, 0,63–0,82 Go disponibles mesurés, aucun GPU,
116 Go disque libres). Aucun poids téléchargé, aucun compte créé.
12 skills installées ADMIS (5 hunyuanvideo15-*, 6 cogvideox*,
1 hunyuan-cogvideox-choix-pc-gpu), bibliothèque 10 059 dossiers
(10 044 au départ + 12 ici + 3 parallèles). Détail :
`~/workspace/tools/hunyuan-cogvideox/README-VERIFICATION.md`.
Sources officielles seulement : Tencent-Hunyuan/HunyuanVideo-1.5,
tencent/HunyuanVideo-1.5, zai-org/CogVideo (ex-THUDM), model cards
zai-org/CogVideoX-*, MODEL_LICENSE officiel.

### HunyuanVideo-1.5 (Tencent, 20 nov. 2025)
- DiT 8,3B, T2V/I2V, 480p/720p natifs, SR séparée 1080p, 121 frames
  défaut (≈5 s), 50 steps, aucun audio.
- Licence **Tencent Hunyuan Community** : ne s'applique pas UE/UK/Corée
  du Sud (confirmé pour 1.5, comme Avatar), licence séparée >100M MAU.
  Ni MIT ni Apache-2.0.
- Officiel : GPU NVIDIA CUDA, **14 Go VRAM min avec offloading**, Linux,
  Python ≥3.10 ; RAM non chiffrée (≥32 Go pratique en offload).
- Pack 720p ≈29–30 Go (transformer 16,6 bf16 / 8,3 FP8 distillé,
  Qwen2.5-VL-7B 9,4 FP8, ByT5 0,44, VAE 2,5, vision 0,86) ;
  pack FP8 minimal ≈20,6 Go > RAM totale. Aucun mode CPU/GGUF officiel.
- PC requis : 16 Go VRAM limite basse, 24 Go confortable 720p, 32 Go RAM.

### CogVideoX (2B / 5B / 5B-I2V / 1.5-5B)
- 2B/5B/5B-I2V : 720×480 imposé, 49 frames, 6 s, 8 fps, prompt EN
  ≤226 tokens, aucun audio. 1.5-5B : 1360×768, 16 fps, 5/10 s.
- Licences **différentes** : code + **2B Apache-2.0** ; **5B/5B-I2V
  CogVideoX LICENSE** (commercial = enregistrement gratuit,
  ≤1M visites/mois, droit chinois).
- VRAM diffusers optimisations complètes (testé A100/H100) : 2B dès
  4 Go FP16 / 3,6 INT8 ; 5B dès 5 BF16 / 4,4 INT8 ; 1.5-5B dès 10 / 7.
  SAT : 18 / 26 / 76 Go. Sans optimisations pic ≈×3.
- Poids : 2B ≈13,8 Go, 5B ≈21–22 Go, dont T5-XXL ≈9,5 Go porté par la
  RAM en offload (≥32 Go pratique). Aucun mode CPU/GGUF officiel.
- Temps officiel 50 steps : 2B ~90 s A100, 5B ~180 s, 1.5-5B 5 s
  ~1000 s A100 / ~550 s H100.
- PC requis : 8–12 Go VRAM (2B/5B 480p offload), 12–16 Go (1.5-5B lent),
  32 Go RAM. « GPU modestes » = VRAM seulement, pas RAM ni temps.

## 13. Wan 2.2 + LTX (dont LTX-2.5) — vérifiés 12 déc. 2026, ~23:59 WAT

Demande : installer Wan 2.2 et LTX en local. **Verdict : aucun des deux sur
cette machine** (4 cœurs partagés, 7,8 Go RAM, ~0,66 Go disponible mesuré,
aucun GPU). Aucun poids téléchargé, aucun compte créé. 8 skills installées
(ADMIS 8/8) : wan22-ti2v-5b-local-720p, wan22-a14b-moe-t2v-i2v-gpu,
wan22-animate-14b-personnage, wan22-quantification-gguf-fp8-vram,
ltx-25-audio-video-local-gpu, ltx-video-09x-2b-distilled-legacy,
ltx-licences-community-vs-apache, wan22-vs-ltx25-choix-pc-gpu.
Déjà présentes : wan21-13b-local-video, wan22-s2v, wan2gp-local-video,
ltx-video (hébergé RunAPI), ltx2 (Modal), ltxv2-video, video-locale-sdcpp-gguf-video.

### Wan 2.2 (Alibaba, Apache-2.0 code + poids, sorties libres)
- TI2V-5B (28 juil. 2025) : T2V+I2V, 1280x704/704x1280, 24 fps, 5 s en
  <9 min officiel ; **≥24 Go VRAM** script officiel (RTX 4090, flags offload),
  pack ~34,2 Go. ComfyUI communautaire dès 8 Go VRAM offload (doc ComfyUI).
- T2V-A14B / I2V-A14B : MoE 27B total / 14B actifs, 480P/720P, **≥80 Go VRAM**
  mono-GPU officiel ou multi-GPU FSDP/Ulysses, pack ~126 Go chacun.
- S2V-14B (26 août 2025, audio→vidéo, ~49 Go) et Animate-14B (19 sept. 2025,
  transfert/remplacement personnage, ~72 Go) : classe 80 Go officielle.
- Aucun mode CPU officiel ; GGUF/FP8 communautaires seulement. Pack TI2V-5B
  GGUF le plus léger ≈ 6,5 Go (diffusion Q2 1,85 + UMT5 quantifié + VAE 2,82)
  > RAM libre et budget 5 Go, heures/clip sur 4 cœurs : rien installé ici.
- Wan 2.5+ fermés/API : l'ouvert s'arrête à 2.2. « Meilleur open source
  global » = Wan-Bench 2.0 maison, pas un classement indépendant.

### LTX (Lightricks) — LTX-2.5 RÉEL
- Lignée : LTX-Video 0.9.x (2024-2025, **muet**, 2B/13B, FP8) → LTX-2
  (annoncé 23 oct. 2025, 19B) → LTX-2.3 (mars 2026, 22B, legacy) →
  **LTX-2.5 sorti le 11 août 2026**, recommandé, code Lightricks/LTX-2,
  poids Lightricks/LTX-2.5. Pas un nom de comparatif.
- **Audio synchronisé vrai dès LTX-2** (dialogue/ambiance générés avec
  l'image, multi-shot natif en 2.5) ; faux pour 0.9.x et pour Wan 2.2
  T2V/I2V/TI2V/Animate (muets ; S2V consomme un audio).
- LTX-2.5 : DiT 22B + Gemma 4 12B bundlé + VAE vidéo/audio, pack distilled
  officiel **~66 GiB**, défaut 1024x1536 24 fps 121 frames, 4K possible,
  `--quantization fp8-cast --offload cpu` officiels. **Aucun minimum VRAM
  grand public publié** (corrige le « 32 Go min » du §9 : estimation, pas
  chiffre Lightricks) ; arithmétique : 32 Go VRAM + 64 Go RAM plausible
  lent, 48-80 Go confortable.
- Licences : code Apache-2.0, poids **jamais Apache** — LTXV Open Weights
  (0.9.6+), LTX-2 Community (2/2.3), LTX-2.x Community (2.5) ; commercial
  gratuit sous 10 M$ de revenus annuels, payant au-delà. LTX-2.5 **gated**
  (compte HF + termes + token) : non téléchargé, règle aucun compte.
- LTX 0.9.8 2B distilled ~6,3 Go + T5-XXL : petit GPU 8-16 Go en legacy,
  toujours impossible ici (RAM + kernels GPU).

### Corrections
« Coût nul local » faux : licence gratuite, GPU/électricité/minutes par clip
à charge. PC à viser : 24 Go VRAM + 32-64 Go RAM (Wan TI2V-5B, voix off
imposée) ou 32 Go VRAM + 64 Go RAM (LTX-2.5 audio natif, compte HF accepté).
Sources officielles lues 12 déc. 2026 : huggingface.co/Wan-AI/Wan2.2-TI2V-5B,
github.com/Lightricks/LTX-2, github.com/Lightricks/LTX-Video.

## 14. Modèles vidéo 2026 — synthèse Veo/Hailuo/Pika/Wan/LTX/Hunyuan/CogVideoX/Mochi/MiniMax H3 (13 déc. 2026, ~00:00 WAT)

Machine : 4 cœurs partagés, 7,8 Go RAM, aucun GPU. Aucun modèle local ci-dessous ne tourne ici ; aucun poids téléchargé, aucun compte créé, aucun paiement. 32 skills installées dans ce chantier (hébergés 9, Wan/LTX 8, Hunyuan/CogVideoX 12, MiniMax H3 3), bibliothèque 10076 dossiers / 10075 skill.yaml.

| Modèle | Licence | Hébergé gratuit réel | Local VRAM/RAM | Verdict ici | PC requis |
|---|---|---|---|---|---|
| Google Veo 3.1 Lite / Omni Flash 1.2 (Flow) | Conditions Google, SynthID invisible | Flow 50 crédits/jour = 5 clips Veo Lite 720p ou 3 clips Omni 5 s 720p, sans filigrane visible ; Vids 10 générations/mois compte personnel | Hébergé seulement | ✅ voie gratuite n°1 | — |
| Hailuo AI (H3, 2.3) | Conditions MiniMax | Gratuit = téléchargement FILIGRANÉ, droits commerciaux au payant (Standard ~14,99 $/mois) | Hébergé (voir H3 local) | ❌ livrable gratuit | — |
| Pika 2.5 | Conditions Pika | Free = 0 crédit, rien ne se génère, pas de licence commerciale ; Starter 10 $/mois | Hébergé seulement | ❌ budget zéro | — |
| Wan 2.2 TI2V-5B | Apache-2.0 | — | ≥24 Go VRAM officiel, poids ~34 Go, muet, 720p 5 s <9 min officiel | ❌ | 24 Go VRAM + 32–64 Go RAM |
| Wan 2.2 A14B / S2V / Animate | Apache-2.0 | — | ≥80 Go VRAM officiel, poids 49–126 Go | ❌ | Station 80 Go |
| LTX-2.5 (réel, 11 août 2026) | LTX-2.x Community (<10 M$ gratuit), gated HF | — | Pack ~66 GiB, ~32 Go VRAM + 64 Go RAM estimés, vidéo+audio sync vrai | ❌ + compte HF | 32 Go VRAM + 64 Go RAM |
| HunyuanVideo-1.5 | Tencent Community, exclut UE/UK/Corée du Sud | — | 14 Go VRAM min offload, pack ~29–30 Go, 720p, aucun audio | ❌ | 24 Go VRAM + 32 Go RAM |
| CogVideoX-2B | Apache-2.0 | — | Poids ~13,8 Go (T5-XXL 9,5), VRAM dès 3,6–4 Go offload, 720×480 8 fps | ❌ | 8–12 Go VRAM + 32 Go RAM |
| CogVideoX-5B/I2V, 1.5-5B | Licence custom, enregistrement commercial, ≤1M visites/mois | — | Poids ~21–22 Go, VRAM dès 4,4–10 Go offload | ❌ | 12–16 Go VRAM + 32 Go RAM |
| Mochi 1 | Apache-2.0 | — | ~60 Go VRAM officiel, ~22 Go bf16, 480p natif | ❌ (déjà traité §11) | 24 Go VRAM confortable |
| MiniMax H3 | Community, exclut UE/UK/Corée/USA, Bénin couvert | LoreMotion gratuit illimité 720p ≤5 s sans filigrane commercial annoncé (pub avant rendu) ; Movoa 480p/4 s personnel, file ~1 h ; Hailuo gratuit filigrané | H3-Base 768p seulement, plus petit pack quantifié ~42,5 Go, GPU 8–24 Go VRAM + 32 Go RAM, vidéo+audio sync vrai | ❌ local, ✅ hébergé LoreMotion | 16 Go VRAM min, 24 confortable |

Meilleure voie gratuite réelle aujourd'hui : Google Flow (5 clips Veo Lite ou 3 clips Omni 5 s 720p/jour) + Vids en réserve (10/mois) + LoreMotion pour MiniMax H3 720p 5 s illimité sans filigrane + Movoa en repli, motion design local Remotion/HyperFrames. Corrections : « meilleur open source global » non prouvé, « coût nul local » faux (GPU/électricité/temps), « Pika gratuit » = 0 crédit, « Hailuo gratuit » = filigrané, LTX-2.5 et MiniMax H3 réels mais licences communautaires territoriales et GPU sérieux requis.

## 15. Vmake Labs e-commerce (13 déc. 2026, ~00:06 WAT)

Demande : installer Vmake (e-commerce). **Verdict : SaaS seulement, rien
d'installable localement gratuitement sans compte.** Aucun compte créé,
aucune clé, aucun paiement, aucun SDK téléchargé. 12 skills installées
(ADMIS 12/12) : vmake-labs-ecommerce-ugc, vmake-product-showcase-video,
vmake-ai-avatar-product-video, vmake-recreate-video-ecommerce,
vmake-video-enhancer-upscaler, vmake-background-remover-product,
vmake-product-image-cleanup, vmake-video-translator-lipsync-ecommerce,
vmake-pricing-credits-commercial-check, vmake-api-sdk-quota-integration,
ecommerce-product-video-local-alternative-vmake,
[boulangerie]-product-video-whatsapp-720p. Bibliothèque 10090 dossiers /
10089 skill.yaml (parallèles inclus).

- Officiel : vmake.ai, Vmake Labs, opérateur Starii Tech Pty Ltd
  (Australie). Workflows Product Showcase / AI Avatar Video / Recreate
  Video, UGC shoppable depuis image/URL produit, modèles tiers selon plan
  (Seedance, Sora, Veo, Kling), enhancer/upscaler, background remover,
  noise reducer, captions, traducteur doublage/lip-sync, image cleanup.
- Free 0 $ : 20 crédits/jour valables 1 jour, export 720p, filigrane
  visible, modèles limités, personnel non commercial (CGU). Test seulement,
  jamais livrable client (règle aucun filigrane).
- Plus 9,99 $/mois : 1000 crédits/mois 30 jours, 1080p, commercial inclus,
  outils core 10 fichiers/jour. Pro 29,99 $/mois : 4500 crédits, 2K/4K,
  50/jour. Prix parfois masqués sans connexion sur page officielle :
  revérifier avant tout paiement. Coût crédits par génération variable
  selon modèle/durée/résolution, affiché dans l'app.
- API HTTP + SDK Python + CLI officiels existent, mais compte développeur
  + paire de clés + quota/facturation usage requis : non installés.
- Watermark & Text Remover : uniquement contenus propres/droits détenus,
  jamais contournement filigrane tiers ni nettoyage d'export gratuit.
- Alternative budget zéro déjà installée : rembg, Real-ESRGAN ONNX,
  sd.cpp DreamShaper (décors), Remotion/HyperFrames, Blender, ffmpeg,
  faster-whisper + chaîne Flow/Vids/LoreMotion H3/Movoa sans filigrane.
  Usage [boulangerie] : vrais produits, 720x1280, prix FCFA exacts, WhatsApp.
Sources officielles lues : vmake.ai/pricing, /ugc-video, /ai-video-agent,
/ai-creative-ads, /terms-of-service, /developers/docs (aperçus).

## 16. Blender / ComfyUI / DaVinci+Fusion / Natron — vérifiés 13 déc. 2026, ~00:13 WAT

Demande utilisateur 12 déc. 23:59 WAT (Blender, ComfyUI, Wan 2.2, LTX-Video,
CogVideoX, DaVinci Resolve + Fusion, Natron). Wan/LTX/CogVideoX : voir §12-14
(coordinateur parallèle). Machine : 4 cœurs partagés, 7,8 Go RAM, aucun GPU.

### Blender 4.5.17 LTS — ✅ déjà installé, revérifié
`design-motion/anim3d/blender-4.5.17-linux-x64/blender`, 1,1 Go, build
2026-11-24. Cycles CPU seulement (Eevee/Workbench impossibles, pas de
libEGL), ~1–3 min/frame 720p → inserts 3D courts seulement, jamais pub
entière. Preuve `design-motion/proofs-anim3d/blender-render-720p.png`.

### Natron 2.5.0 — ✅ déjà installé, revérifié
`design-motion/anim3d/natron/…/NatronRenderer`, 590 Mo, headless prouvé
(`proofs-anim3d/natron-test-720p.mp4`), GPL-2.0, aucun filigrane. Appoint
compositing (keying/roto/tracking), texte/titres faibles, stable de nov. 2022.

### ComfyUI 0.48.0 — ✅ installé + serveur testé, génération CPU non validée
Source officielle comfyanonymous/ComfyUI commit 6e6edc6 (12 déc. 2026),
GPL-3.0, `~/workspace/tools/comfyui/` (sources + venv dédié, 2,8 Go sans
modèle, torch 2.15.0+cpu, aucun custom node, aucun modèle, aucun compte).
Test 13 déc. : `--cpu --offline` prêt en ~45 s, RSS repos ~562 Mo,
/system_stats + /queue + 715 nœuds natifs OK, serveur arrêté après test.
Génération non testée volontairement : RAM libre ~1,9 Go, seul checkpoint
local DreamShaper 2,13 Go, risque OOM fp32 ; GGUF Q4 sd.cpp non lu
nativement. sd.cpp reste la voie image CPU prouvée (512², 8 min 15,
RSS 1,64 Go). Valeur ComfyUI ici : graphe/API, préparation workflows pour
machine GPU. Lancer en `--offline` (nœuds partner payants coupés), arrêter
après usage. Piège pip : TMPDIR hors /tmp (tmpfs 512 Mo). Skill :
`comfyui-cpu-local-muse`. Note : `tools/comfyui/README.md`.

### DaVinci Resolve + Fusion — ❌ NON installable ici (évalué 12 déc. 2026)
Édition gratuite Blackmagic 21.2.1 : Fusion nodal inclus, sortie UHD
3840×2160/60 i/s, aucun filigrane sauf effet Studio appliqué, commercial
permis. Blocages prouvés : exigences Linux officielles Rocky Linux 8.6 +
32 Go RAM + GPU discret ≥ 4 Go VRAM OpenCL 1.2/CUDA 12.8 contre Ubuntu
24.04, 7,8 Go RAM, aucun GPU (4× sous le minimum RAM). Téléchargement
officiel uniquement après formulaire d'enregistrement (zip ~2,5–3 Go,
installeur .run) — aucun compte créé, aucun miroir. Linux gratuit sans
H.264/H.265 ni AAC (transcoder DNxHR+PCM, MP4 final via ffmpeg).
Scripting Python = Studio depuis 21.1. Skills :
`davinci-fusion-motion-design`, `davinci-resolve-gratuit-linux-720p`
(+ `davinci-resolve` Studio, `resolve-color-grade` existantes). PC adapté :
32 Go RAM, GPU 8 Go VRAM, NVMe (Windows 32 Go avec Fusion, ou Rocky 8.6) ;
l'utilisateur télécharge lui-même l'installeur officiel.

### Comparatif alternative After Effects gratuite (pubs 720×1280, glassmorphism, synchro voix)
1. **HyperFrames/Remotion + GSAP** (installés, prouvés 720×1280) : glassmorphism
   CSS natif, synchro mot à mot frame-parfaite par code, 100 % scriptable.
   Rendu lent (~1,4 s/frame HyperFrames) mais tenable 30–60 s. Remotion
   gratuit individuel/≤3 employés ; HyperFrames Apache-2.0 sans compte.
2. **Blender** : inserts 3D courts Cycles basse échantillonnage seulement.
3. **Natron** : appoint compositing headless, pas motion design typographique.
4. **DaVinci+Fusion** : plus proche d'After Effects pour un humain sur PC
   GPU, inutilisable sur cette machine.

## 17. Lot B — vidéo+audio synchronisés et portrait/personnage CPU (13 déc. 2026, ~00:15 WAT)

Détail : `~/workspace/tools/lotb-portrait-cpu/README-LOTB.md`. Consommé **76 Mo**
(budget 4 Go), aucun compte/paiement, aucun poids téléchargé.

- **Testé réel** : warping TPS classique maison (NumPy + OpenCV installé),
  portrait synthétique dessiné en code, 512×512, 50 frames, 25 fps, 2 s,
  **583 ms/frame sous charge, RSS 265 Mo**, preuve
  `lotb-portrait-cpu/proof-tps-opencv-512.mp4`. Cartoon seulement.
  OpenCV 5 a retiré `createThinPlateSplineShapeTransformer`.
- **LivePortrait bloqué** : clone officiel KlingAIResearch présent
  (`lotb-portrait-cpu/LivePortrait/`, 9b294b3) mais **non exécuté**, contenu
  ayant échoué un contrôle de risque d'exécution ; accord explicite de
  l'utilisateur requis avant tout lancement, ne pas copier ses fichiers.
  Lu en texte : MIT, InsightFace non commercial, `flag_force_cpu` officiel,
  256×256, ~130M params, poids humains ~522 Mo, aucun chiffre CPU officiel.
- **Écartés** : FOMM (MIT, 256, ~729 Mo, 2019), TPSMM (MIT, 256, ~351 Mo),
  EDTalk-A (256, pack HF ~1,98 Go, Python 3.8, CPU non documenté),
  AniPortrait (diffusion SD1.5, ~10,3 Go poids, GPU 16-24 Go),
  DreamTalk (poids retirés, académique/non commercial),
  SadTalker (1 h 24/11 s prouvé ici).
- **Audio natif le plus léger** : Kandinsky 6.0 Video Lite 3B, MIT, 44 kHz
  lip-sync 5 s, mais **16 Go VRAM officiel + pack ~27,8 Go** ; LTX-2.5
  ~66 GiB, MiniMax H3 ~42,5 Go quantifié. **Aucun audio natif CPU** :
  hébergé gratuit sans filigrane (§14) ou assemblage muet + voix entière +
  conduite, synchro segment assumée, pas d'équivalence prétendue.
- Skills installées ADMISES AVEC RÉSERVE (admit-skill.py, dédup lots
  parallèles) : `kandinsky6-lite-audio-video`, `liveportrait-cpu-force-cpu`.
  Bibliothèque 10101 dossiers au contrôle. Consentement documenté écrit
  pour visage/conduite/voix de personnes réelles, partout.

## 18. Routes vidéo en ligne Freepik/Hunyuan/Flyne/Wan HF/Upsampler/FreePikai — vérifiées 13 déc. 2026, ~00:20 WAT

### Freepik AI officiel (devenu Magnific) — « no token caps » FAUX
- freepik.com/pricing redirige vers magnific.com/pricing « Magnific (formerly Freepik) ».
- Gratuit réel : 20 images IA/jour, 10 téléchargements stock/jour, aucun crédit,
  usage personnel + attribution obligatoire. Vidéo IA gratuite exploitable : NON.
- Payant USD hors TVA (facturation EUR) : Premium 20 $/mois (14,50 $ annuel,
  240 000 crédits/an), Plus 45 $ (33,75 $, 600 000/an, Relax mode), Pro 110 $
  (82,50 $, 1,5 M/an). Relax Plus/Pro : seul vidéo Free gens = Kling 2.5 720p
  (sinon 140 crédits/5 s), priorité plafonnée puis file lente, Fair Use.
  Incohérence pricing vs aide Premium+Kling : revérifier dans le compte.
- Modèles : Kling 2.1→4.0, Veo 3.1/Fast, Gemini Omni 1.1, Seedance 1.5→2.5,
  Hailuo 02/2.3, MiniMax H3, Runway Gen4/4.5/Act Two, Wan 2.2→3.0, PixVerse,
  Grok Imagine, lip-sync Omni Human/Veed Fabric. Luma non confirmé doc.
- Paiement Bénin : carte internationale récurrente ou PayPal adossé carte/banque,
  aucun Mobile Money. Compte indispensable, aucun créé, aucun paiement.
- Place chaîne : derrière Flow/Vids/LoreMotion/Movoa/CogVideoX, seulement si
  décision de payer. Skills : freepik-magnific-video-route,
  freepik-kling25-relax-720p-5s, freepik-model-picker-credits,
  freepik-license-payment-benin-check (4 ADMIS).

### Hunyuan Video EN LIGNE (Tencent) — « no token caps » FAUX
- Vitrine https://aivideo.hunyuan.tencent.com/ = page anglaise modèle 13B,
  exemples seulement, aucune génération/quota/droits prouvés, pas « illimité ».
- Yuanbao = Chine continentale, personnel non commercial, bloqué depuis Bénin
  sans contournement. Tencent Cloud Chine (identité chinoise) inaccessible.
- Voie légitime Bénin = Tencent Cloud International TokenHub hy-video-v1.5
  T2V/I2V 5 s fixe 720p fixe (9:16 via image 720x1280), clip 5 s = 0,24 USD ;
  pack gratuit intl sans quota vidéo listé ; compte pays Bénin immuable + carte
  internationale obligatoire. Filigrane footnote optionnel à ne pas envoyer.
- Place : hors chaîne gratuite, réserve payante bon marché après quotas gratuits,
  budget approuvé seulement. Skills : hunyuan-en-ligne-acces-benin,
  -tokenhub-api-i2v, -couts-quotas, -prompts-720p, -qa-chaine-gratuite (5 ADMIS).

### Flyne AI — vidéo gratuite sans cap, VRAI mais borné
- Officiel https://flyne.ai/ — éditeur Conditions : 6677 Tech Limited, Hong Kong.
  Homonymes écartés : Fyne, Flyte AI, FlyText.
- Gratuit sans inscription : MiniMax H3, 5 s, 480p, 9:16/16:9/1:1, 0 crédit,
  sans filigrane annoncé, aucun plafond total du nombre (file partagée, captcha
  manuel, historique local navigateur, prompt ≤ 2 000 car., texte seul ou
  exactement 2 images première/dernière frame). Audio non promis. Droits
  commerciaux gratuits AMBIGUS : tests/personnel, pas de pub client sans
  confirmation écrite.
- Usage : 480p -> upscale local Real-ESRGAN/ffmpeg -> 720x1280 annoncé upscalé.
  Place : après Flow/Vids/LoreMotion, secours sans quota, avant Movoa si file
  courte. Payant info packs 19,99–199,99 $. Skills : flyne-video-gratuit-sans-cap,
  flyne-deux-images-premiere-derniere, flyne-prompt-minimax-h3-5s,
  flyne-480p-vers-720p-vertical, flyne-limites-droits-prix (5 ADMIS).

### Wan 2.2 en ligne — HF Spaces
- Officiel TI2V-5B https://huggingface.co/spaces/Wan-AI/Wan-2.2-5B : PAUSÉ
  (crawl 9 juin 2026, revérifier live). Aucun Space Wan-AI A14B.
- Route réelle communautaire : https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster
  I2V A14B fp8+Lightning, 480x832, 16 fps, 5 s = 81 frames, sans filigrane
  code, muet, upscale 720x1280 à annoncer.
- ZeroGPU doc HF : anonyme 2 min/j, compte gratuit 5 min/j, reset +24 h,
  xlarge quota x2 → ~3-4 clips 5 s/j gratuit. Aucun multi-compte/contournement.
- Licence poids Apache-2.0 ; upload Space tiers = pas de visuel client sensible
  sans accord. Chaîne : Flow/Vids/LoreMotion → HF Wan → Movoa/CogVideoX.
  Skills : wan22-hf-space-route-officielle-vs-communaute,
  wan22-hf-space-i2v-14b-480x832-5s, wan22-hf-space-zerogpu-quota-chaine-gratuite.

### Upsampler (upsampler.com) — vidéo gratuite sans compte, quota petit
- Officiel https://upsampler.com (Delaware LLC). Clones SEO autres domaines écartés.
- https://upsampler.com/free-video-generator-no-signup : sans compte/pub/filigrane,
  T2V+I2V, 2-5 s, 480-512p. Modèles : LTX 2.5 (audio), LTX 2.3 (audio),
  Wan 2.2 14B (qualité, dernière frame, muet), Wan 2.2 5B (rapide, muet).
- Quota minutes GPU/jour ≈ 1 clip 5 s utile/jour ; compte HF optionnel = quota
  personnel (accord requis). Bot/script interdits, 18+.
- Droits FAQ : LTX-2.x Community + Apache 2.0, commercial annoncé, crédit non
  requis ; relire licence LTX avant gros volume.
- Upscale gratuit : RelayVSR/GAN quota, Real-ESRGAN navigateur illimité sans upload.
- Place : après Flow/Vids/LoreMotion, appoint 1 clip/jour, avant Movoa si quota
  intact. Skills : upsampler-video-gratuit-sans-compte,
  upsampler-choix-modele-wan-ltx, upsampler-clip-vertical-720p-5s,
  upsampler-upscale-video-gratuit-720p, upsampler-limites-licence-vigilance (5).

### FreePikai freepikai.net — ÉCARTÉ
- Ni Freepik.com ni Tencent (disclaimer propre), modèle Hunyuan non prouvé,
  promesses unlimited/no cap/no watermark/droits absolus non crédibles
  (licence Hunyuan réelle restrictive, exclut UE/UK/KR).
- Privacy = copie Terms, aucun éditeur/contact, contradiction propriété.
- Interdit : upload client/sensible, compte, paiement, chaîne gratuite.
  Skill vigilance : freepikai-vigilance-ecarte.

Chaîne gratuite consolidée : Flow → Vids → LoreMotion → Flyne (volume sans cap
480p) / Upsampler (1 clip/jour Wan/LTX) / HF Space Wan (3-4 clips/jour) →
Movoa → CogVideoX en ligne → motion design local. Freepik/Magnific et Hunyuan
TokenHub = réserves payantes seulement, budget approuvé. Aucun compte créé,
aucun paiement, aucun contournement. Total bibliothèque 10126 dossiers.

## 19. Lot C — interpolation / ralenti CPU + motion programmatique (13 déc. 2026, ~00:25 WAT)

Installé sous `~/workspace/tools/interpolation-cpu/` (**45 Mo**, budget lot
3 Go), détail et preuves `README.md` + `tests/` (mire 640×360 vérité 48 fps,
entrée 24 fps). Aucun compte/paiement/filigrane. 4 skills ADMIS :
rife-ncnn-cpu-interpolation-locale, opencv-dis-interpolation-rapide,
ffmpeg-minterpolate-fluidification, motion-programmatique-vs-ia-pub.

| Méthode x2 24→48 | 640×360 2 s | PSNR vs vérité | 720×1280 | RSS |
|---|---|---|---|---|
| **RIFE v4.6 ncnn CPU** `-g -1` (nihui 20221029, MIT, 20 Mo) | 15,8 s | 28,4 dB, contours les plus propres visuellement | ~1,3 s/frame interp. | ≤0,94 Go |
| **OpenCV DIS** fast (script local, Apache-2.0) | **5,1 s** | **31,1 dB** (mire graphique favorable, halo balle) | 1 s en 8,1 s | ≤0,28 Go |
| ffmpeg minterpolate mci/aobmc/bidir | 8,5 s | 25,8 dB, déformations | 1 s en 20,0 s | ≤0,48 Go |
| RIFE 4.26 ONNX CPU (poids MIT 22 Mo, vs-mlrt) | 48,7 s | 29,2 dB | ~5,5 s/frame | ≤1,17 Go |
| ffmpeg framerate/blend | 0,8–1,0 s | 24,9 dB, fantôme | — | 0,12 Go |

- ⚠️ **RIFE ncnn fonctionne en CPU pur malgré l'absence de Vulkan** :
  affiche `vkCreateInstance failed -9` mais exit 0 et sortie correcte
  prouvée (frame unique PSNR 35,4 dB vs vérité). Commande :
  `interpolation-cpu/interpolate-rife-ncnn.sh in.mp4 out.mp4`.
  Zip officiel complet 431 Mo purgé, seul binaire + modèle v4.6 gardés.
- Pub 30 s 720×1280 24→48 extrapolée : DIS ≈4 min, RIFE ncnn ≈15 min,
  minterpolate ≈10 min, RIFE ONNX ≈66 min. Ralenti 0,5× = x2 puis
  `setpts=2*PTS` (testé). Couper aux changements de plan avant.
- Écartés prouvés : Practical-RIFE PyTorch (python ≤3.11 vs 3.12,
  numpy≤1.23.5, torch ~0,7 Go à dupliquer, poids Google Drive ; mêmes poids
  en ncnn/ONNX ci-dessus), FILM Google Apache-2.0 (TensorFlow 2.6.2,
  python ≤3.9, Docker GPU, poids Drive), VapourSynth mvtools (plugin absent
  du venv, build exige fftw3f+autotools absents, GPL-2), RIFE 4.17 lite ONNX
  (testé plus lent 61,5 s, 27,7 dB, purgé).
- **Motion programmatique = alternative livrable pubs** (déjà installé §8) :
  Remotion ~85 s/3 s 720×1280 (pub 30 s ≈14 min, gratuit ≤3 employés),
  HyperFrames 1 min 39/2 s Apache-2.0, Playwright ~1,6 s/frame, Blender
  Cycles 1–3 min/frame, ffmpeg quasi temps réel. Texte/prix FCFA/WhatsApp
  exacts et retouchables, zéro crédit/filigrane ; ne remplace ni personnage
  réaliste parlant ni scène filmée. Hybride : clip IA gratuit + habillage
  code + fluidification RIFE ncnn.

## 20. PixVerse — SaaS vidéo, gratuit test seulement (13 déc. 2026, ~00:44 WAT)

### PixVerse pixverse.ai — gratuit 540p filigrané non commercial, hors chaîne livrable
- Identité : AIVORA PTE. LTD. (Singapour), modèles V6 Max/C1/V6/V5.6/V5,
  text/image-to-video, première+dernière image, audio natif optionnel,
  lip-sync, avatar, effets ; 1–15 s modèles récents, 360p–1080p, 9:16.
- Gratuit Basic réel : compte obligatoire, 60 crédits inscription +
  30 crédits/jour (collecte quotidienne, expiration fin de jour UTC),
  sortie 540p maximum, filigrane PixVerse, outputs non-commerciaux.
  Coût Web exact d'un clip 5 s non publié sans compte.
- Verdict règles utilisateur : échoue 720p + sans filigrane + commercial.
  Test de prompt/mouvement seulement, jamais livrable client. Ne jamais
  masquer/recadrer le filigrane ni multi-comptes pour regagner des crédits.
- Payant (info, budget approuvé seulement) : Standard 10 USD/mois ou
  8 USD/mois annuel (96 USD/an, prix vérifiés 15 oct. 2026, checkout à
  reconfirmer), 1200 crédits/30 jours + 60/jour, 720p sans filigrane,
  commercial modèles PixVerse seulement ; Pro 30, Premium 60, Ultra 199.
  Modèles tiers et templates : règles propres, pas couverts automatiquement.
- API officielle payante (225 crédits = 1 USD ; V6 720p 5 s ≈ 0,20 USD
  sans audio, 0,27 USD avec), clé requise, crédits API séparés des Web,
  aucun quota gratuit API garanti. CLI officielle npm réservée abonnés.
  MCP distant officiel documenté, clé requise, URL à confirmer.
- Local : aucun poids/code d'inférence officiel, SaaS seulement, rien
  installé sur le PC. Bénin non nommé officiellement ; paiements Stripe/
  PayPal/Alipay/Apple/Google, Mobile Money non documenté.
- Place chaîne : hors chaîne de livraison, banc d'essai gratuit éventuel
  ou réserve payante. Chaîne inchangée : Flow → Vids → LoreMotion →
  Flyne / Upsampler / HF Wan → Movoa → CogVideoX en ligne → motion
  design local.
- Skills créées 5 ADMIS : pixverse-route-web-gratuite-verdict,
  pixverse-i2v-720p-workflow-prompt, pixverse-modeles-choix-v6-c1-v56,
  pixverse-api-cli-mcp-limites, pixverse-licence-credits-paiement-benin.
  Skill préexistante `pixverse` (inference.sh payant à la seconde)
  conservée, distincte. Aucun compte/paiement/clé. Total bibliothèque
  10135 dossiers / 10134 skill.yaml.

## 20. ZSky AI — réel et illimité en gratuit, mais filigrané : brouillons seulement (13 déc. 2026, ~00:47 WAT)

### ZSky AI — VRAI mais borné par le filigrane, hors chaîne livrable
- Officiel https://zsky.ai/ — éditeur ZSky LLC (États-Unis), fondateur présenté Cemhan Biricik, 18+ requis. Homonymes écartés : FutureVisionAI, COurage Aims, zskyworlds.com, APK tiers ; app officielle package com.zskyai.app.
- Gratuit réel : compte requis sans carte, génération image/vidéo illimitée annoncée sans crédits, vidéo 5 s max HD mode Fast 720p avec audio synchronisé, image 720p, image-to-video/FFLF/keyframes/lip-sync, file partagée, un job à la fois via MCP, suppression après 7 jours, créations publiques Explore par défaut et entraînement possible sauf opt-out email.
- Filigrane visible « MADE WITH / zsky.ai » sur images et vidéos gratuites ; retrait/masquage/recadrage interdits (CGU §6.4), marques invisibles possibles. Usage commercial autorisé dès le gratuit, sans white-label ni revente.
- Prix payant : Pro 19 $/mois (15,20 $/mois en annuel), 1080p/10 s, filigrane visible retiré ; Max 99 $/mois (79,20 $ en annuel), 2K/4K/30 s, white-label, API incluse. API REST officielle payante dès le premier appel, prépayé dès 10 $, Fast 0,10 $/s jusqu'à 1280 px, clip 5 s HD ≈ 0,50 $. MCP hébergé officiel https://zsky.ai/mcp gratuit avec compte, mêmes limites filigranées ; adaptateur MCP local = proxy vers API payante. Aucun modèle local, poids ouvert, CLI officiel ni self-hosted utilisateur.
- Paiement Bénin / compte : gratuit accessible selon l'éditeur, payant USD carte internationale via Stripe, aucun Mobile Money ni prix FCFA. Aucun compte créé, aucun paiement, aucune clé, aucune connexion MCP.
- Place chaîne : hors chaîne livrable gratuite à cause du filigrane — brouillons/tests de prompts et mouvements seulement, clip final régénéré propre. Chaîne livrable inchangée : Flow → Vids → LoreMotion → Flyne / Upsampler / HF Space Wan → Movoa → CogVideoX en ligne → PixVerse selon limites vérifiées → motion design local. ZSky Pro/API = réserve payante seulement sur budget approuvé.
- Skills : zsky-video-gratuite-filigrane, zsky-clip-5s-720p-brouillon, zsky-prompt-image-to-video, zsky-droits-filigrane-tarifs, zsky-mcp-api-chaine-qa (5 ADMIS).
- Aucun compte créé, aucun paiement, aucun contournement. Total bibliothèque après installation : voir comptage final du rapport ZSky.

## 21. FreeClipix — Ken Burns navigateur, tag de coin : hors chaîne livrable (13 déc. 2026, ~00:53 WAT)

### FreeClipix — brouillon décor statique conditionnel, pas un vrai image-to-video
- Identité : domaine officiel https://freeclipix.com/ ; éditeur développeur indépendant anonyme, sans société ni juridiction publiées ; About/Terms/Disclaimer maj 4 déc. 2026, Privacy 30 nov. 2026 ; domaine listé parmi les enregistrements du 4 déc. 2026 (annuaire tiers), service très récent sans historique. Homonymes écartés : Clippix AI, ClipX, FreeClip, FreeClipping.ai, FlexClip.
- Fonction réelle : phrase texte (styles Cinematic/Realistic/Anime/3D/Watercolor/Pixel) ou photo importée ; un modèle image FLUX ouvert (variante non nommée, service tiers non identifié) peint une image fixe, puis le navigateur applique mouvement de caméra (zoom/pan/tilt/orbit), étalonnage et grain et assemble la vidéo localement. Sujets immobiles : pas de marche, parole, lip-sync, audio ni présentatrice. Ken Burns amélioré, pas un modèle vidéo temporel.
- Gratuit réel : illimité annoncé sans crédits ni compteur, aucun compte ni mot de passe, aucun plan payant ; MAIS e-mail obligatoire pour débloquer le téléchargement (transmis à l'opérateur via FormSubmit, fausse adresse interdite), et malgré « No Watermark » en titre, la FAQ reconnaît un petit tag du site dans un coin. Durée/résolution/format/fps/audio non documentés : 720p, 720x1280, 9:16 et 5 s non confirmés sans export test mesuré.
- Droits/privacy : usage personnel et commercial autorisé par CGU/Disclaimer, subordonné aux droits tiers, sortie qualifiée de brouillon ; chaîne de licence FLUX amont invérifiable. Prompts envoyés au tiers non nommé (entraînement inconnu), photos lues dans le navigateur selon l'éditeur, hébergement Cloudflare. Aucune restriction géographique énoncée, accès Bénin non testé par export ; aucun paiement, Mobile Money sans objet.
- API/CLI/MCP/local : aucun officiel, SaaS navigateur seulement, rien installé sur le PC ; CGU interdisent surcharge/scraping du calcul gratuit, aucune automatisation sanctionnée. Service peut changer, pauser ou s'arrêter à tout moment.
- Place chaîne : hors chaîne de livraison (tag de coin = filigrane de fait, 720p non prouvé, aucun vrai mouvement du sujet), réserve d'urgence décor/produit statique seulement après export test mesuré propre (aucun tag, 720x1280, licence relue, accord e-mail). Chaîne inchangée : Flow → Vids → LoreMotion → Flyne / Upsampler / HF Wan → Movoa → CogVideoX en ligne → motion design local ; PixVerse/ZSky/FreeClipix hors chaîne.
- Skills créées 3 ADMIS : freeclipix-vigilance-verification, freeclipix-ken-burns-brouillon, freeclipix-droits-privacy-email. Aucun compte/e-mail/paiement/clé, aucun contournement. Total bibliothèque observé après installation : 10148 dossiers / 10147 skill.yaml (installations parallèles BotGo incluses).

## 21. BotGo — botgo.ai vidéo/image à tester, botgo.io écarté WhatsApp (13 déc. 2026, ~00:52 WAT)

### BotGo AI botgo.ai — gratuit 720p annoncé, filigrane non prouvé
- Identité : https://botgo.ai/ , éditeur indiqué VIRTUAL CAPITAL LTD.,
  [email], pays/adresse non publiés clairement. SaaS navigateur,
  rien à installer, aucune API/CLI/MCP officielle publique, automatisation
  bots/scripts interdite par CGU. Aucun compte créé.
- Fonctions : texte/image→vidéo, première/dernière image, 9:16, Explore/
  Recreate/Remix ; modèles propres BotGo Video/Image, tiers annoncés
  Seedance/Kling/Veo/MiniMax/Wan/Grok (plusieurs en réalité payants).
- Gratuit réel : compte Google/email, aucune carte, crédits inscription +
  quotidiens (montant NON publié), BotGo Video 2.5 Flash 720p clips 4–12 s,
  BotGo Image 2.5 Flash jusqu'à 4K annoncé, Unlimited Mode file d'attente.
  Coûts tarifs : Flash 720p 10 crédits/vidéo, Video 2.5 720p 50 crédits/5 s.
- Filigrane/droits : page tarifs réserve « No-watermark outputs », licence
  commerciale, privé, stockage permanent aux plans payants Plus/Pro/Max/
  Ultra ; gratuit sans filigrane NON garanti, droits commerciaux ambigus
  (CGU larges vs FAQ selon modèle/plan). Public Visibility = créations et
  prompts publics Explore, licence perpétuelle à BotGo : désactiver.
- Prix payants : montants officiels non récupérés (« Loading current
  prices… »), source tierce ~30/60/120/400 USD/mois NON prouvée. Paiement
  carte/Stripe/Apple Pay/Google, renouvellement auto, remboursements
  limités, aucun Mobile Money Bénin documenté.
- Verdict : hors chaîne livrable jusqu'au test contrôlé 1 clip 5 s
  720x1280 (filigrane, quota, file, résolution, visibilité, cohérence).
  Si propre : maillon après Flow/Vids/LoreMotion ; si filigrané :
  brouillons seulement. Chaîne inchangée Flow → Vids → LoreMotion →
  Flyne/Upsampler/HF Wan → Movoa → CogVideoX en ligne → motion local.

### Botgo botgo.io — homonyme chatbot/CRM, ne pas connecter WhatsApp
- Botgo Technologies Pvt. Ltd., Noida, Inde : chatbot no-code, CRM
  CircleOne, automatisation, WhatsApp/Messenger/Telegram. Essai CRM
  15 jours sans carte, prix officiel non publié, données en Inde.
- API WhatsApp officielle Meta non prouvée : risque bannissement.
  Ne jamais connecter le numéro [boulangerie] sans preuve écrite, opt-in,
  quotas et frais Meta. Alternatives : WhatsApp Business officiel,
  site [boulangerie] existant, SASPay seul paiement concours.
- Tencent tencent-connect/botgo (SDK QQ) écarté, sans rapport.
- Skills créées 5 ADMIS : botgo-ai-video-gratuite-verdict,
  botgo-clip-720p-test-filigrane, botgo-droits-prix-paiement-benin,
  botgo-homonymes-io-chatbot-crm, botgo-usages-[prénom]-[boulangerie]-concours.

## 22. Fliki et Opus Clip — crédits vérifiés, hors chaîne livrable gratuite (13 déc. 2026, ~00:54 WAT)

### Fliki — « 36 crédits/mois » FAUX : 3 crédits/mois, filigrane, non commercial
- Identité : https://fliki.ai/ , SaaS navigateur texte→vidéo + voix IA, interface anglaise, aucun CLI/MCP/installation locale officiels, rien installé sur le PC. Compte requis pour générer/exporter ; aucun compte créé, aucun paiement, aucune clé.
- Crédits réels : Free officiel 3 crédits/mois sans carte (pricing + FAQ concordants), réinitialisés à la date d'inscription, non reportables. « 36 » = 3 × 12, total annuel affiché en vue annuelle du pricing, recopié par erreur par des sites tiers. Incohérence officielle : fliki.ai/llms.txt dit 5/mois, pricing/FAQ disent 3 — retenir 3.
- Valeur d'un crédit : voix IA 0,25 (bleu) à 2–3 (violet) crédit/min, workflow vidéo 0,5/run, export vidéo 0,1/min refacturé à chaque export, images IA de base 0,05 ; vidéo IA et avatars/lip-sync absents du Free. Concrètement 3 crédits ≈ 3 pubs brouillon de 30 s en voix verte ou ~3 min d'audio seul.
- Filigrane/licence/résolution : vidéo Free 720p avec filigrane Fliki incrusté, retrait seulement en payant puis ré-exportant ; aucun droit commercial en Free (pub [boulangerie], épisode monétisé exclus). MP3 Free annoncé sans filigrane audio mais toujours non commercial : brouillon d'écoute seulement.
- Voix françaises : 42 annoncées, aucun accent béninois/Afrique de l'Ouest ; Free = sous-ensemble des 300 voix, aucune ultra-réaliste, moteur parfois allégé ; qualité FR non testée (aucun compte), à valider à l'oreille sur échantillons publics avant comparaison à Bella. Clonage payant seulement, consentement documenté obligatoire.
- Prix/API/Bénin : Standard 28 $/mois ou 21 $/mois en annuel (180 crédits, 1080p, sans filigrane, commercial, pas d'API) ; Premium 88 $ ou 66 $ annuel (600 crédits, API) ; API REST Premium/Enterprise seulement, aucun palier développeur gratuit. Paiement carte/GPay/Apple Pay, aucun Mobile Money documenté.
- Place chaîne : banc d'essai brouillon uniquement (storyboard narré, test voix FR), incompatible rythme Histoires de [prénom] et toute publication gratuite. Chaîne livrable inchangée : voix validée + Remotion/HyperFrames + ffmpeg + Whisper ; Fliki Standard seulement si une voix FR bat la référence à l'oreille et budget approuvé.
- Skills créées 6 ADMIS : fliki-credits-verdict-gratuit, fliki-voix-francaise-tts, fliki-video-verticale-720p-brouillon, fliki-licence-filigrane-commercial, fliki-api-premium-limites, fliki-usages-[prénom]-[boulangerie]-histoires.

### Opus Clip — « 60 crédits/mois » VRAI mais = 60 min de source, filigrane, non commercial
- Identité : https://opus.pro/ , SaaS longue vidéo → clips courts viraux, aucun modèle/CLI locale officielle de clipping, rien installé sur le PC. Aucun compte créé, aucun paiement, aucune clé. Une skill générique opus-clip préexistante conservée, non écrasée.
- Crédits réels : Free Forever 60 crédits/mois, reset mensuel sans report (help.opus.pro, maj 8 déc. 2026). 1 crédit = 1 minute de vidéo originale importée : 60 crédits = 60 minutes de source/mois, pas 60 clips (session GCI 2 h = 120 crédits = 2 mois de gratuit). Agent Opus : 60 crédits gratuits une seule fois, allowance séparée.
- Filigrane/licence/résolution : filigrane logo sur Free et essai Pro, retiré seulement en payant ; export MP4 jusqu'à 1080p mais fenêtre et médias expirés après 3 jours, 9:16 seulement, pas d'éditeur ni Virality Score ni API en Free. Licence : gratuit personnel non-commercial, commercial réservé aux payants — inutilisable en livrable [boulangerie]/client/monétisation. Usage gratuit autorisé : repérage de moments (≤60 min source/mois), puis refaire le clip en local depuis la source propre ; jamais masquer/recadrer le filigrane.
- Sous-titres français : fr supporté non-bêta parmi 25+ langues ; précision « 97 %+ » = affirmation vendeur non mesurée, QA mot à mot obligatoire (INSTI/UNSTIM/GCI, prix FCFA). Fon/Mooré/Dioula/Pular non listés.
- Prix/API/Bénin : Starter 15 USD/mois (150 crédits, sans filigrane, éditeur, licence commerciale) = premier plan livrable ; Pro 29 USD/mois ou 14,50 USD/mois en annuel (300 crédits/mois/pack). API REST et MCP hébergé https://mcp.opus.pro/mcp payants uniquement. Bénin absent de la liste officielle des 99 pays supportés ; paiement Stripe/carte seulement, aucun Mobile Money.
- Place chaîne : hors chaîne de livraison gratuite ; banc de repérage occasionnel (GCI sur timeframe découpée) ou réserve payante dès 15 USD/mois + carte sur budget approuvé. Alternative livrable installée et illimitée : Whisper FR + ffmpeg + Remotion/HyperFrames → shorts 720×1280 sans filigrane, commerciaux (limite : pas de détection automatique de moments ni Virality Score en local).
- Skills créées 6 ADMIS : opusclip-gratuit-60-credits-verdict, opusclip-credits-calcul-source-minutes, opusclip-sous-titres-francais-qa, opusclip-alternative-locale-whisper-ffmpeg, opusclip-api-mcp-prix-benin, opusclip-usages-gci-concours-concert.
- Total bibliothèque observé après installation : 10184 dossiers / 10183 skill.yaml (installations parallèles incluses ; écart = claude-animation-kit sans skill.yaml).

## 23. Routes vidéo en ligne lot 13 déc. 00:58 WAT — VO4/AIFacefy/See Maker/Flaq, Vider/MidGenAI/Zorq, VideoPlus/Vidou/Perchance, FreeImageToVideo/Creen

Vérification documentaire sources officielles 13 déc. 2026. Aucun compte créé,
aucun paiement, aucun upload/génération test dans ce lot. 24 skills installées
(porte admit-skill.py), total observé 10184 dossiers / 10183 skill.yaml
(écart = claude-animation-kit). Classification globale à relancer.

| Service | Domaine / éditeur | Gratuit réel | Filigrane / licence gratuit | Place chaîne |
|---|---|---|---|---|
| VO4 AI | vo4.org, FLAQ TECH PTE. LTD. Singapour | 40 cr + 20/jour ; vidéo min 100 cr, i2v 200 cr ≈ 8 jours ; zéro vidéo jour 1 | Commercial exclu du gratuit | ÉCARTÉ vigilance |
| AIFacefy | aifacefy.com, éditeur non identifié | 40+20/jour ; i2v 200 cr, Kling 350, Veo 1200 | Contradictoire, non invocable | ÉCARTÉ vigilance, consentement visage |
| See Maker | seemaker.si ex-seevido.com, 6677 Tech Hong Kong | 40+20/jour, même math famille | Contradictoire | ÉCARTÉ vigilance |
| Flaq | flaq.ai, FLAQ AI PTE. LTD. Singapour | Outil gratuit sans compte annoncé illimité, MiniMax H3, dual-frame, audio ; durée/résolution/fps non publiés | Sans filigrane annoncé NON testé ; licence gratuit non écrite | CANDIDATE TEST après LoreMotion/Flyne/Upsampler/HF Wan, avant Movoa, si clip test 720x1280 propre ; assets non sensibles |
| Vider.ai | vider.ai, éditeur non identifié, pas de CGU lisible | Sans inscription, illimité annoncé, 1 tâche, 2-4 min/clip, résolution non publiée | Petit filigrane tout export gratuit (FAQ) ; droits faibles sans CGU | Hors chaîne, brouillons mouvement |
| MidGenAI | midgenai.com, droit indien, éditeur non nommé | Texte→vidéo sans inscription/crédit/plafond annoncé, ≤10 s, jusqu'à 1080p annoncé, pas d'i2v, audio non promis ; fair-use/file possibles | Sans filigrane annoncé à prouver export ; commercial CGU §8 | DANS chaîne complément après Flow/Vids/LoreMotion, B-roll texte→vidéo, avant Movoa si rapide ; jamais héros personnage/produit |
| Zorq AI | identité disputée zorqai.com/.io/zorq.io | Compte + crédits payants ; au mieux 50 cr uniques < Kling 5 s 85 cr | Sans filigrane/commercial = payant | ÉCARTÉ vigilance homonymes |
| VideoPlus | videoplus.ai, WAPU HongKong Ltd | Fast gratuit 5 s 720p 0 crédit sans inscription « unlimited » annoncé ; modèle non divulgué | Sans filigrane annoncé ; droits commerciaux gratuit NON prouvés | Après Flow/Vids/LoreMotion, volume itération avec Flyne/HF Wan avant Movoa, si 1er clip 720x1280 propre ; client seulement droits clarifiés |
| Vidou.ai | vidou.ai, anonyme (≠ Vidu vidu.com) | Sans connexion 5 s basse résolution 16:9 imposé | Sans filigrane annoncé ; droits contradictoires | Hors chaîne, échec 720p/vertical |
| Perchance vidéo | perchance.org, pages communautaires, aucun officiel vidéo | Slideshows images ≤768 px ; vraie vidéo = iframe HF LTX/Wan quota ZeroGPU ~2 min/jour | Ne couvre pas pages/modèles embarqués | Hors chaîne ; préférer HF Wan direct |
| FreeImageToVideo.ai | freeimagetovideo.ai, entrepreneur individuel, MiniMax H3 | 1 clip sans compte puis compte gratuit sans plafond quotidien ; 480p 4 s son natif, file 1 job | Aucun filigrane MAIS personnel seulement en gratuit | Hors chaîne commerciale/client ; brouillon sonore personnel |
| Creen | creen.ai, CODESAIL Ltd Hong Kong | « Illimité 26+ modèles » faux/non prouvé ; tests tiers login + ~100 cr/jour, 1-2 clips/jour | Sans filigrane = avantage payant ; licence/privacy ambiguës | ÉCARTÉ vigilance, interdit contenus clients |

Skills lot (24) : flaq-video-gratuit-minimax-h3, flaq-prompt-dual-frame-5s-vertical,
flaq-limites-licence-privacy-vigilance, flaq-api-payg-prix-modeles,
vo4-ai-credits-insuffisants-vigilance, aifacefy-credits-visage-privacy-vigilance,
seemaker-credits-migration-vigilance, vider-video-gratuite-filigrane,
midgenai-texte-video-gratuit, midgenai-limites-droits-privacy,
midgenai-prompt-clip-5s-720p, zorq-vigilance-homonymes-payant,
videoplus-fast-gratuit-720p, videoplus-prompt-image-to-video-5s,
videoplus-limites-droits-prix, vidou-gratuit-basse-resolution-vigilance,
vidou-premium-credits-droits, perchance-video-communautaire-vigilance,
perchance-ltx-wan-hf-quota, perchance-images-cousues-slideshow,
freeimagetovideo-gratuit-sans-cap, freeimagetovideo-480p-4s-vers-720p,
creen-modeles-annonces-vigilance, creen-credits-login-limites.

Chaîne consolidée : Flow → Vids → LoreMotion → Flyne/Upsampler/HF Wan +
VideoPlus Fast (volume, droits à clarifier) + MidGenAI (B-roll texte) +
Flaq (candidate test) → Movoa → CogVideoX en ligne → motion design local.
Tests navigateur live restant à faire avant production : Flaq, VideoPlus,
MidGenAI (1 clip chacun, ffprobe + 4 coins + file/quota).

## 24. Alternatives vidéo CPU lot A — Wan 2.1 1.3B GGUF testé, anciens modèles écartés, CogVideoX en ligne (13 déc. 2026, ~01:22 WAT)

Détail complet : `video-cpu-lot-a/README.md` (4,3 Go, budget 12 Go respecté).

### Installé + testé : Wan 2.1 T2V 1.3B via stable-diffusion.cpp
- sd.cpp supporte Wan 2.1/2.2 `vid_gen` (pas CogVideoX, pas AnimateDiff) ;
  Apache-2.0, 480p natif, 8,19 Go VRAM annoncés GPU.
- Pack : diffusion Q4_K GGUF 779 Mo (converti localement depuis fp16
  Comfy-Org 2 838 303 560 o, source supprimée) + UMT5-XXL Q4_K_S 3,3 Go
  (city96) + VAE Wan 243 Mo. Conversion 288,6 s, RSS 419 Mo.
- **Test réel : 320×192, 17 frames, 8 fps, 12 steps, seed 42 →
  1 221,7 s total (encode 78,7 s + sampling 629,8 s + VAE tuilé 509,3 s),
  RSS pic 3,14 Gio, clip 85 673 o sans filigrane**
  (`video-cpu-lot-a/tests/mini-clip-wan21-320x192-17f.mp4`, log + frames).
- Qualité basse à ces réglages (abstrait, couture tuilage) ; extrapolation
  832×480/49f/30 steps = 7–11 h. Verdict : preuve + décor d'urgence hors
  délai, production = hébergé. Un seul test lourd à la fois, `free -h` avant.

### Écartés chiffrés (aucun poids téléchargé)
LTX sd.cpp = 2.3/2.5 22 Md seulement ; AnimateDiff-Lightning 908 Mo mais
aucun motion-module dans sd.cpp et diffusers fp32 > RAM libre ;
ModelScope/Zeroscope CC-BY-NC + >100 Go RAM natif (doc OpenVINO) ;
Hotshot-XL SDXL ~6,8 Go VRAM GIF 1 s ; LaVie 13/40/42 Go par étage ;
VideoCrafter2 12,8 Go VRAM mesurés ; DynamiCrafter256 11,9 Go GPU officiel ;
SEINE ~16 Go VRAM.

### CogVideoX EN LIGNE uniquement (instruction utilisateur 00:11, aucun local)
- API officielle BigModel (docs.bigmodel.cn) : **CogVideoX-Flash gratuit**,
  CogVideoX-2 0,5 ¥, CogVideoX-3 1 ¥/vidéo (Z.ai : 0,20 $, 720×1280 natif,
  5/10 s, 30/60 fps, première+dernière frame). Compte+clé par l'utilisateur,
  clé via coffre sécurisé, filigrane à vérifier au 1er export.
- Sans compte : HF Space THUDM/CogVideoX-5B-Space (I2V 720×480 6 s 8 fps,
  file ZeroGPU, licence 5B enregistrement commercial) puis upscale+RIFE local.
- fal.ai cogvideox-5b rapporté retiré 7 nov. 2026 ; Replicate thudm
  ~0,34/0,48 $/run payant ; Qingying gratuit filigrané = test seulement.
- Skills lot A : wan21-t2v-13b-sdcpp-cpu-gguf, video-t2v-anciens-cpu-ecartes
  (ADMIS porte admit-skill), cogvideox-en-ligne enrichie.

### LivePortrait CPU — test reporté 13 déc. 2026 (RAM + contrôle risque)
- Confirmations utilisateur 01:23, 10:27 et 10:31 WAT reçues. Clone officiel
  KlingAIResearch 9b294b3, venv torch 2.5.1+cpu et poids humains 629 Mo
  prêts sous `~/workspace/tools/liveportrait/`. Licence MIT ; InsightFace
  buffalo_l bundlé non commercial (réserve client/commercial).
- **Non exécuté** : nouveau contrôle de risque d'exécution signalé pendant la
  préparation du test le 13 déc. ; confirmation renouvelée après ce
  signalement précis requise avant tout lancement/import du code du dépôt.
- **RAM insuffisante prouvée** 13 déc. ~10:31-10:34 WAT : mémoire disponible
  mesurée 322 Mio puis 383/485/441/373/143/287 Mio sur 2 min (total 7,8 Gio,
  swap libre ~520 Mio), productions parallèles en cours. Torch + poids
  629 Mo fp32 dépassent largement cette marge : risque OOM/swap élevé.
- Reprendre quand RAM disponible ≥ 2-3 Gio durable ET confirmation
  renouvelée : test minimal peu de frames, source synthétique/libre,
  mesures temps/frame + RAM pic + preuve vidéo. Skills déjà présentes :
  liveportrait-cpu-force-cpu, liveportrait-driving-expression,
  liveportrait-driving-video, liveportrait-reenactment.
- Verdict provisoire Histoires de [prénom] : transfert expressions/pose depuis
  vidéo de conduite, pas lip-sync audio natif ; pas d'usage commercial avec
  détecteur InsightFace bundlé sans remplacement/clarification.

## 25. context-mode (mksglu) — plugin local anti-gros-résultats, installé+testé MCP, non branché (13 déc. 2026)

Vérification source officielle https://github.com/mksglu/context-mode
(38 414 étoiles, créé 23 fév. 2026, 259 releases) + paquet npm audité
avant exécution. Détail : `context-mode/README.md`.

- Identité : plugin GRATUIT local pour 11 agents de code (Claude Code,
  Codex, Gemini CLI, Qwen Code, Pi, OMP, OpenCode, Copilot CLI, Kiro,
  VS Code Copilot, ZCode) — ni Cursor ni Muse dans la liste d'install.
  Hooks (PreToolUse/PostToolUse/SessionStart/PreCompact) + serveur MCP
  9 outils ctx_* (execute, batch, index, search, resume, stats, doctor,
  upgrade, purge) + skills ctx-doctor/stats/upgrade. Installation
  officielle Claude Code : `claude plugin marketplace add
  mksglu/context-mode` puis `claude plugin install
  context-mode@context-mode` ; voie npm générique `npm i -g context-mode`
  + `context-mode setup`. Prérequis Node >= 24.15.0.
- Version/licence : npm latest 2.2.17 (12 déc. 2026 21:56 UTC ; rythme
  très rapide, épingler la version), dist-tag next 2.0.0-next.40.
  Licence Elastic License 2.0 (source-available, PAS open source OSI) :
  usage/copie/modification gratuits y compris au travail ; interdit
  d'en faire un service hébergé/managé concurrent.
- Fonctionnement réel : les gros résultats d'outils sont exécutés/
  indexés hors conversation — scripts « Code Mode » dont seul l'imprimé
  revient (cap 16 384 B), index SQLite FTS5 local (Porter + trigram,
  BM25+RRF) sous `~/.context-mode/projects/<hash>/context.db`, journal
  de session + snapshot ≤ 2 048 B à la compaction. Bench vendeur
  (1er nov. 2026, 2.0.0-next.23) : médiane 99,4 % d'octets hors contexte
  sur 36 lignes ≥ 10 Ko — non reproduit ici, à lire comme chiffre vendeur.
- Sécurité/données : zéro télémétrie annoncée, 4 appels réseau listés
  (fetch URL demandé par l'agent avec anti-SSRF, check version doctor,
  upgrade npm/gh, install de l'agent). Audit local du tarball 2.2.17 :
  6,9 Mo, 40 fichiers, ZÉRO dépendance, aucun script postinstall, code
  bundlé .mjs, aucun endpoint analytics trouvé au grep (audit partiel,
  pas ligne à ligne). RISQUE CENTRAL : la « sandbox » n'isole rien —
  ctx_execute tourne comme l'utilisateur (fichiers, réseau, env sauf
  variables preload), deny-rules par correspondance de texte
  contournables par chaînes construites au runtime. Données indexées
  = copie locale des sorties/prompts/journal, purge via ctx_purge.
- Piège homonyme : Context Mode Gateway = service HÉBERGÉ payant séparé
  (compte + abonnement, requêtes via leur serveur, `npx
  @context-mode/cli`) — ne pas confondre, rien installé de ce côté.
- Machine mesurée 13 déc. : `claude` ABSENT (which exit 1), `codex`
  0.164.0-alpha.9 présent, Node v24.22.1 OK, RAM dispo ~0,6–1,1 Gio.
- Installé + testé : `~/workspace/tools/context-mode/app/` (npm local,
  --ignore-scripts, 6,9 Mo), AUCUN setup/branchement d'agent, aucun
  compte/clé/paiement. Test MCP stdio HOME temporaire : initialize OK,
  9 outils listés, ctx_execute JS correct (19 B retournés),
  ctx_index+ctx_search mot-clef retrouvé, DB créée, 0,49 s.
- Verdict : réel, gratuit, local, fonctionnel en MCP générique — mais
  AUCUN bénéfice automatique pour Muse (non supporté, pas de hooks
  Muse). Valeur ici : prêt à brancher sur Codex (décision explicite
  requise, setup modifie ~/.codex) ou le jour où Claude Code est
  installé ; modèle à copier pour nos propres gros résultats (scripter
  le résumé plutôt que lire brut). Ne pas présenter comme « économie de
  tokens Muse » active.
