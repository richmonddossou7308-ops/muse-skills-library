---
name: gpen-face-enhancement
description: Use when: évaluer GPEN (GAN Prior Embedded Network) pour restaurer/coloriser/compléter un visage en recherche non commerciale, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: usage commercial sans accord Alibaba, face-swap, usurpation.
---

# GPEN — amélioration visage (licence restrictive)

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: évaluer GPEN (GAN Prior Embedded Network) pour restaurer/coloriser/compléter un visage en recherche non commerciale, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: usage commercial sans accord Alibaba, face-swap, usurpation.

## Ce que c'est

GPEN (DAMO Academy, CVPR 2021) embarque un décodeur StyleGAN2 pré-entraîné comme prior dans un réseau en U : les traits profonds contrôlent structure globale, les traits superficiels les détails locaux. Tâches du dépôt : FaceEnhancement (BFR 256/512), colorisation 1024, inpainting 1024, Seg2Face 512. Détection RetinaFace-R50 + face parsing pour recoller proprement.

## Paramètres réels

- `--task FaceEnhancement --model GPEN-BFR-512 --in_size 512 --channel_multiplier 2 --narrow 1`.
- `--use_sr --sr_scale 4` : super-résolution du reste de l'image (modèles realesrnet x2/x4 fournis).
- `--use_cuda` optionnel : sans, CPU possible (ajouté 2021-12-09). `--save_face` sauvegarde les crops.
- Colorisation : `--task FaceColorization --model GPEN-Colorization-1024 --in_size 1024`.
- Inpainting : `--task FaceInpainting --model GPEN-Inpainting-1024 --in_size 1024`.
- Les auteurs précisent que le modèle public 512 n'est pas leur meilleur, pour raisons commerciales ; GPEN-BFR-2048 retiré pour les mêmes raisons.

## Étapes

1. Vérifier consentement ET licence avant tout : si livraison payante, s'arrêter ou obtenir un accord.
2. Tester BFR-512 sur frame témoin, comparer à GFPGAN/RestoreFormer++ sur le même crop.
3. Contrôler le recollage par parsing : cheveux, lunettes, barbe sont les zones à risque.
4. Colorisation/inpainting seulement sur crop aligné, jamais comme « vérité » historique.
5. Exporter 720p sans filigrane si usage autorisé.

## Pièges

- Licence du README officiel : « © Alibaba, 2021. For academic and non-commercial use only » et pas de fichier LICENSE permissif dans le dépôt : traiter comme non commercial strict, malgré des fiches tierces annonçant Apache-2.0 pour des redistributions ModelScope — vérifier la provenance exacte du poids utilisé.
- Modèle public volontairement pas le meilleur : ne pas juger la méthode sur ce seul poids, ni promettre un niveau client.
- Aucune VRAM minimale officielle publiée.

## Critères de qualité

- Décision licence écrite dans le dossier projet avant production.
- Comparaison même crop vs alternative Apache/MIT.
- Pas d'artefact de parsing sur cheveux/lunettes.

## Licence exacte

Académique et non commercial uniquement selon le README officiel yangxy/GPEN. Toute redistribution ModelScope sous Apache-2.0 doit être prouvée fichier par fichier, pas supposée.

## Limites

Excellent en recherche, risqué en production commerciale ; poids publics limités.

## Source officielle

- https://github.com/yangxy/GPEN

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
