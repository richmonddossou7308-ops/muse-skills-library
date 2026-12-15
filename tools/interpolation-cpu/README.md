# Interpolation / ralenti / fluidification CPU — lot C (13 déc. 2026)

Machine : 4 cœurs partagés, 7,8 Go RAM, aucun GPU/Vulkan. **Total installé :
44 Mo** (budget lot 3 Go). Aucun compte, aucun paiement, aucun filigrane.
Preuves : `tests/` (mire synthétique 640×360, vérité terrain 48 fps, entrée
24 fps = frames paires ; PSNR global sur 93 frames vs vérité).

## Résultats mesurés (x2, 24→48 fps)

| Méthode | 640×360, 2 s | PSNR vs vérité | 720×1280, 1 s (24→48) | RSS max |
|---|---|---|---|---|
| **RIFE v4.6 ncnn CPU** (`-g -1`) | **15,8 s** | 28,4 dB | ~1,3 s/frame interpolée (5→10 en 6,4 s) | 0,35–0,94 Go |
| **OpenCV DIS** (`interpolate-dis.py`, preset fast) | **5,1 s** | **31,1 dB** | **8,1 s** | 0,11–0,28 Go |
| ffmpeg `minterpolate` mci/aobmc/bidir | 8,5 s | 25,8 dB | 20,0 s | 0,19–0,48 Go |
| RIFE 4.26 ONNX CPU (onnxruntime) | 48,7 s | 29,2 dB | ~5,5 s/frame (3 interp. en 17,2 s) | 0,37–1,17 Go |
| ffmpeg `framerate` / `minterpolate=blend` | 0,8–1,0 s | 24,9 dB | — | 0,12 Go |

Lecture honnête : la mire (graphique net, damier, balle, barre rotative)
favorise DIS au PSNR ; visuellement (`tests/comparaison2-frame45.png`) RIFE
(ncnn et ONNX) donne les contours les plus propres, DIS laisse un halo autour
de la balle, minterpolate-mci déforme, blend/framerate = double image fantôme.
Sur vidéo naturelle/anime, RIFE est la référence qualité ; DIS est le plus
rapide et le plus léger. Extrapolation pub 30 s 720×1280 24→48 fps :
DIS ≈ 4 min, RIFE ncnn ≈ 15 min, minterpolate ≈ 10 min, RIFE ONNX ≈ 66 min.

## Installé

| Outil | Source officielle / licence | Commande |
|---|---|---|
| rife-ncnn-vulkan 20221029, modèle rife-v4.6 seul (20 Mo ; zip complet 431 Mo purgé) | github.com/nihui/rife-ncnn-vulkan, **MIT** | `interpolate-rife-ncnn.sh entree.mp4 sortie.mp4` — ⚠️ affiche `vkCreateInstance failed -9` (aucun Vulkan) mais **le CPU prend le relais, exit 0, sortie correcte prouvée** ; `-g -1` force le CPU |
| RIFE 4.26 ONNX (22 Mo, implémentation v2, 7 canaux) | poids Practical-RIFE **MIT**, conversion vs-mlrt external-models (AmusementClub, GPL-3.0 pour le code vs-mlrt, modèle MIT) | `venv-image/bin/python interpolate-rife-onnx.py in.mp4 out.mp4` — lent, à réserver aux courts clips / timestep arbitraire |
| OpenCV DIS (déjà installé, venv-image, Apache-2.0) | script local `interpolate-dis.py` | `venv-image/bin/python interpolate-dis.py in.mp4 out.mp4 [--preset medium]` |
| ffmpeg 8.1.2 (déjà installé) | `minterpolate` / `framerate` | `ffmpeg -i in.mp4 -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" out.mp4` |

Ralenti propre 0,5× : interpoler x2 puis `setpts=2*PTS` en gardant le fps
(testé : 1,98 s → 3,94 s à 48 fps). Couper aux changements de plan AVANT
d'interpoler, sinon fondu fantôme entre plans. Audio : remuxer après
(durée inchangée en x2 ; `atempo` si ralenti).

## Écartés (preuves)

- **Practical-RIFE (PyTorch)** : README python ≤3.11 (machine 3.12),
  `numpy<=1.23.5`, torch+torchvision à dupliquer (~0,7 Go torch seul mesuré
  dans le venv lipsync voisin), poids via Google Drive. Mêmes poids déjà
  disponibles en ncnn CPU + ONNX ci-dessus, plus légers. MIT.
- **FILM (Google)** : Apache-2.0 mais TensorFlow 2.6.2 épinglé (ère
  python ≤3.9, incompatible 3.12), image Docker GPU recommandée, poids
  SavedModel via Google Drive. Non installable proprement ici.
- **VapourSynth mvtools** : plugin absent du venv installé (core
  std/resize/text seulement, vérifié) ; build source exige fftw3f +
  autotools, absents ; GPL-2. Redondant avec DIS/RIFE.
- **RIFE 4.17 lite ONNX** : testé, plus lent ici (61,5 s) et PSNR inférieur
  (27,7 dB) que 4.26 → purgé.

## Motion design programmatique = alternative livrable (déjà installé, §8 registre)

Pour les pubs, le motion par code remplace la génération IA quand le contenu
est graphique/texte/produit détouré : rendu déterministe, texte net et exact
(prix FCFA, WhatsApp), aucun filigrane, retouche frame-parfaite, synchro voix
au mot près — là où l'IA hébergée déforme texte/prix et coûte des crédits.
Il ne remplace pas un personnage réaliste qui parle ni une scène filmée.

| Recette prouvée | Temps connu | Limites |
|---|---|---|
| Remotion 4.0.549 (gratuit individuel/≤3 employés) `design-motion/js`, preuve `proofs-js/remotion-glass-720x1280.mp4` | ~85 s pour 3 s 720×1280 à chaud (≈28× la durée ; pub 30 s ≈ 14 min) | licence entreprise ≥4 payante |
| HyperFrames 0.10.39 Apache-2.0 (HTML+GSAP, sans compte), preuve `proofs-js/hyperframes-720x1280.mp4` | 1 min 39 pour 2 s (~1,4 s/frame) | lent, compositions courtes |
| Playwright capture HTML/GSAP | ~1,6 s/frame avec backdrop-blur logiciel | — |
| Blender 4.5.17 Cycles CPU | ~1–3 min/frame 720p (8–32 échantillons) | Eevee impossible (pas de libEGL) ; fonds/texte 3D seulement |
| ffmpeg (zoompan, xfade, drawtext, overlay) + sharp/ImageMagick/resvg | quasi temps réel à quelques × | motion simple, pas de ressorts fins |
| Manim / ModernGL / Natron / VapourSynth | preuves §8 | niches (maths, shaders, compositing, filtres) |

Chaîne pub type : rembg (produit) → Remotion/HyperFrames (titres ressort,
glassmorphism blanc, prix, CTA WhatsApp) → voix Bella synchronisée →
ffmpeg loudnorm → 720×1280 H.264 CRF 20. Fluidifier un clip IA 24 fps
reçu : RIFE ncnn CPU x2 ci-dessus.
