---
name: outils-locaux-installes
description: >
  Registre vivant des outils locaux réellement installés et testés sur la machine
  Muse (~/workspace/tools/) pour exécuter les skills sans compte ni paiement :
  yt-dlp, faster-whisper small int8 hors-ligne, moviepy, pydub, librosa, sox,
  mediainfo, opencv-headless, onnxruntime, rembg u2netp, Real-ESRGAN ONNX CPU,
  pandoc, tesseract OCR fra/eng, exiftool, qpdf, ghostscript, duckdb, plus le
  système (ffmpeg 8.1.2, LibreOffice, Node 24, Python 3.12, sqlite3). Use when
  une tâche exige un outil local (transcription, OCR, détourage, upscale,
  conversion document/PDF, analyse audio/image/données) et qu'il faut savoir
  quoi utiliser, avec quel venv et quelle commande exacte. Not for les services
  hébergés à compte/crédits (Veo, Kling, Suno, HeyGen…) ni les modèles GPU
  (LatentSync, MuseTalk, diffusion) : voir les limites dans le registre.
argument-hint: "[outil ou tâche]"
---

# Outils locaux installés (machine Muse)

**Source de vérité complète : `~/workspace/tools/REGISTRE-OUTILS.md`** — le lire
avant d'affirmer qu'un outil est disponible ou non. Machine : 4 cœurs partagés,
7,8 Gio RAM, aucun GPU, Ubuntu 24.04, Python 3.12, Node 24.

## Réflexe avant toute tâche

1. Chercher l'outil dans le registre (§1 système, §2 média, §3 image, §4 docs).
2. Utiliser le python du bon venv, jamais le python système pour pip :
   - média : `~/workspace/tools/venv-media/bin/python`
   - image : `~/workspace/tools/venv-image/bin/python`
   - docs : `~/workspace/tools/venv-docs/bin/python`
   - binaires : `export PATH="$HOME/workspace/tools/bin:$PATH"`
3. Si l'outil n'y est pas : vérifier §6 (différé/impossible prouvé) avant de
   proposer une installation ; nouvel outil = source officielle + test réel +
   entrée au registre.

## Commandes les plus utiles

```bash
# Transcription FR hors-ligne (faster-whisper small int8, modèle déjà local)
~/workspace/tools/bin/transcribe-media <audio> fr small

# Téléchargement vidéo (⚠️ --no-check-certificate requis sur cette VM : proxy)
~/workspace/tools/bin/yt-dlp --no-check-certificate --js-runtimes node "<URL>"

# Détourage fond (rembg u2netp, hors-ligne)
U2NET_HOME=~/workspace/tools ~/workspace/tools/venv-image/bin/python -c \
  "from rembg import new_session, remove; ..."

# Upscale x4 CPU (tuiler les grandes images, ~2 min par tuile 256×256)
~/workspace/tools/bin/upscale-realesrgan-onnx.py entree.png sortie-x4.png

# OCR français
~/workspace/tools/bin/tesseract image.png stdout -l fra

# Documents
~/workspace/tools/bin/pandoc doc.md -o doc.docx
PATH="$HOME/workspace/tools/venv-docs/bin:$PATH" \
  ~/workspace/tools/bin/pandoc doc.md --pdf-engine=weasyprint -o doc.pdf
~/workspace/tools/bin/qpdf --check doc.pdf
~/workspace/tools/bin/exiftool -Artist -ImageDescription photo.jpg

# Données
~/workspace/tools/bin/duckdb -c "SELECT * FROM 'ventes.csv';"
sqlite3 base.db "SELECT ..."
```

## Pièges vérifiés (ne pas redécouvrir)

- `av==18.1.1` figé dans venv-media : PyAV 19 casse faster-whisper 1.2.1.
- yt-dlp échoue en HTTPS sans `--no-check-certificate` (proxy de la VM) ;
  l'ajouter explicitement, jamais dans un wrapper silencieux.
- sox portable : pas de plugins flac/mp3/ogg → ffmpeg pour ces formats.
- OpenCV 5 : Haar `CascadeClassifier` retiré → `FaceDetectorYN`.
- Real-ESRGAN ncnn-vulkan impossible (aucun GPU/Vulkan) → version ONNX CPU.
- Torch existe seulement dans `~/workspace/blomido-video-v3/.venv-lipsync`
  (chantier Wav2Lip autre chat) : ne pas le modifier, ne pas le dupliquer
  sans nécessité prouvée.
- Blender différé : téléchargement officiel en 403 Cloudflare le 12 déc. 2026.
- Ollama différé : archive 1,57 Gio + modèle ≥ 986 Mo, RAM insuffisante.

## Limites honnêtes

Aucune catégorie de skills n'est 100 % locale. Génération vidéo/musique/voix
hébergée, avatars GPU, données SEO/ads réelles, publication réseaux sociaux et
logiciels propriétaires (Premiere, After Effects, Ableton…) exigent compte,
crédits, GPU ou licence : une skill enseigne la méthode, elle ne remplace pas
le service. Jamais de paiement sans accord explicite de l'utilisateur.
Règles vidéo : 720p, aucun filigrane, consentement pour voix et visage.
