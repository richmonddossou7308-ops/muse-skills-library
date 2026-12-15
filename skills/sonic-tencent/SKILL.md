# Sonic (Tencent) — perception audio globale, non commercial

Source officielle lue : https://github.com/jixiaozhong/Sonic

## Ce que le modèle fait vraiment
Animation portrait depuis image + audio, perception audio globale (cou, clignements, hochements). Pas du doublage vidéo. Licence non commerciale : recherche seulement avec les poids ouverts.

## Use when
- test qualité biologique du mouvement, comparaison recherche, démo non commerciale.

## Not for
- pub payée, vente client, doublage, production rapide.

## Licence vérifiée
NON COMMERCIAL : README dit licence non-commerciale, commercial via Tencent Cloud Video Creation Large Model (API payante) ; CC BY-NC-SA 4.0 rapporté pour le dépôt.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU NVIDIA CUDA ; testé sur un GPU 32 Go, Linux ; base Stable Video Diffusion img2vid-xt + whisper-tiny + RIFE ; lent (retours ~16 min pour 13 s sur RTX 4090) ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image d'entrée + audio d'entrée ; checkpoints Sonic (audio2bucket, audio2token, unet), SVD-XT, whisper-tiny, RIFE, yoloface.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Lire l'avertissement commercial du README et décider : recherche ou API Tencent Cloud payante.
2. Cloner jixiaozhong/Sonic après accord ; pip install -r requirements.txt dans environnement isolé.
3. Télécharger LeonJoe13/Sonic dans checkpoints, stabilityai/stable-video-diffusion-img2vid-xt, openai/whisper-tiny.
4. Lancer python3 demo.py image audio sortie.mp4.
5. Régler config/inference/sonic.yaml seulement avec les clés documentées ; exporter sans filigrane pour test interne.

## Paramètres réels documentés
- num_inference_steps 25 par défaut rapporté
- n_sample_frames 25, fps 12.5
- motion_bucket_scale 1.0 : intensité mouvement
- image_size 512 par défaut rapporté
- audio_guidance_scale 7.5 rapporté : force audio/lèvres
- min/max_appearance_guidance_scale 2.0 rapporté : fidélité image
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Commercial interdit avec poids ouverts : piège principal.
- Très lent pour de la production pub.
- fps natif bas : interpolation RIFE à contrôler.
- Wrapper ComfyUI MIT ne change pas la licence des poids Sonic.

## Critères qualité avant livraison
Mouvement cou/clignements naturel, bouche synchronisée, pas d'artefacts RIFE, aucun filigrane en test.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Recherche non commerciale seulement ; lent. Consentement personne réelle obligatoire.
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
