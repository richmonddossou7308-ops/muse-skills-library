---
name: video-retalking-lipsync
description: >-
  Use when re-dubbing an existing talking-head video with VideoReTalking (expression neutralization, lip-sync, face enhancement) and optional expression control. Not for commercial use, not for extreme head poses, not on a CPU-only VM without accepting very slow runs.
---

# VideoReTalking Lip-Sync

VideoReTalking (SIGGRAPH Asia 2022) édite une vidéo de tête parlante en trois étapes : neutraliser l'expression, synchroniser les lèvres au nouvel audio, rehausser le visage. Plus propre que Wav2Lip sur certains plans, bien plus lourd.

## Quand l'utiliser

- re-dubbing an existing talking-head video with VideoReTalking (expression neutralization, lip-sync, face enhancement) and optional expression control.
- Ne pas l'utiliser : commercial use, not for extreme head poses, not on a CPU-only VM without accepting very slow runs.

## Licence — non commerciale malgré les badges

- README officiel : « This repository can only be used for personal/research/non-commercial purposes » ; « not an official product of Tencent ».

- Des miroirs affichent MIT ou Apache-2.0 selon le fork : ne pas s'y fier, le disclaimer des auteurs prime pour l'usage des poids.

- Usage : tests personnels/recherche. Pub client = interdit sans accord.

## Prérequis réels

- Environnement documenté : conda Python 3.8, ffmpeg, `torch==1.9.0+cu111 torchvision==0.10.0+cu111` (CUDA 11.1 uniquement pour cette commande), requirements du dépôt.

- Poids pré-entraînés à télécharger et placer dans `./checkpoints` (lien du README, hors GitHub, sans checksum publié : vérifier la source).

- GPU NVIDIA en pratique : trois réseaux en cascade ; CPU = démonstration très lente, à mesurer sur 5 s avant tout engagement de délai.

- Stack ancien (2021-2023) : conflits probables avec Python/PyTorch récents ; isoler dans un environnement dédié.

## Paramètres réels

- Commande README : `python3 inference.py --face examples/face/1.mp4 --audio examples/audio/1.wav --outfile results/1_1.mp4`.

- `--exp_img` : gabarit d'expression, défaut « neutral », choix « smile » ou chemin d'image.

- `--up_face` : « surprise » ou « angry » pour modifier le haut du visage via GANimation.

- Prétraitement inclus : « test any talking face videos without manual alignment », mais DNet ne gère pas les poses extrêmes (README).

## Étapes

1. Choisir un plan tête quasi frontale, bouche visible, 720p, audio propre voix entière.

2. Test 5 s en expression neutre ; vérifier que la neutralisation n'efface pas l'identité ni les clignements utiles.

3. Comparer neutre vs smile seulement si le propos l'exige ; ne pas ajouter d'émotion non demandée.

4. Lancer la durée complète, puis évaluer synchro + identité + flicker avant livraison.

## Limites honnêtes et pièges

- Poses extrêmes, profil, occlusions : échecs documentés de DNet.

- L'étape d'enhancement peut lisser la peau et modifier les dents comme tout restaurateur GAN.

- Expression neutralisée puis regénérée : risque de visage « plat » si l'original était expressif.

- Dépendances anciennes épinglées : ne pas installer dans l'environnement principal de la VM.

## Critères qualité mesurables

- Bilabiales fermées à ±1 image ; pas de bouche ouverte pendant les silences francs.

- Identité préservée sur captures avant/après ; expression conforme à la demande (neutre par défaut).

- LSE-C/LSE-D meilleurs que la source non synchronisée, même protocole.

- Aucun filigrane, 720p, durée = audio.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **NON FAISABLE production CPU**.
- Trois réseaux en cascade, stack CUDA 11.1/Python 3.8/torch 1.9 : incompatible Python 3.12 sans environnement ancien isolé, et RAM/temps CPU non documentés par les auteurs. Aucun mode CPU officiel revendiqué. Installation exacte README : conda Python 3.8, torch==1.9.0+cu111. Verdict machine réelle : écarter, GPU requis en pratique.
- Supérieur à Wav2Lip et faisable ici : DH_live_mini (skill déjà présente, 128 visage, 39 Mflops/frame, MIT, sans entraînement) est le candidat CPU n°1 à tester ; limite Linux : synthèse hors ligne non supportée selon README, démo web oui, logo/autorisation commerciale web à vérifier.
- Ultralight Digital Human (déjà présent) : visage 160 et inférence mobile légère, mais entraînement individuel GPU et licence sans fichier LICENSE.
- MuseTalk 1.5 : supérieur en qualité et MIT commercial, mais GPU 4 Go VRAM documenté et checkpoint ~3,4 Go, donc hors production sur cette VM.
- Wav2Lip reste la baseline doublage vidéo existante faisable CPU, non commerciale, patch 96×96 flou.
- Installer des skills seulement ici : aucun modèle, poids, compte, clé ou paiement sans accord explicite de l'utilisateur.
- Avant toute installation réelle : vérifier espace disque, créer un environnement isolé compatible, tester 5 s français avec bilabiales, mesurer temps et RAM pic.
- Annoncer le délai extrapolé mesuré avant de lancer une durée complète ; ne jamais promettre du temps réel CPU sans mesure.
- Fermer les traitements concurrents pendant un run CPU pour protéger les ~2,1 Go disponibles.
- Si la RAM sature ou le swap démarre : arrêter proprement, réduire batch/résolution, ou changer de candidat.
- Rapport final : candidat retenu, licence, temps mesuré, RAM pic, qualité comparée à Wav2Lip sur mêmes frames.

## Checklist finale avant livraison
- Fichier relu en entier à vitesse normale sur téléphone ou équivalent 720p.
- Début, milieu et fin vérifiés : synchro, identité, artefacts, silences.
- Durée, résolution, fps, taille et absence de filigrane mesurés et rapportés.
- Licence du modèle et usage permis écrits noir sur blanc pour l'utilisateur.
- Réserves restantes nommées précisément, sans minimiser les défauts visibles.
