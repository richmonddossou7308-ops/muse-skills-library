# SadTalker — référence légère photo + audio

Source officielle lue : https://cloudgpu.app/guides/how-to-run-sadtalker-on-a-cloud-gpu

## Ce que le modèle fait vraiment
Animation depuis photo + audio via coefficients 3DMM (lèvres, expression, pose tête). Pas du doublage, pas de corps gestuel. Référence légère et rapide à tester.

## Use when
- prototype rapide, GPU modeste ou Mac M1 testé, présentatrice tête-épaules simple, baseline avant gros modèle.

## Not for
- réalisme diffusion 2025, mains/buste, doublage, longue pub premium sans test.

## Licence vérifiée
Apache-2.0 sauf composants tiers selon LICENSE OpenTalker/SadTalker ; restriction non commerciale retirée selon README ; vérifier GFPGAN/RestoreFormer/Real-ESRGAN si utilisés.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU modeste ; aucun Go officiel README ; webui AMD mentionne au moins 4 Go VRAM et 10 Go RAM ou mode CPU ; testé M1 Mac (CPU lent) ; modèles 256 et 512 ; Python 3.8 ancien stack.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
photo source + audio conduit ; options preprocess crop/resize/full/extcrop/extfull ; checkpoints via scripts/download_models.sh.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner OpenTalker/SadTalker après accord ; environnement Python 3.8 isolé vu l'ancienneté.
2. Lancer bash scripts/download_models.sh selon README.
3. Générer : python inference.py --source_image portrait --driven_audio voix --result_dir ./results --preprocess crop --still --size 512 --enhancer gfpgan.
4. Comparer size 256 rapide contre 512+GFPGAN qualité ; full+still pour buste ancré.
5. Exporter/composer 720p sans filigrane, voix entière.

## Paramètres réels documentés
- --size 256 ou 512
- --preprocess crop/resize/full/extcrop/extfull
- --still : réduit mouvement de tête, à combiner full pour buste
- --enhancer gfpgan ou RestoreFormer ; --background_enhancer realesrgan
- --pose_style 0-45 ; --expression_scale défaut 1.0 ; --batch_size défaut 2 ; --ref_pose / --ref_eyeblink vidéos de référence
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Dépôt figé depuis 2024 : dépendances anciennes.
- GFPGAN par frame = lent et peut changer l'identité.
- Tête parfois robotique face aux modèles diffusion.
- 512 reste sous 720p natif.

## Critères qualité avant livraison
Bouche synchronisée, tête naturelle, identité préservée après enhancer, 720p composé sans filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Baseline, pas le niveau InfiniteTalk/Hallo3. Consentement obligatoire.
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
