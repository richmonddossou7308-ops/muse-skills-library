---
name: talking-clip-qa-gate
description: >-
  Use when accepting or rejecting a generated talking-character clip: lips, teeth, eyes, hands, flicker, resolution, watermark and sync criteria before montage. Not for generating the clip or directing expression. Real people only with documented consent.
---

# Talking Clip QA Gate


## Visionnage de contrôle

- Regarder le clip en entier à vitesse réelle, puis image
  par image sur les syllabes accentuées.
- Contrôler aussi en muet : la bouche doit raconter la
  phrase sans le son.
- Contrôler sur téléphone à taille de diffusion, pas
  seulement en plein écran.

## Lèvres et dents

- Fermetures labiales présentes sur les sons qui l'exigent
  (p, b, m) ; bouche qui ne se ferme jamais = rejet.
- Dents stables : pas de dents qui fusionnent, doublent ou
  changent de nombre entre images.
- Langue et intérieur de bouche plausibles, pas de cavité
  noire clignotante.
- Synchro : première et dernière syllabe calées sur l'audio,
  pas de retard visible constant.

## Yeux, peau, cheveux

- Clignements naturels, iris stables, pas d'œil qui dérive
  indépendamment.
- Peau sans scintillement ni changement de teint entre
  segments adjacents.
- Cheveux et bord du visage sans halo ni fondu sur le fond ;
  boucles d'oreilles et lunettes stables si présentes.

## Mains et corps

- Mains : nombre de doigts correct quand elles entrent dans
  le cadre, pas de main qui traverse le visage ou fusionne
  avec le menton.
- Épaules et tenue stables ; motifs de tissu sans moiré
  animé.
- Gestuelle proportionnée à la réplique ; geste dramatique
  sur phrase neutre = retake ou recadrage plus serré.

## Technique

- Résolution et ratio conformes à la cible (720p par défaut,
  vertical si série courte), aucun filigrane visible.
- Flicker : fond, lumière et netteté stables ; pompage de
  netteté = rejet.
- Audio : niveau homogène avec les segments voisins, pas de
  souffle ajouté par la génération.
- Nom de fichier et segment correspondant à la segmentation
  audio d'origine.

## Décision

- Accepter, retake avec un seul changement à la fois (photo,
  audio, intensité, cadrage), ou rejeter et changer de
  modèle.
- Noter la raison de chaque rejet en une ligne ; trois
  rejets pour la même cause = problème d'entrée, pas de
  chance.
- Ne jamais monter un clip rejeté en espérant que la coupe
  le cache : les défauts de bouche se voient en boucle.

## Critères de sortie

- Clip accepté sur tous les points ou rejeté avec cause
  écrite et changement unique pour le retake.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
