# SVD en clips courts verticaux 720p sans filigrane
## Quand l'utiliser
- Produire des plans verticaux courts pour TikTok, Reels ou publicité à partir d'images.
- SVD génère au mieux 25 frames et <= 4 s : il faut chaîner, pas allonger.
- Respecter les règles utilisateur : 720p maximum, aucun filigrane, clips courts.
## Formats natifs à connaître
- SVD et SVD-XT d'origine : entraînés 576x1024, portrait adapté au vertical.
- SVD-XT 1.1 : entraîné 1024x576, paysage ; le vertical exige recadrage ou rotation de l'image source.
- Pour du vertical natif, préférer SVD-XT 25 frames 576x1024 plutôt que forcer XT 1.1.
- Sortie 576x1024 : upscale propre vers 720x1280 au montage, annoncé comme upscale.
- Ne jamais présenter un upscale comme une génération native 720p.
## Préparation des images sources
- Une image par plan, sujet entier visible, marge autour du produit ou du personnage.
- Recadrer en 576x1024 avant génération, pas après, pour garder le conditionnement cohérent.
- Éviter texte et prix dans l'image générée : les ajouter en motion design au montage.
- Préparer autant d'images sources que de plans, avec un ordre narratif clair.
## Génération en série sur GPU
- Même variante, même résolution, seeds et motion_bucket_id notés plan par plan.
- Tester un plan pilote, valider mouvement et fidélité, puis générer la série.
- Rejeter les plans avec morphing, mains fausses ou produit déformé, régénérer avec autre seed.
- Garder les clips bruts sans filigrane et sans texte incrusté par le modèle.
## Finition ffmpeg vers 720x1280
```bash
ffmpeg -i clip-svd.mp4 -vf "scale=720:1280:flags=lanczos,fps=30" -c:v libx264 -crf 18 -pix_fmt yuv420p clip-720p.mp4
ffmpeg -f concat -safe 0 -i liste.txt -c copy montage.mp4
```
- Vérifier durée, résolution et fps de chaque clip avec ffprobe avant concaténation.
- Ajouter voix, musique et sous-titres au montage, synchronisés sur les plans validés.
- Normaliser le volume final et contrôler le poids du fichier selon la limite demandée.
- Aucun filigrane ajouté, aucun logo d'outil incrusté.
## Limites à dire à l'utilisateur
- Chaque plan reste court et le mouvement n'est pas dirigé par texte.
- La cohérence d'un personnage entre plans n'est pas garantie par SVD.
- Sans GPU, cette chaîne se prépare ici mais la génération se fait sur PC GPU ou outil hébergé validé.
- Licence Community à respecter pour les publicités commerciales, enregistrement inclus.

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
