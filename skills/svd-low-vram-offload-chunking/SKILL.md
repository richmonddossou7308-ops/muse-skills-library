# SVD basse VRAM : offload et chunking
## Quand l'utiliser
- CUDA out of memory pendant le denoising ou surtout pendant le décodage VAE.
- Carte 8-12 Go VRAM où SVD-XT 25 frames ne tient pas en réglages par défaut.
- Arbitrer vitesse contre mémoire avant de renoncer à la variante XT.
## Faits mémoire
- Poids fp16 diffusers ~4,5 Go, mais les activations de 25 frames dépassent largement les poids.
- Doc diffusers officielle : offload + forward chunking + decode_chunk_size réduit = moins de 8 Go VRAM.
- Le pic mémoire est souvent le VAE qui décode toutes les frames d'un coup.
- L'offload déplace les composants inactifs en RAM système : la RAM devient le goulot.
- Aucun de ces réglages ne supprime le besoin de GPU ; ils réduisent la VRAM, pas le calcul.
## Échelle de réglages, du plus doux au plus agressif
```python
pipe.enable_model_cpu_offload()
pipe.unet.enable_forward_chunking()
frames = pipe(image, decode_chunk_size=2, num_frames=25).frames[0]
```
- Étape 1 : variant fp16 et torch_dtype float16, jamais fp32 sur petite carte.
- Étape 2 : enable_model_cpu_offload, composants transférés au fur et à mesure.
- Étape 3 : enable_forward_chunking sur le UNet, feed-forward en boucle.
- Étape 4 : decode_chunk_size 8 vers 4, 2 puis 1 ; flicker possible à 1.
- Étape 5 : num_frames 25 vers 14, ou repasser sur SVD de base 14 frames.
- Étape 6 : résolution réduite, par exemple 768x432, puis upscale au montage vers 720p.
- Étape 7 : sequential CPU offload si disponible, beaucoup plus lent.
## Mesurer au lieu de deviner
```bash
nvidia-smi --query-gpu=memory.used,memory.total --format=csv -l 2
```
- Noter le pic VRAM, le temps par clip et les réglages exacts.
- Changer un seul réglage à la fois entre deux essais.
- Fermer les autres applications GPU avant de conclure à un manque de VRAM.
- Un OOM au décodage se traite d'abord par decode_chunk_size, pas par les steps.
## Ce qui ne marche pas
- bitsandbytes 4/8-bit : backend CUDA, ne crée pas de mode CPU.
- GGUF ou ONNX SVD officiel : aucune variante officielle CPU trouvée au 12 déc. 2026.
- TensorRT SVD 1.1 : ONNX pour GPU NVIDIA A100/H100, pas pour CPU.
- Réduire les steps baisse le temps, presque pas le pic mémoire.
## Verdict machine Muse
- 0 GPU, 7,8 Go RAM totale, ~0,8-2 Go disponibles : même les poids fp16 (~4,5 Go) ne tiennent pas en RAM libre.
- Ne pas télécharger les poids ici ; orienter vers un PC GPU 8 Go VRAM minimum pratique, 12 Go confortable.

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
