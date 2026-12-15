# Hallo3 — portrait dynamique DiT (CVPR 2025)

Source officielle lue : https://github.com/fudan-generative-vision/hallo3

## Ce que le modèle fait vraiment
Animation depuis photo + audio avec Video Diffusion Transformer (base CogVideoX-5B-i2v). Génère performance, expressions et fond ; ne retouche pas une vidéo existante.

## Use when
- portrait expressif et dynamique, mouvements de tête marqués, qualité CVPR 2025.

## Not for
- doublage, corps entier contrôlé, français garanti, GPU modeste, commercial sans lire la licence CogVideoX.

## Licence vérifiée
MIT pour le code Hallo3 ; poids liés à CogVideoX-5B et composants tiers (t5-v1_1-xxl, InsightFace) : vérifier chaque licence avant usage commercial.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU testé H100 (Ubuntu 20.04/22.04, CUDA 12.1) ; aucun Go officiel ; prévoir très grosse VRAM ou location GPU ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image de référence ratio 1:1 ou 3:2 ; WAV anglais obligatoire selon README (entraînement anglais), voix claire, musique de fond acceptable.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner le dépôt officiel après accord, environnement CUDA 12.1 du README.
2. Télécharger fudan-generative-ai/hallo3 dans pretrained_models (checkpoints, CogVideoX-5B-i2v, T5-XXL, audio_separator, wav2vec, InsightFace).
3. Préparer image 1:1 ou 3:2 et WAV entier, jamais découpé mot à mot.
4. Essai Gradio hallo3/app.py ou batch scripts/inference_long_batch.sh ./examples/inference/input.txt ./output.
5. Valider 3 s (identité, bouche, mains hors cadre) puis exporter 720p sans filigrane.

## Paramètres réels documentés
- input.txt batch : paires image/audio du dossier examples/inference
- Gradio app.py pour réglages interactifs avant batch
- Aucun paramètre CFG officiel à inventer : lire la config du dépôt installé
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- H100 testé : ne pas promettre sur 12 Go.
- Anglais seulement annoncé : risque réel en français.
- Fond généré peut bouger plus que souhaité pour une pub produit.
- Licence CogVideoX à vérifier séparément du MIT.

## Critères qualité avant livraison
Dynamique naturelle sans perte d'identité, lèvres lisibles, fond stable, 720p sans filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Très gourmand, anglais d'abord, pas de contrôle corps précis. Consentement personne réelle obligatoire.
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
