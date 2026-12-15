# MultiTalk (MeiGen) — conversation multi-personnes

Source officielle lue : https://github.com/MeiGen-AI/MultiTalk

## Ce que le modèle fait vraiment
Génération depuis image de référence + prompt + audio multi-flux : plusieurs personnages parlent chacun avec sa voix. Pas du doublage d'une vidéo existante.

## Use when
- dialogue deux personnages, chant, interaction contrôlée par prompt, cartoon.

## Not for
- doublage longue durée mono-locuteur (InfiniteTalk), petit GPU en 720p, bouche seule.

## Licence vérifiée
Apache-2.0 code et modèles ; base Wan2.1-I2V-14B-480P Apache-2.0 ; TTS Kokoro optionnel sous sa licence.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU NVIDIA ; low-VRAM 480p sur une RTX 4090 (24 Go) selon README ; Wan2GP communautaire 8 Go annoncé ; TeaCache 2-3x ; INT8, SageAttention2.2, LoRA FusioniX/lightx2v 4-8 étapes ; 720p plus exigeant/multi-GPU ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image de référence, prompt, JSON d'entrée (examples/single_example_1.json, multitalk_example), un flux audio par locuteur ou TTS.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner MeiGen-AI/MultiTalk après accord ; poids Wan2.1-I2V-14B-480P, chinese-wav2vec2-base, MeiGen-MultiTalk dans weights/.
2. Préparer le JSON d'exemple adapté : image, prompt, audios par personnage.
3. Lancer generate_multitalk.py --ckpt_dir weights/Wan2.1-I2V-14B-480P --wav2vec_dir weights/chinese-wav2vec2-base --input_json exemple --sample_steps 40 --mode streaming --save_file sortie.
4. Basse VRAM : --num_persistent_param_in_dit 0 --use_teacache ; quantification --quant int8 avec --quant_dir.
5. Vérifier que chaque bouche suit SON flux audio, exporter 720p si possible sans filigrane.

## Paramètres réels documentés
- --sample_steps 40 (référence README)
- --mode streaming : longue vidéo
- --use_teacache, --num_persistent_param_in_dit 0 : vitesse/VRAM
- --quant int8 : quantification mono-GPU
- Exemples TTS : single_example_tts_1.json, multitalk_example_tts_1.json
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Attribution des voix aux visages à contrôler plan par plan.
- Dérive couleur en long streaming : APG aide, ne supprime pas.
- 480p mono-GPU réaliste ; 720p à budgéter en GPU.
- Prompt d'interaction vague = gestes incohérents.

## Critères qualité avant livraison
Chaque bouche sur sa voix, interactions lisibles, identité des deux personnages stable, aucun filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Plus instable mains/corps qu'InfiniteTalk selon MeiGen. Consentement de chaque personne/voix obligatoire.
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
