# Wan2.2-S2V-14B — speech-to-video 720p gros GPU

Source officielle lue : https://cloudgpu.app/guides/how-to-run-wan-2-2-s2v-speech-to-video-on-a-cloud-gpu

## Ce que le modèle fait vraiment
Animation depuis image de référence + audio (+ prompt, + vidéo de pose optionnelle), 480p/720p. Pas du doublage d'une vidéo existante.

## Use when
- performance chant/parole cinématique 720p, contrôle pose corporelle, qualité Wan 2025.

## Not for
- GPU < 80 Go en commande officielle mono-GPU, retouche bouche seule, production économe.

## Licence vérifiée
Apache-2.0 code et modèle Wan-AI/Wan2.2-S2V-14B selon README/carte ; auteurs ne revendiquent pas de droits sur sorties.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU au moins 80 Go VRAM pour la commande mono-GPU officielle, avec --offload_model True --convert_model_dtype ; multi-GPU FSDP/Ulysses documenté ; PyTorch >= 2.4.0 ; quantifications communautaires = autre compromis à tester ; CPU exclu.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
image, audio, prompt optionnel, pose video optionnelle ; poids Wan2.2-S2V-14B ; CosyVoice TTS optionnel séparé.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner Wan-Video/Wan2.2 après accord ; requirements_s2v.txt selon README.
2. Télécharger Wan-AI/Wan2.2-S2V-14B dans ./Wan2.2-S2V-14B/.
3. Lancer python generate.py --task s2v-14B --size 1024*704 --ckpt_dir ./Wan2.2-S2V-14B/ --offload_model True --convert_model_dtype --prompt description --image portrait --audio voix.
4. Adapter --size au 720p vertical visé seulement après test du format accepté ; pose video si gestuelle imposée.
5. Valider bouche, mains, identité ; exporter 720p sans filigrane, voix entière.

## Paramètres réels documentés
- --task s2v-14B
- --size 1024*704 dans l'exemple officiel ; 480P et 720P supportés
- --offload_model True --convert_model_dtype : mémoire
- --prompt / --image / --audio
- --infer_frames défaut 80 rapporté, multiple de 4 pour S2V 14B
- Multi-GPU --nproc_per_node=8 dans l'exemple
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- 80 Go officiel : location GPU à budgéter, pas gratuit local.
- Exemple 1024*704 paysage : vertical 9:16 à prouver.
- Pose video ajoute droits et prétraitement.
- TTS CosyVoice séparé, pas intégré magiquement.

## Critères qualité avant livraison
Synchro parole/chant, corps cohérent, 720p net, aucun filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Le plus gourmand du groupe. Consentement image, voix et poseur obligatoire.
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
