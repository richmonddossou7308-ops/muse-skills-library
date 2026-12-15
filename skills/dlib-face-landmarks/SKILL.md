---
name: dlib-face-landmarks
description: Use when: obtenir des landmarks faciaux classiques avec dlib (shape_predictor 68 ou 5 points) pour alignement, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: usage commercial du modèle 68 points sans vérification, identification de tiers.
---

# dlib — landmarks 68 / 5 points (piège licence modèle)

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: obtenir des landmarks faciaux classiques avec dlib (shape_predictor 68 ou 5 points) pour alignement, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: usage commercial du modèle 68 points sans vérification, identification de tiers.

## Ce que c'est

dlib fournit un détecteur frontal HOG+SVM (et un détecteur CNN MMOD) puis des shape predictors par ensemble d'arbres de régression (Kazemi & Sullivan, CVPR 2014) : 68 points (mâchoire 0-16, sourcils 17-26, nez 27-35, yeux 36-47, bouche 48-67) ou 5 points pour la reconnaissance. Encore présent dans de vieux pipelines (Bringing Old Photos, CodeFormer option dlib).

## Paramètres réels

- `dlib.get_frontal_face_detector()` HOG ; upsample paramétrable pour petits visages au prix du temps.
- `shape_predictor_68_face_landmarks.dat` (~100 Mo décompressé) ou `shape_predictor_5_face_landmarks.dat`.
- Détecteur CNN `mmod_human_face_detector.dat` plus robuste, plus lent, GPU conseillé.
- Entrée niveaux de gris/RGB selon API ; sortie points en pixels image.
- 5 points suffisent pour aligner un embedding ; 68 pour géométrie bouche/yeux/mâchoire.

## Étapes

1. Choisir 5 vs 68 selon le besoin réel et la licence (ci-dessous).
2. Tester HOG sur profil/occlusion : s'il échoue, passer YuNet/MediaPipe plutôt que forcer dlib.
3. Overlay des points avant tout calcul d'alignement.
4. Épingler les .dat avec provenance dlib.net, jamais un miroir inconnu.

## Pièges

- Piège majeur : code dlib Boost Software License 1.0, modèles dlib-models en domaine public SAUF le 68 points entraîné sur iBUG 300-W dont la licence exclut l'usage commercial. Beaucoup de blogs écrivent l'inverse.
- HOG frontal : profils et inclinaisons fortes souvent manqués.
- Compilation dlib parfois pénible selon plateforme/Python.

## Critères de qualité

- Licence du .dat exact consignée, choix 5/68 justifié.
- Overlay correct, échecs de détection comptés.

## Licence exacte

Code dlib : Boost Software License 1.0. Modèles : domaine public selon dlib-models, exception shape_predictor_68 (iBUG 300-W, pas d'usage commercial). Le 5 points + réseau reconnaissance sont la voie dlib commerciale historique, à re-vérifier fichier par fichier.

## Limites

Classique et CPU, mais dépassé en robustesse par YuNet/MediaPipe/SCRFD.

## Source officielle

- http://dlib.net/files/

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
