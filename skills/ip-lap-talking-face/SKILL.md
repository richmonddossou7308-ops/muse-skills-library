---
name: ip-lap-talking-face
description: >-
  Use when identity preservation is the priority and IP-LAP landmark plus appearance priors are evaluated on a talking-face video. Not for CPU-only production, not for commercial use without rights check, not when a simple Wav2Lip draft suffices.
---

# IP-LAP Talking Face

IP-LAP (CVPR 2023) génère le visage parlant en séparant repères (landmarks) de mouvement et priors d'apparence, pour préserver l'identité mieux que les approches génériques.

## Quand l'utiliser

- identity preservation is the priority and IP-LAP landmark plus appearance priors are evaluated on a talking-face video.
- Ne pas l'utiliser : CPU-only production, not for commercial use without rights check, not when a simple Wav2Lip draft suffices.

## Licence — prudence

- Dépôt Weizhi-Zhong/IP_LAP : entraîné sur LRS2, construit sur DFRF, pix2pixHD, vico_challenge et Wav2Lip (remerciements du README) ; hérite donc de contraintes amont, dont Wav2Lip non commercial.

- Aucune autorisation commerciale claire vérifiée : traiter comme recherche/personnel tant qu'un texte de licence explicite n'est pas lu dans le dépôt installé.

- Citer le papier si utilisé en recherche (demande des auteurs).

## Prérequis réels

- README : Python 3.7.13, torch 1.10.0, torchvision 0.11.0, ffmpeg ; expériences menées avec 4× RTX 3090 24 Go CUDA 11.1 (entraînement).

- Inférence : GPU NVIDIA fortement recommandé ; CPU = test de faisabilité seulement, délai à mesurer.

- Modèles pré-entraînés à télécharger (OneDrive/jianguoyun selon README) dans `test/checkpoints`.

- Stack ancien : environnement isolé obligatoire.

## Paramètres réels

- Test documenté : `CUDA_VISIBLE_DEVICES=0 python inference_single.py` après placement des checkpoints.

- Autres vidéos : options `--input` et `--audio` (README renvoie au code pour le détail ; lire `--help` de la version installée, ne pas inventer les autres drapeaux).

- Prétraitement audio/vidéo du dépôt pour l'entraînement : extraction mel, sketches, visages, landmarks (scripts nommés dans le README).

## Étapes

1. Vérifier licence et checkpoints avant installation ; décider si l'usage visé est permis.

2. Test 5 s visage frontal 720p, voix entière ; comparer identité vs Wav2Lip sur mêmes frames.

3. Si l'identité gagne mais la synchro perd, le dire chiffré (LSE) plutôt que trancher au goût.

4. Ne passer en production que si le gain d'identité justifie le coût GPU et la fragilité du stack.

## Limites honnêtes et pièges

- Scores LSE publiés parfois inférieurs à Wav2Lip/TalkLip selon le protocole : identité ≠ synchro.

- Dépendance à des hébergeurs de poids externes ; vérifier intégrité et source.

- Entraînement complet hors de portée VM (jours GPU) : inférence seulement.

- Poses extrêmes et occlusions restent des cas d'échec classiques.

## Critères qualité mesurables

- Identité : captures avant/après indiscernables hors bouche par un tiers.

- Synchro : bilabiales ±1 image, LSE-C/LSE-D rapportés avec protocole.

- Pas de dérive d'apparence au fil des secondes (comparer début/milieu/fin).

- Livraison 720p sans filigrane, durée = audio.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **NON FAISABLE production CPU**.
- Expériences auteurs sur 4× RTX 3090 24 Go ; aucun mode CPU officiel. Python 3.7.13/torch 1.10 incompatibles avec Python 3.12 sans environnement ancien. Écarter sur cette VM.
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
