---
name: face-alignment-5point
description: Use when: aligner un visage détecté vers un crop canonique (512 restauration, 112 embedding) par transformation de similarité 5 points, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: déformer un visage pour tromper une vérification d'identité.
---

# Alignement visage 5 points — crop canonique 512/112

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: aligner un visage détecté vers un crop canonique (512 restauration, 112 embedding) par transformation de similarité 5 points, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: déformer un visage pour tromper une vérification d'identité.

## Ce que c'est

L'alignement est l'étape qui décide de la qualité de tout le reste : une transformation de similarité (rotation+échelle+translation, sans cisaillement) envoie les 5 landmarks (yeux, nez, coins bouche) sur un template canonique. facexlib (FaceRestoreHelper) le fait pour GFPGAN/CodeFormer vers 512×512 avec recollage par masque doux ; OpenCV FaceRecognizerSF.alignCrop le fait vers 112×112 pour SFace ; InsightFace norm_crop vers 112 pour ArcFace.

## Paramètres réels

- Cible 512×512 : restauration (GFPGAN, CodeFormer, RestoreFormer++, VQFR, GPEN-512).
- Cible 112×112 : embedding (ArcFace, SFace). Ne jamais mélanger les templates.
- Méthode : estimateAffinePartial2D (LMEDS dans facexlib) ou Umeyama ; garder la matrice inverse pour recoller.
- Recollage : warp inverse + masque érodé/flouté (facexlib érode ~1/10 de la taille du visage et floute d'autant) ou masque parsing BiSeNet.
- Rejeter les détections dont la distance inter-yeux est minuscule (facexlib/CodeFormer utilisent un seuil type eye_dist) plutôt qu'aligner du bruit.

## Étapes

1. Vérifier l'ordre et la convention gauche/droite des 5 points du détecteur choisi, image miroir incluse.
2. Calculer la matrice, produire le crop, overlay du template attendu (yeux à hauteur constante).
3. Restaurer/embedder sur le crop seulement.
4. Recoller par matrice inverse avec masque doux ; inspecter bordure à 100 %.
5. En vidéo : lisser la matrice dans le temps pour éviter le jitter du crop, sans retarder les mouvements rapides.
6. Journaliser les frames rejetées (pas de visage, inter-yeux trop petit, profil extrême).

## Pièges

- Mauvais ordre de points = visage tourné/retourné que le restaurateur « répare » en inventant.
- Template 512 d'un modèle appliqué à un autre : dégradation silencieuse.
- Masque dur = couture visible ; masque trop large = fond restauré qui bave.
- Profil > ~60° : l'alignement frontal écrase le visage, mieux vaut ne pas restaurer.

## Critères de qualité

- Crop témoin : yeux/niveau, nez centré, bouche à hauteur template.
- Bordure de recollage invisible, matrice inverse testée aller-retour.
- Frames rejetées comptées et expliquées.

## Licence exacte

Technique générique ; facexlib MIT pour le code helper, mais licences des détecteurs/modèles en amont et aval à vérifier séparément (RetinaFace, parsing, restaurateur).

## Limites

Ne crée aucune information : un mauvais landmark donne un mauvais crop, quel que soit le modèle derrière.

## Source officielle

- https://pypi.org/project/facexlib/0.2.5/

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
