# SVD image-to-video avec diffusers sur GPU
## Quand l'utiliser
- Animer une image fixe en clip court sur un PC avec GPU NVIDIA.
- Choisir entre SVD 14 frames (plus léger) et SVD-XT 25 frames (plus long).
- Produire un plan de 2 à 4 s à chaîner dans un montage plus long.
## Prérequis chiffrés
- GPU NVIDIA : moins de 8 Go VRAM seulement avec offload + chunking + petit decode_chunk_size (doc diffusers).
- Confort réel : 12 Go VRAM et plus ; 16-24 Go sans offload agressif.
- RAM système : 16 Go recommandés, car l'offload stocke les composants en RAM.
- Disque : ~4,5 Go de poids fp16 diffusers, plus cache Hugging Face et exports.
- Python 3.10 pour le code officiel generative-models ; diffusers récent accepte des Python plus récents.
- Compte Hugging Face et acceptation de la licence pour les repos gated, notamment XT 1.1.
## Installation sur machine GPU
```bash
python3.10 -m venv .venv-svd
source .venv-svd/bin/activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
pip install -U diffusers transformers accelerate safetensors pillow
huggingface-cli login
```
- Adapter l'index CUDA à la version du pilote installé, vérifier avec nvidia-smi.
- Ne jamais installer torch CUDA sur la machine Muse sans GPU pour SVD.
## Génération type
```python
import torch
from diffusers import StableVideoDiffusionPipeline
from diffusers.utils import load_image, export_to_video
pipe = StableVideoDiffusionPipeline.from_pretrained(
    "stabilityai/stable-video-diffusion-img2vid-xt",
    torch_dtype=torch.float16, variant="fp16")
pipe.enable_model_cpu_offload()
image = load_image("entree.png").resize((1024, 576))
generator = torch.manual_seed(42)
frames = pipe(image, decode_chunk_size=8, generator=generator,
              num_frames=25, fps=7, motion_bucket_id=127,
              noise_aug_strength=0.02).frames[0]
export_to_video(frames, "svd-xt.mp4", fps=7)
```
- SVD de base : repo sans -xt, num_frames=14, image 576x1024 ou 1024x576 selon orientation visée.
- XT 1.1 : repo -xt-1-1, réglages de référence 6 FPS et motion_bucket_id 127.
- Aucun argument prompt n'existe : ne pas inventer de contrôle texte.
## Réglages et qualité
- motion_bucket_id bas : mouvement faible, fidélité à l'image ; haut : plus de mouvement, plus d'artefacts.
- noise_aug_strength bas (0,02) : reste proche de l'image ; plus haut : s'en éloigne.
- decode_chunk_size=8 par défaut doc ; 2 ou 1 si VRAM faible, flicker possible.
- Toujours tester une seed, puis varier motion avant de changer d'image.
- Le modèle peut produire presque aucun mouvement ou un lent panoramique : c'est documenté.
## Limites honnêtes
- <= 4 s par génération, pas de texte lisible, visages parfois incorrects.
- Gratuit seulement au sens licence + matériel personnel ; pas gratuit illimité sur machine sans GPU.
- Sortie native 1024x576 ou 576x1024 : recadrer ou upscaler vers 720p au montage si besoin.

## Faits officiels vérifiés (12 déc. 2026)
- SVD (stabilityai/stable-video-diffusion-img2vid) : 14 frames, entraîné 576x1024, image de contexte même taille.
- SVD-XT (stabilityai/stable-video-diffusion-img2vid-xt) : 25 frames, 576x1024, finetuné depuis SVD 14 frames.
- SVD-XT 1.1 (stabilityai/stable-video-diffusion-img2vid-xt-1-1) : 25 frames, 1024x576, finetuning à 6 FPS et motion_bucket_id 127 fixes.
- Durée : vidéos courtes, <= 4 s selon la model card 1.1 ; pas de contrôle par texte, texte lisible impossible.
- Conditionnement : une image fixe (frame de contexte) + micro-conditionnement fps / motion_bucket_id / noise_aug_strength ; aucun prompt texte.
- Architecture rapportée : UNet ~1,5 Md paramètres, encodeur image CLIP ~632 M, VAE ~98 M, total ~2,3 Md (HF affiche 2B).
- Poids officiels XT : svd_xt.safetensors 9,56 Go et svd_xt_image_decoder.safetensors 9,5 Go à la racine ; repo total 32,6 Go.
- Layout diffusers fp16 : environ 4,5 Go au total (UNet ~3,05 Go, image_encoder ~1,26 Go, VAE ~0,20 Go) ; fichier unique XT 1.1 fp16 ~4,78 Go.
- VRAM : doc diffusers officielle, offload + forward chunking + decode_chunk_size réduit = moins de 8 Go VRAM ; sans ces réglages, prévoir nettement plus.
- Code officiel Stability-AI/generative-models : testé sous python3.10, torch cu118 dans le README ; aucun mode CPU officiel documenté.
- Licence poids : Stability AI Community License (5 juil. 2024), gated sur Hugging Face pour XT 1.1 (compte + acceptation requis).
- Machine Muse réelle : 4 coeurs partagés, 7,8 Go RAM (~0,8-2 Go disponibles), AUCUN GPU, Python 3.12 : SVD n'y tourne pas.
- Règles utilisateur : sortie 720p maximum, aucun filigrane, clips courts chaînés, jamais payer sans accord explicite.

## Checklist avant de conclure
- GPU et VRAM de la machine cible nommés et mesurés, pas supposés.
- Variante exacte choisie : SVD 14 frames, SVD-XT 25 frames ou XT 1.1.
- Licence Community acceptée sur Hugging Face avant tout téléchargement gated.
- Taille de téléchargement annoncée : ~4,5 Go fp16 diffusers ou 9,56 Go fp32 racine.
- Aucun poids téléchargé sur la machine Muse sans GPU.
- Image d'entrée préparée à la résolution d'entraînement de la variante.
- fps, motion_bucket_id, noise_aug_strength et seed notés pour reproduire.
- Premier clip de test court chronométré avant toute série.
- Sortie inspectée : frames, durée, résolution, absence de filigrane visible.
- Recadrage ou upscale vers 720p maximum annoncé honnêtement, jamais natif inventé.
- Visages et mains vérifiés : la model card avertit qu'ils peuvent être mal générés.
- Texte à l'écran ajouté au montage, jamais demandé au modèle.
- Usage commercial : seuil 1 M USD de revenus et enregistrement vérifiés.
- Coût écrit : 0 en local sur GPU personnel, électricité et matériel exclus.
- Aucune promesse de gratuit illimité sans le matériel qui va avec.
- Plan B nommé si la VRAM ne suffit pas : offload, chunking, ou autre outil.
- Sources officielles relues si un paramètre diffère de cette skill.
- Conclusion limitée à ce qui a été réellement vérifié ou mesuré.

## Sources officielles
- https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt-1-1
- https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt/tree/main
- https://raw.githubusercontent.com/Stability-AI/generative-models/main/README.md
- https://huggingface.co/docs/diffusers/v0.39.0/api/pipelines/stable_diffusion/svd.md
- http://stability.ai/license
