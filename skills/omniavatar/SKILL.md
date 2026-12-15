# OmniAvatar — corps adaptatif Wan2.1 (14B/1.3B)

Source officielle lue : https://huggingface.co/12ahmad/OmniAvatar-14B

## Ce que le modèle fait vraiment
Animation depuis image + audio + prompt, LoRA sur Wan2.1-T2V (14B ou 1.3B), mouvement corporel adaptatif. Pas du doublage ; officiel 480p seulement pour l'instant.

## Use when
- avatar corps visible contrôlé par prompt, choix 14B qualité ou 1.3B léger.

## Not for
- 720p natif officiel, doublage vidéo, GPU faible en pleine précision 14B.

## Licence vérifiée
Apache-2.0 rapporté pour poids/code ; base Wan2.1 Apache-2.0 ; vérifier LICENSE du dépôt Omni-Avatar/OmniAvatar avant commercial.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU NVIDIA ; 14B testé A800 : 36 Go sans limite, 21 Go avec num_persistent_param_in_dit 7B, 8 Go avec 0, 14,3 Go/GPU sur 4 GPU FSDP ; torch 2.4.0 cu124 ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
fichier d'entrée examples/infer_samples.txt (image, audio, prompt) ; poids Wan2.1-T2V-14B + OmniAvatar-14B LoRA/audio ; wav2vec.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner Omni-Avatar/OmniAvatar après accord ; PyTorch 2.4.0 cu124 selon README.
2. Télécharger Wan-AI/Wan2.1-T2V-14B et OmniAvatar/OmniAvatar-14B dans pretrained_models/.
3. Préparer infer_samples.txt avec image consentie et voix entière.
4. Lancer torchrun --standalone --nproc_per_node=1 scripts/inference.py --config configs/inference.yaml --input_file examples/infer_samples.txt.
5. Régler CFG, steps, TeaCache ou FSDP ; composer en 720p vertical sans filigrane en sachant que le natif est 480p.

## Paramètres réels documentés
- CFG prompt/audio recommandé [4-6] ; monter audio CFG pour synchro lèvres
- num_steps recommandé [20-50]
- tea_cache_l1_thresh 0.14, plage [0.05-0.15]
- sp_size = nombre de GPU ; use_fsdp=True ; num_persistent_param_in_dit pour VRAM
- max_tokens 30000 entraîné 480p ; essayer 60000/80000 selon README, overlap_frame 13, guidance_scale 4.5 dans l'exemple
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- 480p officiel : upscale/composition nécessaires pour règle 720p.
- 8 Go = offload lent.
- Audio CFG trop haut = bouche forcée, corps raide.
- 1.3B plus léger mais qualité à comparer, pas équivalent.

## Critères qualité avant livraison
Corps naturel, lèvres synchronisées, prompt respecté sans perte d'identité, sortie composée 720p sans filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Pas de 720p natif officiel. Consentement obligatoire.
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
