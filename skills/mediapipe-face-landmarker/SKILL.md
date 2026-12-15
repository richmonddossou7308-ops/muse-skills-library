---
name: mediapipe-face-landmarker
description: Use when: tracker un visage en vidéo avec MediaPipe Face Landmarker (478 landmarks 3D, 52 blendshapes, matrice de transformation), pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: identification biométrique, restauration de pixels, usurpation.
---

# MediaPipe Face Landmarker — 478 landmarks + blendshapes

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: tracker un visage en vidéo avec MediaPipe Face Landmarker (478 landmarks 3D, 52 blendshapes, matrice de transformation), pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: identification biométrique, restauration de pixels, usurpation.

## Ce que c'est

Face Landmarker (Google AI Edge / MediaPipe Tasks) enchaîne BlazeFace (détection courte portée) + FaceMesh-V2 + prédiction de blendshapes dans un bundle .task. Sorties : 478 landmarks 3D par visage, 52 scores de blendshapes type ARKit, matrices de transformation faciale 4×4. C'est la brique tracking/expression qui remplace les fonctions landmark d'AKOOL/HeyGen en local, CPU/mobile/web.

## Paramètres réels

- `running_mode` IMAGE | VIDEO | LIVE_STREAM (web : IMAGE/VIDEO) ; VIDEO/LIVE_STREAM exploitent le tracking temporel.
- `num_faces` défaut 1 ; le lissage temporel ne s'applique que si num_faces=1.
- `min_face_detection_confidence`, `min_face_presence_confidence`, `min_tracking_confidence` : défauts 0.5 chacun, plage [0,1].
- `output_face_blendshapes` (52 scores) et `output_facial_transformation_matrixes` : faux par défaut, activer seulement si utilisés.
- Coordonnées landmarks normalisées (x,y dans l'image, z relatif) : convertir en pixels avec largeur/hauteur réelles.
- Left/right des blendshapes = côté du sujet, pas du spectateur ; une image miroir inverse les sorties.

## Étapes

1. Choisir mode VIDEO pour un clip, fournir des timestamps croissants frame par frame.
2. Garder num_faces=1 pour un présentateur afin de bénéficier du lissage ; multi-visages = associer les identités par proximité entre frames.
3. Régler les 3 seuils sur les frames difficiles (profil, main devant bouche) plutôt que baisser tout à 0.1.
4. Utiliser blendshapes pour piloter expression/avatar ou détecter bouche ouverte, pas comme vérité émotionnelle.
5. Pour alignement restauration : dériver 5 points (yeux/nez/bouche) du mesh ou préférer YuNet/RetinaFace dédiés.
6. Exporter landmarks en JSON/CSV par frame avec timestamp pour réutilisation montage 720p.

## Pièges

- Miroir selfie : left/right inversés, vérifier avant tout mapping d'avatar.
- z n'est pas une profondeur métrique absolue : ne pas en déduire des distances réelles.
- Occlusions longues (main, micro) : le tracking peut glisser, prévoir réinitialisation.
- Bundle .task à épingler/versionner comme un modèle, pas un détail.

## Critères de qualité

- Overlay landmarks vérifié sur frames face/profil/mouvement rapide.
- Blendshapes bouche/yeux cohérents avec la vidéo témoin.
- Aucune donnée biométrique d'identification produite ou stockée.

## Licence exacte

MediaPipe sous Apache License 2.0 (LICENSE du dépôt google-ai-edge/mediapipe ; model cards BlazeFace/FaceMesh annoncées Apache-2.0). Vérifier la model card du bundle exact avant redistribution.

## Limites

Tracking/expression excellents et libres, mais aucune restauration de pixels ni identité.

## Source officielle

- https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker/index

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
