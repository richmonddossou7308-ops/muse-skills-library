# ComfyUI local CPU sur la machine Muse

## Quand utiliser
- Lancer, tester ou dépanner le ComfyUI installé localement en mode CPU.
- Décider entre ComfyUI CPU et stable-diffusion.cpp pour une image locale.
- Vérifier l'API locale (`/system_stats`, `/queue`, `/object_info`, `/prompt`).

## Quand ne pas utiliser
- Workflows vidéo GPU (Wan, LTX, FramePack) : voir `comfyui-video-pipeline`.
- Construction générale de graphes : voir `comfyui-media-workflows`.
- Évaluation d'achat de GPU ou comparaison d'UI : voir
  `prerequis-comfyui-fooocus-invokeai-a1111`.

## Installation vérifiée (2026-12-13)
- Source officielle uniquement : `github.com/comfyanonymous/ComfyUI`,
  clone `--depth 1`, commit `6e6edc6` (2026-12-12), version 0.48.0,
  licence GPL-3.0. Aucun script d'installation tiers, aucun compte, aucune clé.
- Emplacement : `~/workspace/tools/comfyui/ComfyUI`, venv dédié
  `~/workspace/tools/comfyui/venv` (Python 3.12.3).
- torch CPU seul depuis l'index officiel PyTorch CPU :
  `pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu`
  (torch 2.15.0+cpu, torchvision 0.29.2+cpu), puis `pip install -r requirements.txt`.
- Taille totale sans modèle : 2,8 Go (venv 2,7 Go, sources 65 Mo) ;
  le frontend et les templates de workflows pèsent l'essentiel du venv.
- Piège machine : `/tmp` est un tmpfs de 512 Mo, pip y échoue avec
  « No space left on device » ; exporter `TMPDIR` vers le workspace
  avant tout `pip install`, et utiliser `--no-cache-dir`.
- Aucun custom node ajouté : les 715 nœuds natifs suffisent pour SD1.5 ;
  n'ajouter un custom node que s'il est officiel ou audité, jamais en aveugle.

## Lancement et test réel mesuré
- Commande : `cd ~/workspace/tools/comfyui/ComfyUI && ../venv/bin/python main.py --cpu --offline --listen 127.0.0.1 --port 8188`
- `--cpu` est le mode officiel tout-CPU (« slow » selon l'aide) ;
  `--offline` coupe les nœuds API payants et toute communication externe.
- Mesuré le 2026-12-13 sur machine chargée : serveur prêt en ~45 s,
  RSS au repos ~562 Mo, `/system_stats` rapporte le device `cpu` et
  torch 2.15.0+cpu, `/queue` vide, `/object_info` = 715 nœuds.
- Toujours arrêter le serveur après usage : il immobilise ~0,6 Go de RAM
  sur une machine qui en a 7,8 au total, partagée entre plusieurs chats.

## Génération CPU : limites honnêtes
- Aucune génération n'a été validée dans ComfyUI sur cette machine :
  au moment du test, RAM disponible ~1,9 Go seulement.
- Le checkpoint local `DreamShaper8_LCM.safetensors` fait 2,13 Go ;
  en CPU torch, une partie des poids passe en fp32, le besoin réel
  dépasse largement la RAM libre typique : risque OOM réel, qui peut
  tuer les autres processus. Ne générer que si la RAM disponible
  dépasse ~4 Go, en 512×512 maximum, modèle SD1.5/LCM, peu de steps.
- Le GGUF Q4 utilisé par sd.cpp n'est pas lu nativement par ComfyUI
  (custom node requis) : ne pas le copier dans `models/checkpoints/`.
- SDXL, FLUX, Wan, LTX en CPU ici : non, RAM et temps prohibitifs.
  Les chiffres publiés « 4 Go VRAM + 8 Go RAM » supposent un GPU.

## ComfyUI CPU vs stable-diffusion.cpp (déjà installé)
- sd.cpp + DreamShaper 8 LCM Q4 est la voie génération CPU prouvée :
  512×512 en 8 min 15 s, RSS 1,64 Go, quantification GGUF réelle.
- ComfyUI apporte le graphe de nœuds, l'API, les LoRA/ControlNet et la
  reproductibilité des workflows JSON, mais en torch CPU sans
  quantification GGUF native : plus de RAM, pas plus rapide.
- Règle pratique : image locale simple → sd.cpp ; workflow complexe
  à préparer/valider pour une future machine GPU, ou API locale →
  ComfyUI en mode test, génération seulement si RAM libre suffisante.

## Règles maison
- Sortie vidéo plafonnée à 720p, aucun filigrane accepté : vérifier
  l'export réel, coins compris, avant de livrer.
- Aucun paiement, compte ou clé sans accord explicite de l'utilisateur ;
  les nœuds « partner/API » de ComfyUI sont payants : rester en `--offline`.
- Licence du code (GPL-3.0) ≠ licence des poids du modèle : vérifier
  celle du checkpoint avant tout usage client ou commercial.
- Consigner modèle, seed, steps, taille, temps mesuré et RAM dans le
  rapport ; ne jamais présenter une estimation comme une mesure.
- Consentement des personnes représentées avant toute génération
  à partir d'une photo réelle.

## Procédure de test sans génération
1. Vérifier la RAM disponible (`free -m`) ; si < 1,5 Go, ne pas lancer.
2. Lancer le serveur `--cpu --offline` sur 127.0.0.1, port libre.
3. Attendre `/system_stats`, noter version, device et RAM libre.
4. Contrôler `/queue` (vide) et le nombre de nœuds `/object_info`.
5. Mesurer le RSS du processus, puis arrêter proprement le serveur.
6. Rapporter temps de démarrage et RSS mesurés, pas estimés.

## Erreurs fréquentes
- Installer le torch CUDA par défaut : plusieurs Go inutiles sans GPU.
- Oublier `TMPDIR` : échec pip trompeur « No space left » malgré 115 Go libres.
- Laisser le serveur tourner en permanence et affamer les autres tâches.
- Copier un GGUF dans les checkpoints en espérant qu'il soit lu.
- Promettre une vidéo locale : aucun modèle vidéo ne tournera ici en CPU.
