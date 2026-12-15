---
name: talking-audio-segmentation-sync
description: >-
  Use when preparing speech audio for a talking character: levels, pauses, splitting dialogue into short clips and keeping voice synced to on-screen action. Not for voice cloning, TTS voice choice, or music mixing. Real voices only with documented consent.
---

# Talking Audio Segmentation Sync


## Principe

- La voix pilote tout : on synchronise l'image sur la prise
  vocale entière, on ne découpe jamais la voix mot à mot
  pour forcer une synchro — cela produit un bégaiement
  audible.
- Segmenter aux respirations et fins de phrase, jamais au
  milieu d'un mot ou d'une liaison.
- Pour un long montage, viser des clips courts image-vers-
  vidéo (règle utilisateur : petits morceaux assemblés)
  plutôt qu'un rendu unique très long qui dérive.

## Niveaux et propreté

- Une seule voix par piste de personnage ; pas de musique
  sous la voix envoyée au modèle, elle pollue la détection
  des phonèmes.
- Retirer ronflement, écho de pièce et bruits de bouche
  avant génération, pas après : le modèle anime aussi les
  bruits.
- Niveau régulier entre segments : un segment murmuré puis
  un segment crié donne deux intensités d'expression
  incohérentes.
- Garder une courte respiration naturelle en tête de segment
  ; un démarrage collé au premier phonème tronque
  l'ouverture de bouche.

## Segmentation pratique

1. Transcrire ou annoter les répliques avec personnage,
  émotion et action à l'écran.
2. Couper aux silences entre phrases ; chaque segment = une
  intention de jeu.
3. Nommer les segments dans l'ordre du montage
  (ep01_s03_replique) et garder la même numérotation pour
  les clips vidéo.
4. Noter pour chaque segment : début d'action attendu
  (tourner la tête, lever la main) pour vérifier la synchro
  au QA.
5. Si une réplique dépasse la durée confortable du modèle,
  la scinder en deux plans avec un changement d'angle plutôt
  qu'un plan qui dérive.

## Synchro action-voix

- La réplique démarre quand le personnage agit, pas avant :
  conducteur qui se tourne puis parle, accolade puis
  réplique.
- Au montage, caler le début du clip sur la première syllabe
  visible, puis vérifier la dernière syllabe avant la coupe.
- Ne pas étirer la vidéo pour rattraper l'audio : régénérer
  le segment ou ajuster la coupe.

## Pièges

- Envoyer un mixage final avec musique et effets au modèle
  parlant.
- Segments de durées très inégales sans raison : le rythme
  de la série devient saccadé.
- Changer de voix ou de micro entre épisodes sans le noter
  dans la fiche personnage.

## Critères de sortie

- Segments nommés, niveaux homogènes, une intention par
  segment, début d'action noté pour chacun.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
