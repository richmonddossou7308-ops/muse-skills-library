# Licence SVD : Community License et usage commercial
## Quand l'utiliser
- Avant de vendre une publicité, un clip client ou un service utilisant SVD.
- Avant de redistribuer les poids, un fine-tune ou un produit intégrant SVD.
- Quand un tutoriel affirme gratuit illimité sans mentionner la licence.
## Licence exacte des poids
- Stability AI Community License Agreement, dernière mise à jour 5 juillet 2024, affichée sur la page gated XT 1.1.
- Recherche et non-commercial : licence gratuite, non exclusive, révocable, non transférable.
- Commercial : autorisé gratuitement sous le seuil, avec enregistrement obligatoire auprès de Stability AI.
- Seuil : moins de 1 000 000 USD de revenus annuels, affiliés inclus en agrégé, quelle que soit la source des revenus.
- Au-delà du seuil : les licences prennent fin à cette date, licence Enterprise à demander, accord discrétionnaire.
- Page officielle stability.ai/license : Community pour moins de 1M USD, Enterprise au-delà.
## Obligations pratiques
- S'enregistrer sur stability.ai/community-license pour tout usage commercial.
- Respecter la politique d'usage acceptable de Stability AI et les lois applicables.
- Ne pas utiliser SVD ni ses sorties pour créer ou améliorer un modèle génératif fondationnel concurrent.
- Redistribution : fournir la licence, notice d'attribution Stability AI et mention Powered by Stability AI.
- Sorties : l'utilisateur en est propriétaire dans la limite du droit applicable, selon la licence.
- Aucune licence de marque : ne pas présenter le produit comme un produit Stability AI.
## Accès gated Hugging Face
- XT 1.1 affiche : accord à partager ses informations Hugging Face pour accéder au modèle.
- Il faut un compte Hugging Face, accepter la licence sur la page, puis un token pour télécharger.
- Ne jamais créer de compte au nom de l'utilisateur ni contourner le gate par un miroir tiers.
- Un miroir non officiel ne supprime ni la licence ni le risque de poids altérés.
## Correction gratuit illimité
- Gratuit sous conditions de licence et de revenus, pas libre de droits type MIT ou Apache.
- Le code generative-models et les poids n'ont pas nécessairement la même licence : vérifier séparément.
- Le matériel GPU, l'électricité et le temps de calcul restent à la charge de l'utilisateur.
- Pour les revenus de l'utilisateur au Bénin, très inférieurs au seuil, l'usage commercial local est en principe couvert après enregistrement.
- Ceci n'est pas un avis juridique : relire le texte officiel avant un contrat client important.
## À documenter dans chaque projet
- Variante et repo exacts, date d'acceptation de la licence, enregistrement commercial fait ou non.
- Revenus annuels estimés par rapport au seuil de 1M USD.
- Attribution prévue si redistribution du modèle ou d'un produit l'intégrant.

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
