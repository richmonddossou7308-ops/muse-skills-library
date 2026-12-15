---
name: talking-failure-recovery-retake
description: >-
  Use when a talking-character generation fails repeatedly: diagnosing whether photo, audio, expression, framing or model is at fault and changing one variable per retake. Not for first-time generation or final QA sign-off. Real people only with documented consent.
---

# Talking Failure Recovery Retake


## Diagnostiquer avant de régénérer

- Bouche fausse mais visage stable : suspecter l'audio
  (bruit, musique, niveau, chevauchement).
- Identité qui dérive : suspecter photo source, durée du
  segment ou modèle inadapté au cadrage.
- Expression fausse : suspecter voix plate, émotion de
  référence contradictoire ou intensité trop haute.
- Mains cassées : suspecter cadrage trop large pour la photo
  ou geste trop rapide.
- Flicker : suspecter motifs fins, fond chargé, lumière dure
  ou upscale agressif de la photo.

## Un changement à la fois

- Retake 1 : corriger l'entrée la plus suspecte, garder tout
  le reste identique.
- Noter chaque essai : changement, résultat, décision ; sans
  journal, on tourne en rond.
- Trois échecs pour la même cause après correction d'entrée
  = changer de modèle ou de cadrage, pas un quatrième tirage
  identique.
- Garder le meilleur essai même rejeté : il sert de
  comparaison et parfois de plan de secours recadré.

## Échelles de repli

- Resserrer le cadrage (corps entier vers demi-corps, demi-
  corps vers tête-épaules).
- Scinder la réplique en segments plus courts avec
  changement d'angle.
- Passer du plan multi-visages au champ-contrechamp.
- Changer de famille : audio-driven vers conduite vidéo plus
  synchro, ou l'inverse selon le défaut.
- En dernier recours, plan d'écoute ou carton de transition
  pendant la réplique difficile, en le signalant
  honnêtement.

## Coût et temps

- Fixer un budget d'essais par réplique avant de commencer,
  surtout en API payante ou GPU loué.
- Tester les corrections sur un extrait de 5 secondes avant
  de régénérer l'épisode.
- Ne pas payer un modèle supérieur pour corriger un défaut
  d'entrée gratuite à corriger.

## Pièges

- Changer photo, audio et réglages en même temps :
  impossible de savoir ce qui a marché.
- Accepter un défaut de bouche parce que le reste est beau.
- Cacher un échec par un zoom ou un flou non signalé dans la
  livraison.

## Critères de sortie

- Cause identifiée, journal d'essais tenu, repli choisi si
  le budget d'essais est atteint.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
