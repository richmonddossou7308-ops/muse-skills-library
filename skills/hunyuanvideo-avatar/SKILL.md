# HunyuanVideo-Avatar — émotion et multi-personnages

Source officielle lue : https://cloudgpu.app/guides/how-to-run-hunyuanvideo-avatar-on-a-cloud-gpu

## Ce que le modèle fait vraiment
Animation depuis image d'avatar + audio, multi-personnages avec injection audio par visage et contrôle d'émotion. Pas du doublage vidéo existante.

## Use when
- plusieurs personnages qui parlent indépendamment, émotion transférée depuis image de référence, styles photo/cartoon/3D, buste à corps entier.

## Not for
- usage UE/Royaume-Uni/Corée du Sud (licence exclut ces territoires), petit GPU officiel, entraînement d'un autre modèle sur les sorties.

## Licence vérifiée
Tencent Hunyuan Community License (pas OSI) : exclut UE, UK, Corée du Sud ; accord séparé au-delà de 100M utilisateurs mensuels ; interdiction d'améliorer un autre modèle IA avec les sorties.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU NVIDIA CUDA ; minimum officiel 24 Go pour 704x768, 129 frames, très lent ; 96 Go recommandé ; testé 8 GPU ; voie Wan2GP+TeaCache 10 Go annoncée communautaire ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image avatar + audio par personnage ; image d'émotion de référence optionnelle ; poids HunyuanVideo-Avatar.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Lire la licence Tencent en entier et vérifier le territoire d'usage avant tout téléchargement.
2. Cloner Tencent-Hunyuan/HunyuanVideo-Avatar après accord ; CUDA 12.4, Python 3.10, PyTorch 2.4, flash-attention 2.6.3 selon README, ou image Docker CUDA 12.
3. Télécharger les poids dans weights/.
4. Mono-GPU : hymm_sp/sample_gpu_poor.py avec checkpoint fp8, --infer-steps 50, --use-deepcache 1 ; multi-GPU : torchrun hymm_sp/sample_batch.py ; Gradio documenté.
5. OOM même à 80 Go : réduire la résolution d'image selon README ; exporter 720p sans filigrane.

## Paramètres réels documentés
- --infer-steps 50 dans l'exemple mono-GPU
- --use-deepcache 1
- DISABLE_SP=1 et CUDA_VISIBLE_DEVICES=0 pour mono-GPU
- Checkpoint fp8 mp_rank_00_model_states_fp8.pt pour GPU pauvre
- TeaCache via Wan2GP : voie 10 Go non officielle
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Licence territoriale : Bénin non exclu nommément, mais relecture obligatoire avant commercial.
- 24 Go officiel = très lent, pas confortable.
- ComfyUI annoncé non livré dans le plan open source du README.
- Émotion transférée peut caricaturer l'expression.

## Critères qualité avant livraison
Personnages indépendants, émotion lisible sans grimace, identité stable, 720p sans filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Licence restrictive et gros GPU. Consentement de chaque visage et voix obligatoire.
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
