---
name: insightface-face-analysis
description: Use when: utiliser InsightFace FaceAnalysis (buffalo_l etc.) pour détection, landmarks 2d106/3d68 et embedding ArcFace en recherche, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: usage commercial des modèles sans licence, identification de tiers, face-swap inswapper sans licence.
---

# InsightFace FaceAnalysis — détection, landmarks, embedding

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: utiliser InsightFace FaceAnalysis (buffalo_l etc.) pour détection, landmarks 2d106/3d68 et embedding ArcFace en recherche, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: usage commercial des modèles sans licence, identification de tiers, face-swap inswapper sans licence.

## Ce que c'est

La librairie Python InsightFace assemble en un appel : détection SCRFD, alignment/landmarks (2d106 et 3d68 dans buffalo_l/m/s), reconnaissance ArcFace (ResNet50@WebFace600K pour buffalo_l, MobileFaceNet pour buffalo_s, ResNet100@Glint360K pour antelopev2) et attributs genre/âge. Backend ONNX Runtime depuis la v0.2. C'est la référence qualité, avec la licence la plus piégeuse.

## Paramètres réels

- `FaceAnalysis(name='buffalo_l', allowed_modules=['detection','recognition'])` pour ne charger que le nécessaire.
- `app.prepare(ctx_id=0, det_size=(640,640))` ; ctx_id négatif = CPU selon convention InsightFace.
- Packs : buffalo_l 326 Mo (défaut, auto-download), buffalo_m 313 Mo, buffalo_s 159 Mo, buffalo_sc 16 Mo, antelopev2 407 Mo (manuel).
- Chaque face : bbox, kps 5 points, landmark_2d_106, landmark_3d_68, embedding (512-d pour les ResNet ArcFace), det_score, sexe/âge si module chargé.
- Similarité : produit scalaire d'embeddings normalisés (cosinus) ; seuil à calibrer sur vos paires, aucun seuil universel.

## Étapes

1. Lire la licence modèles avant d'écrire une ligne destinée à un client.
2. Restreindre allowed_modules : moins de modèles chargés = moins de surface licence et de RAM.
3. Épingler le pack et ses fichiers ONNX, interdire l'auto-download en production.
4. Calibrer le seuil de similarité sur paires même personne / personnes différentes du projet, avec marge.
5. Ne jamais stocker d'embeddings de tiers sans base légale et consentement ; préférer traitement éphémère.
6. Pour du commercial sans licence InsightFace : basculer YuNet+SFace ou MediaPipe.

## Pièges

- « Code MIT » ne couvre PAS les modèles : le README dit explicitement non-commercial research only, auto-download inclus.
- inswapper et reconnaissance open-source ont des contacts licence dédiés annoncés par InsightFace : ne pas les utiliser commercialement sur la foi du MIT.
- Âge/genre : estimations biaisées possibles, ne pas en faire une décision.
- Embeddings = données biométriques : sensibilité maximale, rétention minimale.

## Critères de qualité

- Seuil calibré avec taux faux-accept/faux-rejet mesurés, pas copié d'un blog.
- Modules chargés listés, pack épinglé, licence consignée.
- Consentement documenté pour chaque identité enrôlée.

## Licence exacte

Code MIT (académique et commercial) ; données d'entraînement et modèles entraînés dessus : recherche non commerciale uniquement, téléchargement manuel ou automatique. Licence commerciale séparée auprès d'InsightFace.

## Limites

Qualité de référence mais non libre commercialement en poids ; biométrie encadrée.

## Source officielle

- https://github.com/deepinsight/insightface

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
