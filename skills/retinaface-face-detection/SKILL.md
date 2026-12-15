---
name: retinaface-face-detection
description: Use when: détecter des visages et leurs 5 points (yeux, nez, coins bouche) avec RetinaFace pour aligner/restaurer/tracker, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: identification de tiers sans consentement, surveillance, usurpation.
---

# RetinaFace — détection visage + 5 landmarks

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: détecter des visages et leurs 5 points (yeux, nez, coins bouche) avec RetinaFace pour aligner/restaurer/tracker, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: identification de tiers sans consentement, surveillance, usurpation.

## Ce que c'est

RetinaFace (CVPR 2020) est un détecteur single-stage dense avec supervision multi-tâche : boîte, score et 5 landmarks par visage, robuste aux petits visages et poses variées. C'est le détecteur historique des pipelines GFPGAN/CodeFormer via facexlib (backbones ResNet50 ou MobileNet0.25) et une brique InsightFace.

## Paramètres réels

- Sortie par visage : bbox (x1,y1,x2,y2), det_score ∈ [0,1], keypoints 5×2 dans l'ordre yeux/nez/coins de bouche.
- `det_thresh` : seuil de score, 0.5 point de départ courant ; baisser pour petits visages, monter contre faux positifs.
- `nms_thresh` : IoU NMS, ~0.4 courant ; trop bas fusionne des visages proches, trop haut crée des doublons.
- `input_size` détection : 640×640 courant ; augmenter pour foule/petits visages au prix du temps.
- Backbone : ResNet50 précis/lent, MobileNet0.25 rapide/léger (variantes facexlib).

## Étapes

1. Choisir la provenance du poids et sa licence AVANT le code (voir licence).
2. Détecter sur frames représentatives : face, profil, contre-jour, visage partiellement occlus.
3. Régler det_thresh sur le pire cas acceptable, vérifier les faux positifs sur fond/textures.
4. Passer les 5 points à l'alignement 512 (restauration) ou 112 (embedding), jamais aligner depuis la seule bbox.
5. En vidéo, lisser bbox/points dans le temps et gérer les frames sans détection (garder dernière position, marquer le trou).

## Pièges

- Licence piège : code InsightFace MIT, mais modèles pré-entraînés InsightFace = recherche non commerciale uniquement. Les poids RetinaFace via facexlib renvoient à Pytorch_Retinaface (MIT annoncé) : prouver la provenance du fichier exact.
- Petits visages de foule : landmarks imprécis même si la boîte est bonne.
- Masques/lunettes de soleil dégradent les points yeux/bouche.

## Critères de qualité

- Taux de détection mesuré sur un échantillon étiqueté à la main du projet.
- 5 points visuellement sur les bons traits sur 10 frames témoins.
- Licence du poids exact consignée.

## Licence exacte

Code InsightFace MIT ; modèles InsightFace non commerciaux (recherche uniquement, y compris téléchargés automatiquement). Implémentation Pytorch_Retinaface annoncée MIT via facexlib. Ne jamais écrire « RetinaFace = libre commercial » sans nommer le poids.

## Limites

Détection + 5 points seulement : pas d'identité, pas de mesh dense, pas d'expression.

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
