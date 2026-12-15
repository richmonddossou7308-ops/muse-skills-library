# bin/ — wrappers locaux (texte uniquement)

Wrappers shell/Python écrits pour cette machine, copiés tels quels (chemins
`~/workspace/tools/...` à adapter). Ils appellent des binaires **non inclus**
dans ce dépôt (voir `../REGISTRE-OUTILS.md` §2-4 et `../opt/README.md`) :

| Wrapper | Appelle | Version |
|---|---|---|
| `exiftool` | `opt/Image-ExifTool-13.68/exiftool` (perl) | 13.68 |
| `gs` | `opt/apt-root-docs/usr/bin/gs` | Ghostscript 10.02.1 |
| `mediainfo` | `opt/deb-extract/usr/bin/mediainfo` | 24.01 |
| `qpdf` | `opt/qpdf-12.4.3/bin/qpdf` | 12.4.3 |
| `sox` | `opt/deb-extract/usr/bin/sox` | 14.4.2 |
| `tesseract` | `opt/apt-root-docs/usr/bin/tesseract` | 5.3.4 (fra+eng+osd) |
| `transcribe-media` | `venv-media/bin/python tests-media/transcribe.py` | faster-whisper 1.2.1 |
| `upscale-realesrgan-onnx.py` | modèle `models/realesrgan-x4plus.onnx` via venv-image | Real-ESRGAN x4plus ONNX |

Liens symboliques locaux **non copiés** (cibles = binaires/venv exclus) :
`duckdb -> ../opt/duckdb-2.0.1/duckdb` (v2.0.1),
`pandoc -> ../opt/pandoc-3.14/bin/pandoc` (3.14),
`python-media -> ../venv-media/bin/python`,
`weasyprint -> ../venv-docs/bin/weasyprint` (70.0),
`yt-dlp -> ../venv-media/bin/yt-dlp` (2026.12.06).
Recréer après installation : `ln -s <cible> bin/<nom>`.
