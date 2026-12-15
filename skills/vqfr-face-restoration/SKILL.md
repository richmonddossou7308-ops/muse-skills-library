---
name: vqfr-face-restoration
description: Use when: TencentARC dictionnaire vector-quantifié et décodeur parallèle, fidelity_ratio -f v2, extensions CUDA deform_conv, pour soi-même/fictif/consentement documenté. Not for: swap, usurpation.
---

# VQFR v2 — restauration visage à fidélité réglable

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: restaurer un visage avec VQFR v2 (dictionnaire vector-quantifié) et son fidelity_ratio, alternative Apache-2.0 à CodeFormer, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: face-swap, usurpation.

## Ce que c'est

VQFR (TencentARC, ECCV 2022 oral) combine un dictionnaire vector-quantifié de détails faciaux haute qualité et un décodeur parallèle (texture + principal) pour garder des détails fins fidèles. La v2 (2022-10-16) met l'accent sur la qualité de la branche texture et ajoute un contrôle utilisateur de fidélité. Détection/alignement via facexlib, fond via Real-ESRGAN en option.

## Paramètres réels

- `python demo.py -i inputs/whole_imgs -o results -v 2.0 -s 2 -f 0.1` (exemple officiel).
- `-f` fidelity_ratio ∈ [0,1] v2 uniquement : 0 = meilleure qualité, 1 = meilleure fidélité, défaut 0. Commencer 0.1-0.3 pour présentateur, monter si identité dérive.
- `-s` upscale final (défaut exemple 2) ; réduire pour cible 720p.
- `-v 1.0|2.0` : préférer 2.0 sauf reproduction d'un résultat v1.
- Extensions CUDA dans le setup (deform_conv, fused_act, upfirdn2d) : environnement de compilation à prévoir, contrairement au GFPGAN « clean ».

## Étapes

1. Vérifier consentement/droits et usage commercial envisagé.
2. Planche -f 0 / 0.2 / 0.5 / 0.8 sur même crop, choisir identité d'abord.
3. Comparer à GFPGAN v1.4 sur texture (pores, cheveux) et à RestoreFormer++ sur naturel.
4. Recoller, contrôler bordure, exporter PNG + 720p sans filigrane.

## Pièges

- f=0 par défaut peut surprendre : très propre mais identité lissée.
- Compilation d'extensions CUDA = friction d'installation ; aucun chiffre VRAM officiel publié.
- Licence Apache-2.0 sauf composants tiers listés : lire LICENSE comme pour GFPGAN.

## Critères de qualité

- Valeur -f choisie documentée avec planche témoin.
- Détails fins présents sans invention de traits (grains de beauté conservés ou signalés).

## Licence exacte

Apache License 2.0 (TencentARC/VQFR) excepté composants tiers listés dans LICENSE. Alternative commerciale plus défendable que CodeFormer (S-Lab non commercial), sous réserve des tiers.

## Limites

Écosystème plus petit que GFPGAN, installation plus lourde, détails toujours hallucinés.

## Source officielle

- https://github.com/TencentARC/VQFR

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
