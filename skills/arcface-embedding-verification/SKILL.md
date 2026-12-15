---
name: arcface-embedding-verification
description: Use when: vérifier qu'un visage restauré/généré reste la même personne consentante via embedding ArcFace et similarité cosinus calibrée. Not for: identifier des tiers, contourner une vérification d'identité, surveillance, usurpation.
---

# ArcFace — embedding et vérification d'identité (consentie)

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: vérifier qu'un visage restauré/généré reste la même personne consentante via embedding ArcFace et similarité cosinus calibrée. Not for: identifier des tiers, contourner une vérification d'identité, surveillance, usurpation.

## Ce que c'est

ArcFace (CVPR 2019) apprend des embeddings faciaux avec marge angulaire additive ; en pratique InsightFace, un visage aligné 112×112 donne un vecteur 512-d (ResNet50/100) comparé en cosinus. Usage légitime ici : contrôle qualité — mesurer la dérive d'identité après restauration, génération ou lip-sync d'un présentateur consentant, et choisir le modèle/w qui la minimise.

## Paramètres réels

- Alignement 112×112 strict depuis 5 points, même template pour référence et test.
- Embedding normalisé L2 ; similarité = produit scalaire ∈ [-1,1].
- Aucun seuil universel : calibrer sur paires même-personne (poses/lumières variées) et personnes différentes du projet.
- Référence robuste : moyenne normalisée de plusieurs frames nettes consenties, pas une seule photo.
- Journaliser score + modèle + pack, jamais l'embedding brut si non nécessaire.

## Étapes

1. Obtenir consentement explicite pour enrôlement et comparaison ; définir rétention (idéalement session seulement).
2. Construire le jeu de calibration avant de juger un restaurateur.
3. Mesurer score avant/après restauration pour chaque candidat (GFPGAN versions, CodeFormer w, VQFR f…).
4. Choisir le réglage qui garde le score dans la distribution même-personne, pas le plus net visuellement.
5. Signaler tout score limite à un humain ; ne jamais automatiser une décision d'identité sur ce seul chiffre.

## Pièges

- Poids ArcFace InsightFace : non commercial recherche uniquement (voir InsightFace) ; alternative commerciale SFace Apache-2.0.
- Score élevé ≠ preuve d'identité ; score bas peut venir d'alignement/pose, pas d'un changement de personne.
- Embeddings = biométrie : stockage, partage et rétention encadrés, suppression sur demande.
- Biais démographiques possibles selon modèle/données : tester sur la personne réelle concernée.

## Critères de qualité

- Calibration documentée (distributions même/différent, seuil, marge).
- Consentement et rétention écrits ; embeddings supprimés en fin de tâche si promis.
- Décision finale humaine sur les cas limites.

## Licence exacte

Méthode publiée ; poids InsightFace non commerciaux. Code InsightFace MIT ne libère pas les poids ArcFace. Pour un produit, licence InsightFace ou SFace.

## Limites

Mesure de similarité, pas vérité d'identité ; sensible à l'alignement.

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
