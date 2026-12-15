# SVD sans GPU : faisabilité CPU et variantes quantifiées
## Quand l'utiliser
- Une vidéo ou un article présente SVD local gratuit illimité sans parler du GPU.
- Décider s'il faut télécharger plusieurs Go de poids sur une machine sans GPU.
- Chercher une variante quantifiée GGUF, ONNX ou CPU avant de conclure.
## Verdict pour la machine Muse
- Machine réelle : 4 coeurs partagés, 7,8 Go RAM totale, ~0,8-2 Go disponibles, aucun GPU, Python 3.12.
- Poids fp16 diffusers ~4,5 Go : supérieurs à la RAM disponible, avant activations et runtime.
- Poids fp32 racine XT : 9,56 Go, supérieurs à la RAM totale de la machine.
- Doc diffusers : le plancher documenté est moins de 8 Go de VRAM avec offload, donc un GPU reste requis.
- Code officiel : testé python3.10, installation torch cu118, aucun mode CPU officiel documenté.
- Conclusion : ne pas télécharger les poids, ne pas installer torch ici pour SVD, inférence impossible en pratique.
## Variantes cherchées au 12 déc. 2026
- GGUF SVD officiel : aucun trouvé dans les sources officielles Stability AI ou diffusers.
- ONNX optimum : les pipelines ORT supportés listés ne comprennent pas StableVideoDiffusionPipeline.
- TensorRT SVD-XT 1.1 : export ONNX pour GPU NVIDIA, benchmarks A100 80 Go et H100 80 Go, pas CPU.
- bitsandbytes 4/8-bit via diffusers : quantization CUDA, réduit la VRAM, ne crée pas de mode CPU.
- CPU offload diffusers : déplace les composants entre GPU et RAM, suppose toujours un GPU pour calculer.
- stable-diffusion.cpp : supporte Wan et d'autres modèles vidéo, pas SVD dans les listes consultées.
## Temps CPU : honnêteté
- Aucun temps CPU officiel publié par Stability AI ou diffusers pour SVD.
- Les estimations tierces trouvées se contredisent fortement et ne sont pas retenues comme preuve.
- Même un temps théorique de plusieurs heures ne réglerait pas le manque de RAM libre ici.
- Ne jamais promettre un clip SVD CPU sur cette machine à l'utilisateur.
## PC requis pour tourner vraiment
- Minimum pratique : GPU NVIDIA 8 Go VRAM avec offload et chunking, RAM 16 Go, disque 15 Go libres.
- Confortable : GPU 12-16 Go VRAM, par exemple classe RTX 3060 12 Go, RAM 16-32 Go.
- Sans offload agressif : viser 16-24 Go VRAM.
- Python 3.10 pour le code officiel, ou environnement diffusers récent sur machine GPU.
- Compte Hugging Face et licence acceptée pour les repos gated.
## Alternatives honnêtes sans GPU local
- Outils hébergés gratuits sans filigrane déjà validés par l'utilisateur, dans leurs quotas.
- Motion design local ffmpeg et images réelles, entièrement faisable sur la machine Muse.
- Location GPU ponctuelle seulement avec accord explicite de dépense, jamais par défaut.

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
