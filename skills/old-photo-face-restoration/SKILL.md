---
name: old-photo-face-restoration
description: Use when: restaurer une vieille photo entière (rayures, dégradation globale) puis améliorer les visages, pour soi-même, un personnage fictif ou une personne/famille avec consentement documenté. Not for: présenter le résultat comme document historique authentique, usurpation.
---

# Bringing Old Photos Back to Life — vieille photo + visage

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: restaurer une vieille photo entière (rayures, dégradation globale) puis améliorer les visages, pour soi-même, un personnage fictif ou une personne/famille avec consentement documenté. Not for: présenter le résultat comme document historique authentique, usurpation.

## Ce que c'est

Pipeline Microsoft (CVPR 2020 oral / TPAMI 2022) en 3 étapes : restauration globale par translation d'espace latent (triplet domain translation), détection/alignment des visages par dlib 68 points, amélioration des visages (générateur progressif type Pix2PixHD+SPADE), puis warping retour. Gère explicitement les rayures via un détecteur de scratch qui produit un masque.

## Paramètres réels

- `python run.py --input_folder [dossier] --output_folder [sortie] --GPU 0` ; ajouter `--with_scratch` si photo rayée.
- `--GPU -1` = CPU ; `0,1,2` multi-GPU. `--HR` pour entrées haute résolution.
- `--checkpoint_name` défaut `Setting_9_epoch_100`.
- Détection rayures seule : `python detection.py --test_path ... --output_dir ... --input_size resize_256|full_size|scale_256`.
- Testé Ubuntu + GPU NVIDIA/CUDA, Python ≥3.6 ; chemins absolus recommandés par les auteurs.

## Étapes

1. Scanner en haute résolution, garder le scan brut archivé ; ne jamais écraser l'original familial.
2. Essai sans scratch d'abord ; si rayures traversent un visage, relancer avec `--with_scratch` et comparer.
3. Inspecter chaque visage restauré séparément : ce pipeline peut changer l'identité des petits visages de groupe.
4. Si un visage compte vraiment, comparer avec GFPGAN/RestoreFormer++ sur crop aligné et choisir par visage.
5. Livrer avant/après et mentionner que les détails sont reconstruits, pas retrouvés.

## Pièges

- Le modèle dlib 68 points a sa propre restriction (dataset iBUG 300-W, voir skill dlib) alors que le reste est MIT.
- Checkpoints séparés Face_Enhancement + Global à placer aux bons endroits ; Synchronized-BatchNorm à copier dans Face_Enhancement/models/networks.
- Photos de groupe : visages minuscules = invention forte, à signaler à la famille.
- Aucune VRAM minimale officielle publiée.

## Critères de qualité

- Rayures atténuées sans effacer traits ni vêtements d'époque.
- Chaque visage vérifié individuellement, pas seulement l'image globale.
- Original et restauré livrés ensemble.

## Licence exacte

Code et modèles pré-entraînés du dépôt microsoft/Bringing-Old-Photos-Back-to-Life sous MIT selon le README ; exception : shape_predictor_68 de dlib (Boost pour le code dlib, mais entraînement iBUG 300-W excluant l'usage commercial du modèle 68 points).

## Limites

Vieux pipeline (2020-2022) : souvent battu par GFPGAN/RestoreFormer++ sur le visage seul, mais unique pour rayures + global en une passe.

## Source officielle

- https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life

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
