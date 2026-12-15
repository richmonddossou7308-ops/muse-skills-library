# SVD-XT 1.1 dans ComfyUI
## Quand l'utiliser
- L'utilisateur a déjà ComfyUI sur un PC GPU et veut SVD-XT 1.1 en noeuds.
- Itérer visuellement sur motion_bucket_id, fps et seed sans réécrire de script.
- Chaîner SVD avec upscale, interpolation ou montage dans le même graphe.
## Prérequis chiffrés
- GPU NVIDIA 8 Go VRAM minimum pratique avec réglages basse VRAM, 12 Go et plus confortable.
- Checkpoint fp16 XT 1.1 ~4,78 Go, gated : compte Hugging Face + licence Community acceptée.
- Encodeur CLIP Vision séparé requis par ComfyUI, depuis le dossier image_encoder du repo officiel.
- RAM 16 Go recommandés ; disque libre au moins 10 Go avec cache et sorties.
- ComfyUI à jour : les noeuds SVD_img2vid_Conditioning sont dans le coeur de ComfyUI.
## Placement des fichiers
```bash
# apres acceptation licence et login Hugging Face
huggingface-cli download stabilityai/stable-video-diffusion-img2vid-xt-1-1 svd_xt_1_1.safetensors --local-dir ComfyUI/models/checkpoints
huggingface-cli download stabilityai/stable-video-diffusion-img2vid-xt-1-1 image_encoder/model.fp16.safetensors --local-dir /tmp/svd-clip
```
- Placer le checkpoint dans ComfyUI/models/checkpoints/.
- Placer l'encodeur renommé dans ComfyUI/models/clip_vision/ selon la doc ComfyUI installée.
- Vérifier les noms exacts de fichiers dans l'onglet Files du repo officiel avant de télécharger.
- Ne jamais prendre un checkpoint SVD re-uploadé par un tiers sans vérifier licence et hash.
## Graphe de base
- LoadImage : image d'entrée recadrée 1024x576 pour XT 1.1.
- CheckpointLoaderSimple : checkpoint SVD-XT 1.1 fp16.
- CLIPVisionLoader puis CLIPVisionEncode : conditionnement image, pas un encodeur texte.
- SVD_img2vid_Conditioning : width 1024, height 576, video_frames 25, motion_bucket_id 127, fps 6, augmentation_level faible.
- KSampler : euler, scheduler karras ou équivalent documenté, steps autour de 25, cfg bas selon workflow officiel.
- VAEDecode puis SaveAnimatedWEBP ou noeud vidéo MP4 selon installation.
- Erreur classique : brancher le CLIP texte du checkpoint au lieu du CLIP Vision.
## Réglages
- XT 1.1 a été finetuné à 6 FPS et motion_bucket_id 127 : partir de là.
- S'écarter de ces valeurs reste possible mais la model card prévient que le rendu peut varier.
- Basse VRAM : options lowvram de ComfyUI, decode par tuiles si disponible, frames réduites.
- Exporter en MP4 720p maximum pour l'utilisateur, sans filigrane ajouté.
## Limites
- ComfyUI ne rend pas SVD compatible CPU de façon pratique : le GPU reste requis.
- Pas de prompt texte, pas de texte lisible, clips <= 4 s.
- Licence Community : voir la skill licence avant usage commercial.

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
