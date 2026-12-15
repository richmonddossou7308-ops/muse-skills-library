---
name: restoreformer-plusplus-face-restoration
description: Use when: attention croisée multi-têtes, dictionnaire ROHQD 1024x256, checkpoint RestoreFormer++.ckpt, entrée RGB [-1,1] 512, pour soi-même/fictif/consentement documenté. Not for: swap, usurpation.
---

# RestoreFormer++ — restauration visage

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: restaurer un visage dégradé avec RestoreFormer/RestoreFormer++ (attention spatiale + dictionnaire), alternative Apache-2.0 à CodeFormer, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: face-swap, usurpation, suppression de filigrane.

## Ce que c'est

RestoreFormer (CVPR 2022) puis RestoreFormer++ (TPAMI 2023) restaurent via attention croisée multi-têtes pleinement spatiale entre le visage corrompu et des paires clé-valeur de haute qualité (dictionnaire ROHQD, codebook 1024×256 dans la version ++). Entrée : crop aligné 512×512, RGB normalisé [-1,1], sortie même taille, déterministe. Le code RestoreFormer original a été fusionné dans le dépôt RestoreFormer++.

## Paramètres réels

- Checkpoint officiel `RestoreFormer++.ckpt` (release v1.0.0 du dépôt wzhouxiff/RestoreFormerPlusPlus).
- Pas de curseur de fidélité : le compromis est figé par le modèle ; régler l'intensité par blend avec le crop original si trop fort.
- Pré-traitement obligatoire : détection + alignement 5 points vers le template 512 (facexlib ou équivalent), puis recollage masqué.
- Précision : fp32 de référence ; conversions fp16 rapportées quasi équivalentes par des ports tiers, à valider sur image témoin avant usage.
- Aucune VRAM minimale officielle publiée : mesurer, ne pas inventer de chiffre.

## Étapes

1. Vérifier consentement/droits et caractère commercial ou non de la livraison.
2. Aligner le crop 512 exactement comme les autres restaurateurs pour comparer à armes égales (même crop que GFPGAN/CodeFormer).
3. Restaurer, recoller avec masque doux, inspecter bordure et cheveux.
4. Comparer texture de peau vs GFPGAN v1.3/v1.4 : RestoreFormer++ vise réalisme + fidélité, souvent moins « plastique ».
5. Si identité dérive : blend 60-80 % restauré / original aligné, ou changer de modèle.
6. Exporter PNG maître, déclinaison 720p sans filigrane.

## Pièges

- Sans alignement correct, le modèle dégrade au lieu de restaurer : l'erreur vient presque toujours du crop.
- Pas de bg upsampler intégré comparable : traiter le fond séparément si besoin.
- Entraîné sur FFHQ (compilation CC BY-NC-SA) : la question dataset→poids reste juridiquement discutée même si le code est Apache.
- Éviter les poids convertis de provenance inconnue ; partir du checkpoint officiel.

## Critères de qualité

- Même crop d'entrée que les modèles comparés, choix documenté.
- Texture peau naturelle à 100 %, pas d'effet cire.
- Identité validée par la personne ou le client.

## Licence exacte

Apache-2.0 pour le code RestoreFormer++ (dépôt wzhouxiff/RestoreFormerPlusPlus), sans carve-out tiers signalé dans les sources consultées ; réserve FFHQ ci-dessus. C'est un candidat commercial plus simple que CodeFormer/GPEN, sous réserve de lecture du LICENSE exact de la version utilisée.

## Limites

Pas de contrôle fidélité, pas de traitement fond intégré, détails hallucinés comme tous les restaurateurs aveugles.

## Source officielle

- https://github.com/wzhouxiff/RestoreFormerPlusPlus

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
