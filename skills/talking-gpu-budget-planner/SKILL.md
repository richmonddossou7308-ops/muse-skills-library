---
name: talking-gpu-budget-planner
description: >-
  Use when planning GPU, time and cost for talking-character production: VRAM classes, segment counts, test budgets and when to rent or use an API instead of local generation. Not for model artistic choice or licence checks. Real people only with documented consent.
---

# Talking GPU Budget Planner


## Classes de matériel connues, à revérifier

- EchoMimicV3-Flash : environ 12 Go de VRAM documentés,
  jusqu'à 768x768 — classe GPU grand public haut de gamme.
- HunyuanVideo-Avatar : 24 Go minimum officiel, 96 Go
  recommandé ; des variantes optimisées rapportent environ
  10 Go avec perte possible.
- InfiniteTalk et MultiTalk reposent sur Wan2.1 14B :
  lourds, modes basse VRAM et quantification existent selon
  le dépôt, temps long à prévoir.
- Hallo2 : les auteurs ont utilisé une A100, pas de minimum
  public clair — ne pas promettre un petit GPU.
- LivePortrait : léger et rapide en conduite vidéo, mais il
  ne fait pas la synchro audio seul.

## Estimer la charge

- Compter les segments, pas les minutes : chaque réplique
  est une génération plus son QA.
- Ajouter les retakes : prévoir au moins un essai
  supplémentaire par réplique importante dans le planning.
- Tester le temps réel sur un segment de 5 secondes sur la
  machine cible, puis extrapoler avec prudence.
- La VRAM pic compte plus que la moyenne : un dépassement en
  fin de segment perd tout le rendu.

## Local, location ou API

- Local : gratuit en marginal si la carte suffit, mais temps
  et électricité réels ; idéal pour séries récurrentes avec
  modèle verrouillé.
- Location GPU : payer seulement les sessions de génération
  groupées ; préparer photos et audios avant d'ouvrir la
  session.
- API hébergée : simplicité contre coût par seconde,
  conditions de filigrane et droits sur la sortie à vérifier
  avant.
- Ne jamais envoyer visage ou voix d'une personne réelle à
  un service sans consentement couvrant ce traitement.

## Optimiser sans dégrader

720p par défaut plutôt que plus haut : coût et flicker
  baissent, lisibilité mobile reste.
- Segments courts : un retake coûte un segment, pas
  l'épisode.
- Grouper les générations par personnage et réglages pour
  éviter les rechargements de modèle.
- Archiver les clips acceptés : ne jamais régénérer un plan
  validé pour un remontage.

## Pièges

- Choisir un modèle 14B pour un plan tête-épaules qu'un
  modèle léger réussit.
- Budgéter zéro retake.
- Confondre temps de génération annoncé et temps total avec
  QA et montage.

## Critères de sortie

- Machine ou service choisi avec VRAM et temps mesurés sur
  extrait, budget de retakes inclus.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
