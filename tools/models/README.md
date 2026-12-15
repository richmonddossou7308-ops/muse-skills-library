# models/ — poids locaux (562 Mo, NON inclus dans le dépôt)

| Modèle | Taille locale | Source / licence | Usage |
|---|---|---|---|
| faster-whisper small int8 (`faster-whisper/`, cache HF) | 464 Mo | Systran/faster-whisper-small, MIT | transcription FR hors-ligne via `bin/transcribe-media` |
| `realesrgan-x4plus.onnx` | 64 Mo | poids officiels xinntao v0.1.0 convertis ONNX, BSD-3, sha256 vérifié | upscale x4 CPU via `bin/upscale-realesrgan-onnx.py` |
| `u2netp/u2netp.onnx` (+ copie `models/u2netp/`) | 4,4 Mo | rembg u2netp, Apache-2.0 | détourage, `U2NET_HOME=~/workspace/tools` |

Re-télécharger depuis les sources officielles ci-dessus ; ne jamais committer
de poids dans le dépôt public.
