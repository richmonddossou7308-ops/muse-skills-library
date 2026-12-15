# FantasyTalking — portrait Wan2.1-720P

Source officielle lue : https://plainly.guide/tools/fantasytalking/

## Ce que le modèle fait vraiment
Animation depuis portrait + audio (+ prompt de comportement), base Wan2.1-I2V-14B-720P. Génère expressions et mouvement ; ne retouche pas une vidéo existante.

## Use when
- portrait réaliste ou cartoon, contrôle du comportement par prompt, base 720P.

## Not for
- doublage, très longue durée sans raccords, petit GPU en pleine précision.

## Licence vérifiée
Apache-2.0 code et poids d'après dépôt/carte ; base Wan2.1 Apache-2.0 ; aucune clause sortie séparée relevée.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU NVIDIA ; testé A100 en 512x512, 81 frames : 40 Go sans limite, 20 Go avec num_persistent_param_in_dit 7B, 5 Go avec 0 (beaucoup plus lent) ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image portrait, audio WAV, prompt optionnel ; poids Wan2.1-I2V-14B-720P + fantasytalking_model.ckpt.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner Fantasy-AMAP/fantasy-talking après accord ; environnement README.
2. Télécharger Wan-AI/Wan2.1-I2V-14B-720P dans models/ et acvlab/FantasyTalking fantasytalking_model.ckpt.
3. Lancer python infer.py --image_path portrait --audio_path voix.wav ; ajouter --prompt pour le comportement.
4. Régler CFG prompt et audio dans la plage recommandée [3-7] du README.
5. Choisir num_persistent_param_in_dit selon VRAM, valider, exporter 720p sans filigrane.

## Paramètres réels documentés
- --image_path / --audio_path / --prompt
- CFG prompt et audio recommandés entre 3 et 7
- num_persistent_param_in_dit : None=40G, 7B=20G, 0=5G en 512x512/81 frames testés A100
- torch_dtype bfloat16 dans le tableau README
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- 5 Go = offload extrême, très lent, pas un mode production.
- Benchmark 512x512 : 720p vertical à valider.
- Sync-C rapporté faible dans comparatifs : tester bouche avant promesse.
- Prompt comportement trop fort dégrade les lèvres.

## Critères qualité avant livraison
Expressions cohérentes, bouche lisible, identité stable, 720p sans filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Durée et synchro à prouver sur échantillon français. Consentement obligatoire.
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
