# ComfyUI local CPU — installé 2026-12-13
- Source officielle : github.com/comfyanonymous/ComfyUI, clone --depth 1, commit 6e6edc6617abd25c22ee730eee65404aa7dd7236 (2026-12-12), version 0.48.0, licence GPL-3.0.
- Emplacement : ~/workspace/tools/comfyui/ComfyUI + venv dédié ~/workspace/tools/comfyui/venv (Python 3.12.3, torch 2.15.0+cpu, torchvision 0.29.2+cpu, frontend 1.61.17). Aucun custom node ajouté, aucun compte/clé, aucun modèle téléchargé.
- Taille totale sans modèle : 2,8 Go (venv 2,7 Go + sources 65 Mo). Piège /tmp tmpfs 512 Mo : exporter TMPDIR vers le workspace avant pip install.
- Lancement : cd ~/workspace/tools/comfyui/ComfyUI && ../venv/bin/python main.py --cpu --offline --listen 127.0.0.1 --port 8188
- Test réel 2026-12-13 : serveur prêt en ~45 s (machine chargée), RSS repos ~562 Mo, /system_stats OK (device cpu, torch 2.15.0+cpu), /queue vide, /object_info = 715 nœuds natifs. Aucune génération testée : RAM libre ~1,9 Go au moment du test et checkpoint local DreamShaper8_LCM.safetensors = 2,13 Go (fp32 CPU = risque OOM) ; sd.cpp Q4 reste la voie génération CPU prouvée (512², 8 min 15, RSS 1,64 Go).
- Modèles : déposer un checkpoint SD1.5 safetensors dans ComfyUI/models/checkpoints/ seulement si RAM libre ≥ 4 Go ; ne pas copier le GGUF sd.cpp (format non lu nativement par ComfyUI sans custom node).
