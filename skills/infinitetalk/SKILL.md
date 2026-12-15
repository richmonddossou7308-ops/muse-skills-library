# InfiniteTalk — doublage longue durée image ou vidéo

Source officielle lue : https://github.com/MeiGen-AI/InfiniteTalk

## Ce que le modèle fait vraiment
LES DEUX : image + audio vers vidéo parlante longue, ET vidéo + audio en doublage sparse-frame (régénère tête/corps/expressions, pas seulement la bouche). C'est le plus proche d'un remplaçant Sync.so en open source, mais il régénère la performance.

## Use when
- doubler une vidéo longue avec nouvelle voix, ou animer une photo longtemps, 480p/720p, multi-personnes.

## Not for
- petit GPU sans mode low-VRAM/quantification, retouche bouche seule pixel-parfaite, temps réel.

## Licence vérifiée
Apache-2.0 code et modèles selon README ; base Wan2.1-I2V-14B-480P Apache-2.0 ; auteurs ne revendiquent pas de droits sur les sorties, utilisateur responsable.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU NVIDIA indispensable (base Wan 14B) ; aucun Go officiel publié ; modes very low VRAM (--num_persistent_param_in_dit 0), quantification fp8/int8, multi-GPU, TeaCache, LoRA 4-8 étapes FusioniX/Lightx2v ; prévoir 24 Go confortable ou location ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image ou vidéo source + audio ; poids Wan2.1-I2V-14B-480P, chinese-wav2vec2-base, MeiGen-InfiniteTalk ; modes streaming (long) ou clip (court).
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner MeiGen-AI/InfiniteTalk après accord ; conda multitalk Python 3.10, PyTorch + xformers selon README.
2. Télécharger Wan-AI/Wan2.1-I2V-14B-480P, chinese-wav2vec2-base et MeiGen-AI/InfiniteTalk dans weights/.
3. Lancer generate_infinitetalk.py avec --ckpt_dir, --wav2vec_dir, --infinitetalk_dir weights/InfiniteTalk/single/infinitetalk.safetensors, --motion_frame 9, --save_file.
4. Choisir --size infinitetalk-720 pour 720p (règle utilisateur) ou 480 pour brouillon ; --mode streaming pour long, clip pour court.
5. OOM : --num_persistent_param_in_dit 0 ou modèle quantifié --quant fp8 ; valider raccords et exporter sans filigrane.

## Paramètres réels documentés
- --size infinitetalk-480 / infinitetalk-720
- --mode streaming / clip
- --use_teacache : accélération
- --num_persistent_param_in_dit 0 : très basse VRAM, plus lent
- --quant fp8 (int8 supporté par l'aide) : quantification mono-GPU
- Multi-personnes et multi-GPU documentés dans README
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Régénération complète : fond, mains et vêtements peuvent dériver en doublage.
- Longue durée image : dérive couleur possible après ~1 min selon retours README/communauté.
- 14B : téléchargements lourds, génération lente sans accélération.
- Audio français à tester : encodeur wav2vec chinois de la recette officielle.

## Critères qualité avant livraison
Bouche très synchronisée, stabilité mains/corps supérieure à MultiTalk annoncée, identité et fond stables, 720p sans filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Lourd et lent ; pas une retouche bouche seule. Consentement personne filmée + voix obligatoire, surtout en doublage.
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
