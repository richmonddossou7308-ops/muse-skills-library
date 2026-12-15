---
name: mediapipe-face-mesh-legacy
description: Use when: maintenir ou migrer un code MediaPipe Face Mesh legacy (mp.solutions.face_mesh, 468 points, iris en option), pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: nouveau projet (préférer Face Landmarker), identification.
---

# MediaPipe Face Mesh (legacy Solutions) — 468/478 points

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: maintenir ou migrer un code MediaPipe Face Mesh legacy (mp.solutions.face_mesh, 468 points, iris en option), pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: nouveau projet (préférer Face Landmarker), identification.

## Ce que c'est

Face Mesh legacy estime 468 landmarks 3D en temps réel, y compris sur mobile. L'option refine_landmarks active le modèle d'attention qui ajoute l'iris (478 points au total). Depuis le 10 mai 2023, Google a fait évoluer la solution vers MediaPipe Tasks Face Landmarker : le legacy reste utile pour du code existant et des exemples Python simples.

## Paramètres réels

- `FaceMesh(static_image_mode, max_num_faces=1, refine_landmarks, min_detection_confidence=0.5, min_tracking_confidence=0.5)`.
- `static_image_mode=True` : redétection chaque image (photos) ; False : tracking vidéo, plus rapide et stable.
- `refine_landmarks=True` : 478 points avec iris (indices 468-477), sinon 468.
- Entrée RGB ; sortie `multi_face_landmarks`, coordonnées normalisées x/y et z relatif.
- `min_tracking_confidence` ignoré en mode statique.

## Étapes

1. Identifier si le code cible dépend encore de mp.solutions ; sinon migrer vers Face Landmarker Tasks.
2. Photos : static True ; vidéo présentateur : static False, max_num_faces=1.
3. Activer refine_landmarks seulement si iris/regard nécessaires (coût + indices différents).
4. Convertir en pixels, dessiner un overlay de contrôle avant tout calcul géométrique.
5. Documenter la version mediapipe épinglée : les APIs legacy bougent entre releases.

## Pièges

- Mélanger indices 468 et 478 entre deux runs casse les calculs d'yeux/iris.
- RGB vs BGR OpenCV : oublier la conversion dégrade silencieusement la détection.
- z relatif, pas métrique ; pas d'identité, pas de restauration.

## Critères de qualité

- Nombre de points (468/478) cohérent dans tout le pipeline.
- Overlay vérifié, version épinglée, plan de migration noté.

## Licence exacte

MediaPipe Apache License 2.0 (dépôt google-ai-edge/mediapipe).

## Limites

Legacy : support et exemples vieillissants, préférer Face Landmarker pour tout nouveau travail.

## Source officielle

- https://mediapipe.readthedocs.io/en/latest/solutions/face_mesh.html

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
