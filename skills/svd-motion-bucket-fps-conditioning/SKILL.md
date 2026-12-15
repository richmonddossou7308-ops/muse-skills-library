# SVD : motion bucket, fps et conditionnement image
## Quand l'utiliser
- Le clip SVD bouge trop, pas assez, ou déforme le sujet.
- Préparer l'image d'entrée pour maximiser la fidélité du premier plan.
- Balayer les réglages de façon reproductible avant une série de clips.
## Conditionnement réel du modèle
- Entrée unique : image fixe encodée par CLIP Vision et VAE, frame de contexte.
- Aucun prompt texte : impossible de demander un zoom, un geste ou une parole précise.
- Micro-conditionnement : fps, motion_bucket_id, noise_aug_strength.
- XT 1.1 finetuné à 6 FPS et motion_bucket_id 127 pour la consistance.
- La model card avertit : parfois aucun mouvement, ou lent panoramique caméra.
## Préparer l'image
- Recadrer à 1024x576 pour XT 1.1 paysage, 576x1024 pour SVD/XT portrait d'origine.
- Sujet net, bien éclairé, pas collé aux bords, fond simple si possible.
- Éviter texte, logos fins et visages de profil : le modèle ne rend pas le texte lisible.
- Pour un produit, image entière visible avec marge, conformément aux règles utilisateur.
- Garder l'image source intacte et travailler sur une copie recadrée.
## Balayage de réglages reproductible
- Fixer seed et image, varier motion_bucket_id : 60, 127, 180, 220.
- Puis fixer le meilleur motion, varier noise_aug_strength : 0,0 ; 0,02 ; 0,05 ; 0,1.
- Puis varier fps de conditionnement autour de 6 pour XT 1.1, sans confondre avec le fps d'export.
- Noter chaque essai : variante, seed, motion, noise, fps, frames, temps, verdict visuel.
- Choisir sur le mouvement du sujet, pas seulement sur la netteté d'une frame.
## Interprétation
- motion bas : produit ou portrait stable, risque de clip quasi fixe.
- motion haut : eau, foule, tissu plus vivants, risque de morphing et de membres faux.
- noise_aug_strength haut : plus de liberté, moins de ressemblance à l'image source.
- fps de conditionnement haut : mouvement perçu plus rapide à durée égale.
- Exporter ensuite au fps du montage et vérifier la fluidité réelle, pas seulement les frames.
## Contrôle qualité
- Regarder le clip en boucle à vitesse réelle, puis frame par frame sur les mains et visages.
- Rejeter tout clip où le produit change de forme ou où un texte se déforme.
- Chaîner des clips courts validés plutôt qu'allonger une génération instable.
- Sortie finale 720p maximum, sans filigrane, audio ajouté au montage.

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
