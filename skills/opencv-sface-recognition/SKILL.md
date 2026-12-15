---
name: opencv-sface-recognition
description: Use when: vérifier/comparer des visages consentants avec SFace (OpenCV Zoo) + YuNet, pile commerciale Apache/MIT, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: identifier des tiers sans consentement, surveillance.
---

# OpenCV SFace — embedding 128-d commercial (Apache-2.0)

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: vérifier/comparer des visages consentants avec SFace (OpenCV Zoo) + YuNet, pile commerciale Apache/MIT, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: identifier des tiers sans consentement, surveillance.

## Ce que c'est

SFace (TIP 2021, perte hypersphérique à sigmoïde) en version OpenCV Zoo : backbone MobileFaceNet, visage aligné 112×112 via FaceRecognizerSF.alignCrop depuis les 5 landmarks YuNet, embedding 128-d, comparaison cosinus ou L2 via match(). C'est le remplaçant commercialement propre d'ArcFace-InsightFace pour le contrôle d'identité d'un présentateur.

## Paramètres réels

- Modèle `face_recognition_sface_2021dec.onnx` (~37 Mo) ; YuNet ~0.2-0.3 Mo en amont.
- `cv2.FaceRecognizerSF.create(model, config)`, `alignCrop(img, face_row)`, `feature(aligned)`, `match(feat1, feat2, cv2.FaceRecognizerSF_FR_COSINE)`.
- Seuils OpenCV Zoo rapportés : cosinus 0.363 et L2 1.128 (contexte LFW 99.60 % dans le tutoriel) — point de départ, à recalibrer sur vos paires.
- Normaliser l'embedding pour que produit scalaire = cosinus si comparaison manuelle.
- CPU suffisant pour contrôle qualité batch ; pas besoin GPU.

## Étapes

1. Détecter YuNet, aligner alignCrop, embedder référence et frames test avec le même code.
2. Calibrer seuil sur paires même/différent du projet avant de juger une restauration.
3. Comparer candidats restauration/génération au score SFace + inspection visuelle.
4. Consentement + rétention minimale des embeddings, comme toute biométrie.

## Pièges

- Ne pas appliquer le seuil ArcFace à SFace ni l'inverse : distributions différentes.
- Alignement depuis une autre convention de landmarks que YuNet : vérifier alignCrop attend la ligne face YuNet complète.
- Question dataset d'entraînement discutée malgré Apache-2.0 des poids OpenCV Zoo : consigner la provenance.

## Critères de qualité

- Seuil calibré projet, pas seulement 0.363 copié.
- Pile YuNet MIT + SFace Apache-2.0 consignée avec fichiers épinglés.

## Licence exacte

SFace OpenCV Zoo : Apache-2.0 pour les poids distribués ; YuNet MIT ; OpenCV Apache-2.0. Vérifier les LICENSE des fichiers exacts téléchargés.

## Limites

128-d MobileFaceNet : moins discriminant qu'ArcFace R100 sur cas durs, mais libre et léger.

## Source officielle

- https://docs.opencv.org/5.x/tutorials/dnn/dnn_face/dnn_face.html

Skill originale rédigée depuis la documentation publique officielle ci-dessus ; aucun code ni poids copié, aucune installation exécutée par cette fiche.
Sortie vidéo éventuelle : 720p, aucun filigrane ajouté.

## Entrées et sorties attendues

- Entrée : copie de travail du média source, jamais l'original unique.
- Entrée : identité de la personne et base de consentement notées dans le dossier.
- Entrée : usage final déclaré (personnel, recherche, client, publicité) avant choix du modèle.
- Sortie : média traité en 720p si vidéo, sans aucun filigrane ajouté.
- Sortie : témoin avant/après sur au moins une frame ou photo représentative.
- Sortie : journal des paramètres exacts utilisés, pour reproduire le résultat.
- Sortie : mention des frames ou visages rejetés et de la raison du rejet.

## Protocole de test

1. Choisir un échantillon court mais difficile : parole, sourire, léger profil, lumière réelle du projet.
2. Lancer un seul réglage à la fois et noter l'effet, sinon la cause d'un défaut reste inconnue.
3. Inspecter à 100 % les yeux, les dents, les oreilles, les cheveux et la bordure de traitement.
4. Inspecter en lecture normale si vidéo : un défaut invisible en pause peut scintiller en mouvement.
5. Comparer l'identité avec la référence consentie, à l'œil et, si utile, par score calibré.
6. Faire valider par la personne concernée ou le client avant le rendu complet.
7. Archiver l'échantillon validé avec ses paramètres comme référence de non-régression.

## Journal de production

- Modèle et version exacts, nom du fichier de poids et sa provenance.
- Licence vérifiée pour le code, pour les poids et, si pertinent, pour les données d'entraînement.
- Paramètres non par défaut et raison de chaque écart.
- Machine utilisée et temps mesuré, sans extrapoler à une autre machine.
- Défauts observés, réglage qui les corrige, défauts restants assumés.
- Décision go / no-go et nom de la personne qui valide.

## Décision go / no-go

- No-go si le consentement est absent, ambigu ou retiré.
- No-go si la licence du poids interdit l'usage visé, même si le code est libre.
- No-go si l'identité dérive au point que la personne ne se reconnaît plus.
- No-go si le résultat doit passer pour un enregistrement authentique alors qu'il est reconstruit.
- Go seulement si échantillon, licence, consentement et critères de qualité sont tous au vert.
