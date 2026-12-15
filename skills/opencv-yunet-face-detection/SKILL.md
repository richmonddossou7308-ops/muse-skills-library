---
name: opencv-yunet-face-detection
description: Use when: détecter des visages et 5 landmarks en local/commercial avec YuNet (OpenCV Zoo, FaceDetectorYN), CPU léger, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: identification seule (ajouter SFace), foule dense très petits visages sans test.
---

# OpenCV YuNet — détection visage + 5 landmarks (MIT)

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: détecter des visages et 5 landmarks en local/commercial avec YuNet (OpenCV Zoo, FaceDetectorYN), CPU léger, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: identification seule (ajouter SFace), foule dense très petits visages sans test.

## Ce que c'est

YuNet est un détecteur CNN minuscule (~75k paramètres, modèle ONNX ~230-338 Ko selon version) distribué par OpenCV Zoo et exposé par cv2.FaceDetectorYN (OpenCV ≥4.5.4 pour le tutoriel officiel). Sortie N×15 : x,y,w,h, 5 landmarks (œil droit/gauche, nez, coins bouche), score. C'est l'alternative commerciale propre à SCRFD/RetinaFace-InsightFace.

## Paramètres réels

- `cv2.FaceDetectorYN.create(model, config, input_size, score_threshold=0.9, nms_threshold=0.3, top_k=5000, backend_id, target_id)` (défauts API).
- En pratique projet : score_threshold 0.6-0.85 selon faux positifs tolérés ; tutoriel OpenCV 0.85, NMS 0.3, top_k 5000.
- `setInputSize((w,h))` à chaque changement de taille de frame, sinon coordonnées fausses.
- Modèles : face_detection_yunet_2023mar.onnx (récent) vs 2022mar pour vieilles versions OpenCV ; épingler le fichier.
- WIDER Face val rapporté par OpenCV : 0.830 easy / 0.824 medium / 0.708 hard (contexte du tutoriel, à re-mesurer).

## Étapes

1. Épingler modèle + version OpenCV, tester sur frames du projet (profil, petit visage, contre-jour).
2. Régler score_threshold au plus haut qui garde le rappel nécessaire ; journaliser les frames sans détection.
3. Passer les 5 landmarks à alignCrop SFace (112) ou à l'alignement restauration (512).
4. CPU d'abord : YuNet est fait pour ça ; GPU seulement si batch massif mesuré.
5. En vidéo 720p, détecter à pleine résolution ou demi-résolution selon taille de visage mesurée.

## Pièges

- Oublier setInputSize après resize = landmarks décalés sans erreur.
- Score 0.9 par défaut trop strict pour visages flous/petits : mesurer avant de conclure « ça ne marche pas ».
- Ordre des landmarks et convention gauche/droite à vérifier sur overlay, surtout image miroir.

## Critères de qualité

- Overlay bbox+5 points correct sur 10 frames témoins.
- Rappel mesuré, seuil consigné, modèle épinglé avec hash si production.

## Licence exacte

YuNet / OpenCV Zoo : MIT (fichier LICENSE du modèle face_detection_yunet). OpenCV lui-même Apache-2.0. Vérifier le LICENSE livré avec le .onnx exact.

## Limites

Moins fort que SCRFD-10G sur cas durs, mais libre commercialement et ultra-léger.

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
