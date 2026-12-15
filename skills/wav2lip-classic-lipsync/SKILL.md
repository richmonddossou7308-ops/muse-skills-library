---
name: wav2lip-classic-lipsync
description: >-
  Use when lip-syncing an existing face video to a new audio track locally with the classic Wav2Lip model (Rudrabha/Wav2Lip), the CPU-feasible baseline replacing Sync.so for drafts. Not for commercial delivery, not for portrait-only avatar generation, not for diffusion-quality results.
---

# Wav2Lip Classic Lip-Sync

Wav2Lip (ACM Multimedia 2020, Prajwal et al.) repeint la bouche d'une vidéo existante à partir d'un audio quelconque. C'est la base classique faisable sans GPU, au prix d'un patch visage de 96×96 flou une fois recollé en 720p.

## Quand l'utiliser

- lip-syncing an existing face video to a new audio track locally with the classic Wav2Lip model (Rudrabha/Wav2Lip), the CPU-feasible baseline replacing Sync.so for drafts.
- Ne pas l'utiliser : commercial delivery, not for portrait-only avatar generation, not for diffusion-quality results.

## Licence — NON commerciale, vérifiée

- README officiel : « This repository can only be used for personal/research/non-commercial purposes » ; disclaimer : résultats réservés recherche/académique/personnel, « any form of commercial use is strictly prohibited » car entraîné sur LRS2.

- Aucun fichier LICENSE permissif dans le dépôt ; ne pas le présenter comme MIT/Apache.

- Conséquence pratique : brouillons, tests, projets personnels non monétisés uniquement. Pour une pub client ([boulangerie], KED MEUBLES…) : interdit, choisir un modèle à licence commerciale ou obtenir l'accord écrit des auteurs (contacts dans le README).

- Le modèle « HD » 192×288 mentionné par les auteurs est un produit commercial séparé, pas dans le dépôt ouvert.

## Prérequis réels

- Python + PyTorch + ffmpeg ; poids : checkpoint Wav2Lip ou Wav2Lip+GAN et détecteur de visage S3FD (liens du README).

- GPU NVIDIA recommandé mais **CPU faisable** : le patch 96×96 est petit ; sur VM sans GPU, prévoir un traitement lent (mesurer sur 5 s avant de lancer 60 s) et réduire `--face_det_batch_size` / `--wav2lip_batch_size`.

- VRAM : le README ne publie aucun chiffre GB ; l'inférence divise automatiquement le batch de détection en cas d'OOM. Ne pas inventer de minimum.

- Entrée idéale : visage de face ou trois-quarts léger, bouche visible, pas d'occlusion (main, micro, masque), éclairage stable.

## Paramètres réels (inference.py)

- Commande documentée : `python inference.py --checkpoint_path <ckpt> --face <video.mp4> --audio <audio>` ; sortie par défaut `results/result_voice.mp4`.

- `--pads haut bas gauche droite` (défaut `0 10 0 0`) : augmenter le bas (`--pads 0 20 0 0`) pour inclure le menton, conseil explicite du README.

- `--nosmooth` : si bouche déplacée ou « deux bouches », le lissage des détections est en cause ; réessayer avec ce drapeau.

- `--resize_factor` (défaut 1) : réduire la résolution d'entrée ; le README dit que 720p donne souvent mieux que 1080p car entraîné sur visages basse résolution.

- `--fps` défaut 25 (utile si l'entrée est une image fixe) ; `--wav2lip_batch_size` défaut 128, `--face_det_batch_size` défaut 16 : baisser sur CPU/petite VRAM.

- Audio : tout format lu par ffmpeg (wav, mp3, ou vidéo dont l'audio est extrait).

## Étapes

1. Préparer vidéo 720p 25 fps et audio propre (voir skill lip-sync-input-preparation).

2. Test court 5 s avec pads par défaut ; inspecter bouche, menton, dents image par image.

3. Ajuster pads puis `--nosmooth` si artefact ; un seul paramètre à la fois, noter chaque essai.

4. Lancer la durée complète seulement après validation du test ; garder la voix entière, sans découpe mot à mot.

5. Évaluer (SyncNet LSE-C/LSE-D + contrôle visuel bilabiales p/b/m) avant livraison.

## Limites honnêtes et pièges

- Patch généré 96×96 : bouche et bas du visage flous en 720p, dents pâteuses, barbe/moustache mal gérées.

- Profil marqué, tête qui tourne vite, visage petit dans le cadre : échecs fréquents de détection S3FD.

- Ne crée ni clignements ni mouvements de tête : si la source est figée, le résultat reste figé hors bouche.

- Silence : la bouche peut continuer de bouger légèrement ; vérifier les pauses et, si besoin, traiter les segments silencieux à part sans couper la voix.

## Critères qualité mesurables

- Fermetures bilabiales visibles sur p/b/m à ±1 image (25 fps = 40 ms) du son.

- Aucune double bouche, aucun menton coupé sur 100 % des images échantillonnées (1 image/s minimum).

- LSE-C en hausse et LSE-D en baisse par rapport à la vidéo non synchronisée, même protocole de mesure.

- Durée sortie = durée audio à ±1 image ; résolution 720p, aucun filigrane.

## Règles utilisateur et consentement

- Sortie par défaut **720p** (720×1280 vertical ou 1280×720 horizontal) ; ne pas monter en 1080p sans demande, le modèle classique n'y gagne rien et y perd souvent en netteté perçue.

- **Aucun filigrane** : pipeline local uniquement ; si un hébergeur tiers ajoute un logo, l'écarter.

- **Voix entière** : ne jamais découper la voix off mot à mot pour forcer la synchro (bégaiement) ; garder la prise complète et synchroniser les images sur elle.

- Consentement écrit de la personne filmée ou personnage fictif appartenant à l'utilisateur ; refuser toute imitation d'une personne réelle identifiable sans accord, tout propos trompeur ou diffamatoire.

- Signaler honnêtement dans la livraison : modèle utilisé, licence, plans restés flous ou corrigés, et si le résultat est non commercial.

## Faisabilité machine réelle (priorité CPU)
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Verdict : **FAISABLE CPU, baseline**.
- ~1-2 Go RAM en batch réduit (retours d'usage : ~1 Go avec wav2lip_batch_size 16 et face_det_batch_size 4, entrée 300×400) ; détection de visage = goulot CPU (retour sourcé : 10 s de vidéo ≈ 55-60 s de détection CPU non cachée, génération ensuite bien plus rapide avec cache). Checkpoint ~400 Mo rapporté. Installation exacte après accord : clone Rudrabha/Wav2Lip, environnement Python isolé, pip install -r requirements.txt, poids via liens README, ffmpeg système. Python 3.12 de la VM peut casser les vieilles dépendances épinglées : environnement dédié et test d'import avant tout.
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
