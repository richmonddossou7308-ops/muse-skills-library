---
name: scrfd-face-detection
description: Use when: détecter vite des visages + 5 keypoints avec SCRFD (InsightFace) en vidéo ou batch, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: produit commercial avec poids InsightFace sans licence, identification de tiers.
---

# SCRFD — détection visage efficace

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: détecter vite des visages + 5 keypoints avec SCRFD (InsightFace) en vidéo ou batch, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: produit commercial avec poids InsightFace sans licence, identification de tiers.

## Ce que c'est

SCRFD (ICLR 2022) est le détecteur efficace d'InsightFace : redistribution d'échantillons et recherche d'architecture pour un fort rapport précision/FLOPs. Variantes _KPS avec 5 keypoints. C'est le détecteur des packs buffalo : SCRFD-500MF (buffalo_s/sc), 2.5GF (buffalo_m), 10GF (buffalo_l/antelopev2).

## Paramètres réels

- Taille : 500MF rapide/mobile, 2.5G intermédiaire, 10G précision max ; FLOPs comptés en VGA 640×480 dans le model zoo.
- `det_size` courant (640,640) via FaceAnalysis.prepare(ctx_id, det_size) ; ctx_id 0 = GPU, -1 = CPU dans l'usage InsightFace classique.
- `det_thresh`/`nms_thresh` comme RetinaFace : partir 0.5 / 0.4 puis mesurer.
- Pack buffalo_l 326 Mo, buffalo_s 159 Mo, buffalo_sc 16 Mo (détection+reconnaissance seulement) selon model zoo.
- Sortie : bbox + score + 5 keypoints si variante KPS.

## Étapes

1. Décider licence d'abord : poids InsightFace = non commercial, donc recherche/interne ou licence commerciale à acheter.
2. Choisir la taille selon cible : 500MF pour pré-tri vidéo, 10GF pour alignement avant restauration/embedding.
3. Mesurer rappel sur petits visages du projet à det_size 640, puis 1280 si besoin en acceptant le coût.
4. Chaîner alignement 5 points ; en vidéo, tracker pour éviter les sauts d'identité entre visages.

## Pièges

- Confondre FLOPs du nom (500MF/10GF) avec VRAM : ce n'est pas de la mémoire.
- Auto-téléchargement buffalo_l silencieux : en production, épingler et auditer les fichiers ONNX.
- mAP WIDER Face du model zoo ≠ performance sur vos frames (compression, profil, lumière).

## Critères de qualité

- Rappel/faux positifs mesurés sur échantillon projet.
- Temps par frame mesuré sur la machine cible, pas repris d'un benchmark.
- Provenance + licence du .onnx consignées.

## Licence exacte

Code InsightFace MIT ; TOUS les modèles pré-entraînés InsightFace (SCRFD inclus, manuels ou auto-téléchargés) : recherche non commerciale uniquement. Licence commerciale via InsightFace. Alternative commerciale : YuNet MIT ou MediaPipe Apache-2.0.

## Limites

Très bon détecteur, mais licence des poids bloquante pour un produit/pub payante sans accord.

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
