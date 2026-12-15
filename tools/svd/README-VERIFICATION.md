# Stable Video Diffusion (SVD / SVD-XT / XT 1.1) — vérification 12 déc. 2026

## Verdict ici : NON installable / non exécutable sur la machine Muse
- Machine : 4 cœurs partagés, 7,8 Go RAM (~0,8 Go disponible mesuré), aucun GPU, Python 3.12.
- Poids fp16 diffusers ~4,5 Go > RAM disponible ; poids fp32 racine XT 9,56 Go > RAM totale.
- Doc diffusers officielle : plancher < 8 Go **VRAM** avec offload+chunking+decode_chunk_size réduit → GPU requis.
- Aucun mode CPU officiel (code generative-models testé python3.10, torch cu118).
- Aucune variante officielle GGUF/ONNX-CPU/optimum SVD trouvée ; TensorRT = GPU A100/H100 ; bitsandbytes = CUDA.
- **Aucun poids téléchargé, aucun torch installé, aucune inférence lancée.** Code officiel non cloné (optionnel, inutile sans GPU).

## Faits officiels
- SVD : 14 frames, 576x1024. SVD-XT : 25 frames, 576x1024. XT 1.1 : 25 frames, 1024x576, finetuning 6 FPS + motion_bucket_id 127.
- Durée <= 4 s, image-to-video seulement, aucun contrôle texte, texte lisible impossible, visages parfois incorrects.
- ~2,3 Md paramètres rapportés (UNet ~1,5 Md, CLIP image ~632 M, VAE ~98 M) ; HF affiche 2B.
- Repo XT total 32,6 Go ; svd_xt.safetensors 9,56 Go ; svd_xt_image_decoder.safetensors 9,5 Go ; fp16 diffusers ~4,5 Go ; fichier unique XT 1.1 fp16 ~4,78 Go.
- XT 1.1 gated Hugging Face : compte + acceptation licence requis. Aucun compte créé.

## Licence
Stability AI Community License (5 juil. 2024) : recherche/non-commercial gratuit ; commercial gratuit sous 1 000 000 USD de revenus annuels (affiliés agrégés, toutes sources) avec enregistrement stability.ai/community-license ; au-delà, licences terminées, Enterprise à demander. Interdiction d'entraîner un modèle fondationnel concurrent avec SVD/sorties. Attribution + « Powered by Stability AI » si redistribution. Sorties propriété de l'utilisateur dans la limite du droit applicable.

## PC requis
Minimum pratique : GPU NVIDIA 8 Go VRAM (offload+chunking), RAM 16 Go, disque 15 Go libres. Confortable : 12-16 Go VRAM, RAM 16-32 Go. Sans offload agressif : 16-24 Go VRAM.

## Sources
- https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt-1-1
- https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt/tree/main
- https://raw.githubusercontent.com/Stability-AI/generative-models/main/README.md
- https://huggingface.co/docs/diffusers/v0.39.0/api/pipelines/stable_diffusion/svd.md
- http://stability.ai/license

## Skills installées (7, toutes ADMIS via admit-skill.py)
svd-img2vid-diffusers-gpu, svd-xt-1-1-comfyui-workflow, svd-low-vram-offload-chunking, svd-motion-bucket-fps-conditioning, svd-license-community-commercial, svd-cpu-feasibility-no-gpu, svd-vertical-720p-short-clips — catégorie Vidéo et cinéma.
REGISTRE-OUTILS.md non modifié (coordinateur).
