---
name: wav2lip-gfpgan-restoration
description: >-
  Use when Wav2Lip output is too blurry and a GFPGAN face-restoration pass over extracted frames is planned to sharpen the 96x96 mouth patch. Not for commercial use (Wav2Lip blocks it), not when identity fidelity matters more than sharpness, not as a real-time pipeline.
---

# Wav2Lip + GFPGAN Restoration Pipeline

Enchaîner Wav2Lip (synchro) puis GFPGAN image par image (netteté) est le correctif classique du flou 96×96. Gain réel de netteté, risque réel d'identité modifiée et de scintillement temporel.

## Quand l'utiliser

- Wav2Lip output is too blurry and a GFPGAN face-restoration pass over extracted frames is planned to sharpen the 96x96 mouth patch.
- Ne pas l'utiliser : commercial use (Wav2Lip blocks it), not when identity fidelity matters more than sharpness, not as a real-time pipeline.

## Licences — le maillon faible décide

- Wav2Lip : **non commercial** (personnel/recherche, LRS2) — tout le pipeline hérite de cette interdiction, même si GFPGAN seul est plus permissif.

- GFPGAN (TencentARC) : Apache-2.0 pour le code, **excepté composants tiers listés** dans son LICENSE (dont StyleGAN2 NVIDIA à usage non commercial recherche/évaluation, DFDNet CC BY-NC-SA 4.0, facexlib MIT). Lire le fichier avant redistribution.

- Ne jamais vendre ce pipeline comme « commercial-safe » sur la seule foi du badge Apache de GFPGAN.

## Prérequis réels

- Deux environnements ou un environnement compatible : Wav2Lip (PyTorch, ffmpeg, S3FD) et GFPGAN (Python ≥3.7, PyTorch ≥1.7, GPU NVIDIA+CUDA optionnel selon README).

- CPU : faisable mais double peine — Wav2Lip lent + GFPGAN par image (512×512) ; tester 5 s, extrapoler, et annoncer le temps avant de lancer 60 s.

- Espace disque : frames extraites + frames restaurées en PNG/JPG ; prévoir plusieurs centaines de Mo par minute en 720p.

## Paramètres réels

- Wav2Lip : `--checkpoint_path`, `--face`, `--audio`, `--pads 0 20 0 0` si menton coupé, `--nosmooth` si double bouche, `--resize_factor` pour travailler en 720p.

- Extraction frames ffmpeg au fps exact de la vidéo (25 par défaut côté Wav2Lip) ; noter le fps, toute erreur désynchronise la reconstruction.

- GFPGAN : `python inference_gfpgan.py -i <frames> -o <sortie> -v 1.3 -s 2` (README) ; `-v` versions 1 / 1.2 / 1.3 (1.4 existe dans le script), `-s` facteur d'upscale final défaut 2.

- `--only_center_face` si un seul visage central ; `--bg_upsampler realesrgan` par défaut pour le fond, ou aucun pour ne toucher que le visage et garder le fond original net.

- Pour du lip-sync 720p : viser `-s 1` ou recadrer après coup plutôt qu'un upscale 2× qui change la taille de livraison.

## Étapes

1. Wav2Lip sur test 5 s, valider synchro avant toute restauration (restaurer un mauvais sync ne sert à rien).

2. Extraire les frames du résultat, lancer GFPGAN sur 10 frames échantillons, comparer identité (yeux, dents, grain de peau).

3. Si identité dérive : essayer une autre version (-v 1.2 plus net mais « beauty makeup », 1.3 plus naturel mais identité légèrement changée selon README, 1.4 plus de détail/identité).

4. Restaurer toutes les frames, reconstruire au fps exact, remuxer la voix entière originale (pas une copie recompressée).

5. Contrôle scintillement : lecture lente, zoom bouche/dents, comparaison avant/après sur mêmes timecodes.

## Limites honnêtes et pièges

- GFPGAN invente du détail plausible : dents trop blanches/régulières, peau lissée, regard modifié ; ce n'est pas la personne « retrouvée », c'est une reconstruction.

- Traitement image par image sans cohérence temporelle : scintillement (flicker) sur dents et contours, surtout en mouvement.

- Restaurer tout le visage alors que seul le bas était flou peut dégrader les yeux nets d'origine ; envisager un masque bas-du-visage fondu (feather) plutôt que le remplacement complet.

- Double compression (frames JPG) : extraire en PNG si le disque le permet.

## Critères qualité mesurables

- Netteté bouche visiblement supérieure à Wav2Lip seul sur captures mêmes timecodes, sans dents fusionnées.

- Identité : la personne reste reconnaissable par un tiers qui la connaît ; aucun changement de forme d'yeux/nez.

- Flicker : pas de pulsation dents/peau en lecture à vitesse normale ; sinon baisser l'agressivité ou abandonner la restauration.

- Synchro inchangée après reconstruction : offset audio-vidéo 0 image, durée identique.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **CPU POSSIBLE MAIS LENT**.
- Wav2Lip ~1-2 Go RAM batch réduit + GFPGAN 512×512 par frame : sur 4 cœurs et ~2,1 Go dispo, traiter par petits lots, fermer le reste, mesurer 5 s. Installation : deux dépôts officiels, GFPGANv1.3.pth via releases GitHub dans experiments/pretrained_models, inference_gfpgan.py -v 1.3 -s 2. Ne pas lancer 60 s sans extrapolation mesurée.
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
