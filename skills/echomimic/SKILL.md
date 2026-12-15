# EchoMimic V1 — landmarks éditables

Source officielle lue : https://github.com/antgroup/echomimic

## Ce que le modèle fait vraiment
Animation depuis photo + audio, avec conditionnement par landmarks éditables : on peut guider bouche/yeux/pose. Pas du lip-sync sur vidéo existante.

## Use when
- corriger une expression précise, combiner audio + landmarks sélectionnés, portrait tête-épaules.

## Not for
- mains et buste (EchoMimicV2), doublage vidéo, temps réel, débutant sans GPU.

## Licence vérifiée
Apache-2.0 (code) ; README cadre académique/recherche et responsabilité utilisateur ; vérifier la licence des poids BadToBest/EchoMimic avant commercial.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU CUDA >= 11.7 ; testé A100 80G / RTX 4090D 24G / V100 16G ; Python 3.8/3.10/3.11 ; version accélérée ~50 s/240 frames sur V100 selon README (contre ~7 min) ; CPU impraticable.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
portrait de référence + audio ; ou vidéo de pose/landmarks pour les modes pose ; configs YAML dans configs/prompts/.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner antgroup/echomimic après accord et installer l'environnement README.
2. Télécharger les poids BadToBest/EchoMimic dans pretrained_weights/.
3. Choisir le script : infer_audio2vid.py (audio), infer_audio2vid_acc.py (accéléré), infer_audio2vid_pose.py (audio+pose), infer_audio2vid_pose_acc.py.
4. Éditer configs/prompts/animation.yaml (ou animation_pose.yaml) avec ses propres cas.
5. Contrôler landmarks bouche/yeux, puis exporter 720p sans filigrane, voix entière.

## Paramètres réels documentés
- animation.yaml : cas image/audio
- animation_pose.yaml : cas audio+pose
- demo_motion_sync.py : alignement mouvement entre image de référence et vidéo conductrice (checkpoints _pose.pth)
- draw_mouse dans infer_audio2vid_pose.py pour le mode pose seul selon README
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Landmarks mal alignés = bouche décalée malgré bon audio.
- Quatre scripts proches : ne pas lancer le non-accéléré par défaut.
- Cadre académique du README malgré Apache-2.0 du code.
- Portrait seulement, pas de gestuelle buste.

## Critères qualité avant livraison
Bouche fidèle, yeux vivants, identité stable, aucun glissement de landmarks, 720p propre.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
2024, dépassé en corps par V2 et en efficacité par V3 ; contrôle landmarks = travail manuel. Consentement obligatoire.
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
