---
name: diff2lip-diffusion-lipsync
description: >-
  Use when evaluating Diff2Lip audio-conditioned diffusion lip-sync on existing face videos for higher visual quality than GAN baselines. Not for commercial use (CC BY-NC 4.0), not for real-time, not on CPU-only VM.
---

# Diff2Lip Diffusion Lip-Sync

Diff2Lip (WACV 2024) conditionne un modèle de diffusion par l'audio pour générer les lèvres : qualité visuelle supérieure aux GAN classiques, coût de calcul et licence en contrepartie.

## Quand l'utiliser

- evaluating Diff2Lip audio-conditioned diffusion lip-sync on existing face videos for higher visual quality than GAN baselines.
- Ne pas l'utiliser : commercial use (CC BY-NC 4.0), not for real-time, not on CPU-only VM.

## Licence — CC BY-NC 4.0, vérifiée

- README officiel : texte/code sous Creative Commons Attribution-NonCommercial 4.0 ; partage et adaptation avec crédit, **usage commercial interdit**.

- Pub, vidéo monétisée, travail client : exclus sans accord séparé.

## Prérequis réels

- README : conda Python 3.9, ffmpeg 5.0.1 (conda-forge), requirements du dépôt.

- GPU requis en pratique ; `NUM_GPUS` contrôle le nombre de GPU, >1 lance la génération distribuée. Pas de temps réel (dit explicitement).

- Checkpoint à télécharger et placer dans `checkpoints`, chemin à renseigner dans le script d'inférence.

- CPU sans GPU : ne pas promettre de délai ; diffusion = nombreuses étapes par frame.

## Paramètres réels

- Inférence par liste de paires audio-vidéo via `scripts/inference.sh` (appelle `generate.py` ou `generate_dist.py`).

- Variables à régler : `real_video_root`, `model_path`, `sample_path`, `NUM_GPUS`.

- Vidéo unique : `--is_voxceleb2=False`, `--generate_from_filelist=0`, puis `--video_path`, `--audio_path`, `--out_path`.

- Autre dataset (ex. LRW) : `--is_voxceleb2=False` et filelists reconstruction/cross correspondantes.

- Modes : reconstruction (première frame + audio) vs cross (vidéo conduite par un autre audio).

## Étapes

1. Confirmer usage non commercial ; sinon arrêter et choisir une autre voie.

2. Test court sur GPU, mesurer secondes de calcul par seconde de vidéo.

3. Comparer à Wav2Lip sur mêmes frames : netteté, dents, identité, synchro LSE.

4. Ne généraliser que si le gain visuel justifie le temps GPU mesuré.

## Limites honnêtes et pièges

- Diffusion : risque de variation d'identité/texture entre frames, coût élevé sur longue durée.

- Scripts pensés dataset (VoxCeleb2/LRW) : l'adaptation vidéo unique demande de lire le script, pas de deviner les drapeaux.

- Qualité papier ≠ qualité sur visage africain en 720p vertical : tester sur le vrai plan de l'utilisateur.

## Critères qualité mesurables

- Netteté et dents supérieures au baseline GAN sur captures appariées, identité stable début/fin.

- Bilabiales ±1 image ; LSE-C/LSE-D rapportés.

- Temps GPU par minute de vidéo mesuré et annoncé avant production.

- 720p, sans filigrane, voix entière.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **NON FAISABLE CPU**.
- Diffusion multi-étapes, NUM_GPUS documenté, pas de temps réel revendiqué. Aucun mode CPU officiel. Écarter sur 4 cœurs / 2,1 Go dispo.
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
