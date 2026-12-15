# MEMO — diffusion expressive guidée par mémoire (preview)

Source officielle lue : https://onnx.bimant.com/models/memoavatar/memo

## Ce que le modèle fait vraiment
Animation depuis image + audio, mémoire temporelle et émotion détectée dans la voix. Modèle preview recherche. Pas du doublage vidéo.

## Use when
- expressivité émotionnelle, identité longue, évaluation recherche comparée à Hallo2.

## Not for
- livraison commerciale sans clarification licence, production rapide, doublage.

## Licence vérifiée
Licence du dépôt memoavatar/memo non spécifiée clairement dans les sources lues ; carte modèle apache-2.0 rapportée mais README dit preview pour recherche : traiter comme NON clarifié commercialement.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU CUDA 12 ; testé H100 et RTX 4090 ; défaut fps=30, inference_steps=20 ; ~1 s/frame H100, ~2 s/frame RTX 4090 selon README, donc très lent ; aucun Go officiel ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image + audio ; checkpoint téléchargé automatiquement depuis HuggingFace ; modèles face analysis et vocal separation dans misc_model_dir.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Lire l'Ethics Statement du README : preview recherche, interdictions deepfake/impersonation.
2. Cloner memoavatar/memo après accord ; conda memo Python 3.10, ffmpeg conda-forge, pip install -e . dans environnement isolé.
3. Vérifier configs/inference.yaml : model_name_or_path, misc_model_dir.
4. Lancer python inference.py --config configs/inference.yaml --input_image portrait --input_audio voix --output_dir outputs.
5. Tester très court vu le coût par frame ; exporter 720p sans filigrane pour évaluation seulement.

## Paramètres réels documentés
- configs/inference.yaml : modèle et misc_model_dir
- fps=30 et inference_steps=20 par défaut rapportés
- --input_image / --input_audio / --output_dir
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Licence floue : ne pas vendre avec.
- Lenteur extrême par frame.
- Preview : pas le modèle complet des démos.
- Émotion détectée peut ne pas correspondre au ton français.

## Critères qualité avant livraison
Émotion cohérente avec voix, identité stable, bouche synchronisée, aucun filigrane en test.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Recherche/preview, lent, licence à clarifier. Consentement obligatoire.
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
