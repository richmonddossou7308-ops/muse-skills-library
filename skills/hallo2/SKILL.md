# Hallo2 — longue durée et haute résolution

Source officielle lue : https://huggingface.co/fudan-generative-ai/hallo2/raw/main/README.md

## Ce que le modèle fait vraiment
Animation depuis photo + audio, pensée longue durée : découpage en segments puis fusion (merge_video.mp4). Ce n'est pas un remplacement de bouche sur vidéo existante.

## Use when
- présentation longue depuis une photo, besoin de cohérence temporelle au-delà de quelques secondes.

## Not for
- doublage vidéo, gestuelle corporelle large, multi-personnes, petite VRAM sans test.

## Licence vérifiée
MIT (dépôt et carte modèle) MAIS réserves tierces : modèles InsightFace annoncés non-commerciaux recherche, fonction haute résolution dérivée de CodeFormer sous S-Lab License 1.0 — usage commercial à clarifier avant vente.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU testé A100 selon README (Ubuntu 20.04/22.04, CUDA 11.8, Python 3.10, torch 2.2.2 cu118) ; aucun Go VRAM officiel publié ; diffusion fp16 ; CPU impraticable.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image carrée de face, visage 50-70 % du cadre, rotation < 30° ; WAV anglais clair (entraînement anglais), fond musical toléré.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner fudan-generative-vision/hallo2 et suivre l'environnement du README, après accord utilisateur.
2. Télécharger fudan-generative-ai/hallo2 dans pretrained_models/ (checkpoints, audio_separator Kim_Vocal_2, wav2vec2-base-960h).
3. Éditer configs/inference/long.yaml : source_image, driving_audio, save_path.
4. Lancer scripts/inference_long.py --config ./configs/inference/long.yaml ; récupérer merge_video.mp4.
5. Pour la haute résolution, scripts/video_sr.py selon README, en vérifiant la licence CodeFormer/S-Lab ; exporter 720p sans filigrane.

## Paramètres réels documentés
- --pose_weight / --face_weight / --lip_weight : équilibres tête, expression, lèvres
- --face_expand_ratio : zone visage
- weight_dtype fp16 dans long.yaml : mémoire contre précision
- Segmentation longue durée intégrée : surveiller les raccords entre segments
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Raccords de segments visibles sur fond/éclairage.
- Licence MIT trompeuse si on oublie InsightFace et CodeFormer.
- Français non garanti : tester une phrase avec bilabiales et voyelles ouvertes.
- A100 testé ne veut pas dire 8 Go suffisants.

## Critères qualité avant livraison
Cohérence d'identité sur toute la durée, raccords invisibles, bouche synchronisée, 720p propre sans filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Plus lent et plus lourd que SadTalker ; moins dynamique que Hallo3 ; réserves licences tierces. Consentement photo+voix obligatoire.
Personne réelle : consentement explicite pour photo/vidéo, voix et usage prévu ; refuser usurpation, propos trompeurs et contenu diffamatoire. Mentionner le caractère généré quand le contexte peut tromper le public.

## Choix rapide dans la famille
- Doublage longue durée ou photo longue : InfiniteTalk d'abord.
- Dialogue multi-personnes : MultiTalk ou HunyuanVideo-Avatar selon licence/GPU.
- Petit GPU 12 Go : EchoMimicV3 Flash à tester.
- Expression copiée d'un acteur : LivePortrait, puis lip-sync audio séparé si besoin.
- Baseline légère : SadTalker. Qualité 720p gros GPU : Wan2.2-S2V ou InfiniteTalk 720.

## Machine réelle de l'utilisateur (précision Dec 12, 2026)
- Machine : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, AUCUN GPU.
- Conclusion honnête : ce modèle ne tournera pas localement sur cette machine en production ; GPU NVIDIA obligatoire avec la VRAM documentée ci-dessus, donc location GPU ou service hébergé à valider, ou modèle léger CPU (DH_live_mini, LiteAvatar, Ultralight après entraînement GPU).
- Installer la skill ne télécharge aucun poids et ne lance aucune inférence.
