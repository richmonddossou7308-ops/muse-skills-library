---
name: face-parsing-bisenet
description: Use when: segmenter un visage aligné en 19 classes (peau, cheveux, yeux, lèvres, lunettes…) avec BiSeNet pour masquer un recollage ou une retouche locale, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: modifier l'apparence d'un tiers sans consentement.
---

# Face parsing BiSeNet — masques 19 classes

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: segmenter un visage aligné en 19 classes (peau, cheveux, yeux, lèvres, lunettes…) avec BiSeNet pour masquer un recollage ou une retouche locale, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: modifier l'apparence d'un tiers sans consentement.

## Ce que c'est

BiSeNet (ECCV 2018) en version face-parsing.PyTorch segmente un crop visage 512×512 en 19 classes CelebAMask-HQ : background, skin, l_brow, r_brow, l_eye, r_eye, eyeglass, l_ear, r_ear, earring, nose, mouth, u_lip, l_lip, neck, necklace, cloth, hair, hat. C'est le parsing utilisé via facexlib (parsing_bisenet.pth) dans les pipelines GFPGAN/CodeFormer/GPEN pour recoller sans manger les cheveux.

## Paramètres réels

- Entrée crop aligné 512×512 ; sortie logits [1,19,512,512], argmax par pixel.
- Checkpoint historique `79999_iter.pth` / `parsing_bisenet.pth` (~53 Mo) via facexlib.
- Masque recollage typique : skin+nez+lèvres+yeux+sourcils en zone restaurée, hair/hat/cloth/background protégés.
- Adoucir le masque (flou gaussien quelques px) et éroder légèrement pour éviter les halos.
- Seuil sur softmax si besoin d'une zone d'incertitude plutôt qu'un argmax dur.

## Étapes

1. Aligner d'abord (512), parser ensuite : le modèle suppose un visage cadré.
2. Visualiser la carte des 19 classes sur frames témoins, surtout cheveux bouclés, barbe, lunettes, boucles d'oreille.
3. Construire le masque selon l'opération : restaurer peau seulement, protéger cheveux/lunettes/bijoux.
4. Composer, puis inspecter transitions peau/cheveux et peau/cou.
5. En vidéo, lisser le masque temporellement pour éviter le scintillement de bordure.

## Pièges

- Barbe et cheveux très texturés : classes confondues, masque à corriger ou élargir prudemment.
- CelebAMask-HQ : images non commerciales recherche/éducation selon ses termes ; le code/poids BiSeNet sont annoncés MIT, mais la question dataset reste à documenter pour du commercial.
- Crop non aligné ou visage de profil : parsing dégradé.

## Critères de qualité

- Carte de classes inspectée, masque final visualisé en overlay.
- Aucun cheveu/lunette mangé par la zone restaurée.
- Licence code/poids/dataset consignée séparément.

## Licence exacte

Code face-parsing.PyTorch et facexlib : MIT annoncés. Dataset CelebAMask-HQ : usage non commercial/recherche selon ses conditions — ne pas conclure « tout MIT » pour une livraison payante sans analyse.

## Limites

Masques seulement : ni restauration ni identité ; qualité bornée par l'alignement.

## Source officielle

- https://github.com/zllrunning/face-parsing.PyTorch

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
