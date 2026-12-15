---
name: musetalk-cpu-feasibility
description: >-
  Use when checking whether MuseTalk 1.5, superior to Wav2Lip and MIT-licensed, can run on the user's CPU-only VM or needs a GPU. Not for promising CPU production, not for training, not without measuring RAM on a short test.
---
# MuseTalk CPU Feasibility (supérieur à Wav2Lip, mais GPU)

MuseTalk 1.5 (Tencent Music, TMElyralab) repeint la zone bouche-mâchoire 256×256 en latent : plus net que le patch 96×96 de Wav2Lip et licence MIT commerciale. Sur la machine réelle de l'utilisateur, le verdict CPU est négatif en production.

## Quand l'utiliser
- Évaluer MuseTalk comme remplaçant supérieur à Wav2Lip et décider CPU vs GPU loué.
- Ne pas l'utiliser : promettre une production CPU sur 4 cœurs / ~2,1 Go RAM disponibles.

## Licence — MIT, commerciale
- Code et modèle MIT selon README ; le fichier de licence ajoute un manifeste de dépendances (sd-vae-ft-mse, Whisper, face-parsing MIT ; DWpose Apache-2.0).
- README : modèle « available for any purpose, even commercially » selon les comparatifs ayant lu le dépôt.
- C'est le candidat commercial propre du groupe, contrairement à Wav2Lip/VideoReTalking/Diff2Lip/CodeFormer.
- Consentement de la personne filmée toujours requis, licence MIT ou non.

## Prérequis réels documentés
- Inférence fp16 testée sur GPU laptop RTX 3050 Ti 4 Go VRAM : clip 8 s en ~5 minutes à ce niveau bas.
- Temps réel 30 fps+ annoncé sur NVIDIA Tesla V100, pas sur CPU.
- UNet ~0,85 milliard de paramètres, checkpoint ~3,4 Go ; ensemble des poids à télécharger via le script du dépôt.
- Entrée vidéo 25 fps (fréquence d'entraînement), région visage 256×256.
- Environnement documenté : conda Python 3.10, torch 2.0.1 + torchvision 0.15.2 + torchaudio 2.0.2 roue cu118, requirements, download_weights.sh.
- Commandes d'installation exactes (à ne lancer qu'après accord, skill seulement ici) :
- `conda create -n MuseTalk python==3.10` puis `conda activate MuseTalk`
- `pip install torch==2.0.1 torchvision==0.15.2 torchaudio==2.0.2 --index-url https://download.pytorch.org/whl/cu118`
- `pip install -r requirements.txt` puis `sh ./download_weights.sh`
- Inférence documentée : `sh inference.sh v1.5 normal` selon le README du dépôt installé.

## Faisabilité machine réelle
- Machine : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, Python 3.12, aucun GPU.
- Checkpoint UNet seul ~3,4 Go : supérieur à la RAM disponible avant même VAE, Whisper et frames.
- fp16 CPU lent et souvent non accéléré ; attendre des minutes par seconde de vidéo, à mesurer, pas à promettre.
- Verdict : supérieur à Wav2Lip en qualité et licence, **non faisable en production sur ce CPU/RAM**.
- Voie réaliste : GPU loué ponctuel 4 Go VRAM minimum documenté, ou DH_live_mini/Wav2Lip en local selon licence et usage.
- Ne pas installer les poids sur la VM sans accord explicite : plusieurs Go et RAM insuffisante.

## Paramètres réels
- `--version v15` avec `--extra_margin 10` et `--parsing_mode jaw` par défaut en 1.5 selon la documentation.
- `--bbox_shift` n'agit qu'en v1.0 : positif ouvre plus la bouche, négatif la ferme ; lire la plage imprimée par le script.
- Batch inférence hors ligne par défaut plus petit que le mode temps réel ; baisser si OOM GPU.
- Restauration GFPGAN suggérée par le README si 256×256 manque de netteté, avec ses propres limites d'identité.

## Étapes d'évaluation honnête
1. Confirmer l'usage commercial visé et le consentement.
2. Ne pas tenter l'installation complète sur la VM actuelle sans accord et sans plan RAM.
3. Tester sur GPU 4 Go+ un clip 8 s français avec bilabiales ; mesurer temps et VRAM.
4. Comparer à Wav2Lip et DH_live_mini sur mêmes frames : netteté, dents, identité, LSE.
5. Décider au coût total : location GPU ponctuelle contre qualité/licence gagnées.

## Limites honnêtes et pièges
- 256×256 reste une zone visage limitée en gros plan 720p vertical.
- Dépendances et poids multiples : installation lourde, versions épinglées anciennes.
- Le chiffre « temps réel » suppose une V100 ; le répéter pour un CPU serait trompeur.
- Aucun filigrane en local ; ne pas passer par un hébergeur qui en ajoute.

## Critères mesurables
- Temps par seconde de vidéo et VRAM/RAM pic mesurés sur le matériel réel utilisé.
- Bilabiales fermées à ±1 image, identité stable, dents non fusionnées.
- LSE-C/LSE-D meilleurs que Wav2Lip sur même protocole, ou écart rapporté honnêtement.
- Livraison 720p, voix entière, aucun filigrane, licence MIT citée.

## Règles utilisateur et consentement
- Sortie 720p par défaut, aucun filigrane, voix entière jamais découpée mot à mot.
- Consentement écrit de la personne ou personnage appartenant à l'utilisateur.
- Signaler modèle, licence, matériel et réserves dans la livraison.

## Checklist finale avant livraison
- Fichier relu en entier à vitesse normale sur téléphone ou équivalent 720p.
- Début, milieu et fin vérifiés : synchro, identité, artefacts, silences.
- Durée, résolution, fps, taille et absence de filigrane mesurés et rapportés.
- Licence du modèle et usage permis écrits noir sur blanc pour l'utilisateur.
- Réserves restantes nommées précisément, sans minimiser les défauts visibles.
