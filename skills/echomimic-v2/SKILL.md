# EchoMimicV2 — semi-corps et mains

Source officielle lue : https://cloudgpu.app/guides/how-to-run-echomimic-v2-on-a-cloud-gpu

## Ce que le modèle fait vraiment
Animation semi-corps depuis image + audio + séquence de pose des mains. Ce n'est ni audio-seul automatique, ni doublage d'une vidéo existante.

## Use when
- présentatrice buste visible, gestes de mains contrôlés par pose, cadrage semi-corps.

## Not for
- photo tête seule sans pose, gestes inventés automatiquement, corps entier marchant, doublage.

## Licence vérifiée
Apache-2.0 (LICENSE du dépôt antgroup/echomimic_v2) ; carte poids BadToBest/EchoMimicV2 sans champ licence relevé et disclaimer académique : clarifier avant commercial.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU CUDA >= 11.7 ; testé A100 80G / RTX 4090D 24G / V100 16G ; Python 3.8/3.10/3.11 (auto-install Python 3.10) ; accéléré ~50 s/120 frames sur A100 selon README ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image de référence semi-corps alignée, audio, dossier de pose (fichiers .npy par frame) ; alignement RefImg-Pose prévu.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner antgroup/echomimic_v2 après accord, environnement du README.
2. Télécharger BadToBest/EchoMimicV2 dans pretrained_weights/ (denoising_unet, reference_unet, motion_module, pose_encoder, sd-vae-ft-mse).
3. Aligner l'image de référence avec la démo RefImg-Pose Alignment si cadrage différent.
4. Lancer python infer.py --config=./configs/prompts/infer.yaml ou infer_acc.py --config=./configs/prompts/infer_acc.yaml ; Gradio app.py possible.
5. Inspecter mains/doigts frame par frame sur les gestes, exporter 720p sans filigrane.

## Paramètres réels documentés
- configs/prompts/infer.yaml : image, audio, pose_path
- infer_acc.py : version accélérée 9x annoncée
- app.py : Gradio
- Pose = suite .npy, pas une simple vidéo brute sans extraction
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Sans pose des mains de qualité, les gestes sont faux ou figés.
- Mains = point faible diffusion : doigts fusionnés possibles.
- Image portrait serrée donne un résultat portrait, pas semi-corps.
- Licence poids à clarifier malgré Apache-2.0 du code.

## Critères qualité avant livraison
Mains crédibles, buste cohérent, bouche synchronisée, pas de doigts surnuméraires, 720p sans filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Dépendance forte à la pose fournie ; pas corps entier. Consentement photo, voix et poseur obligatoire.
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
