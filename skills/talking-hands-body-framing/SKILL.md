---
name: talking-hands-body-framing
description: >-
  Use when a talking character needs hands, gestures or half/full body instead of a head shot: framing choice, gesture restraint and hand artefact control. Not for head-only dialogue or dance generation. Real people only with documented consent.
---

# Talking Hands Body Framing


## Choisir le cadrage selon le geste

- Tête-épaules : pas de mains, risque minimal, dialogue et
  émotion au premier plan.
- Demi-corps : gestuelle possible, mains entrent et sortent
  du cadre — zone d'artefacts maximale.
- Corps entier : seulement si le modèle et la photo source
  sont prévus pour ; sinon les jambes inventées volent
  l'attention.
- EchoMimicV2/V3 et FantasyTalking visent le demi-corps et
  le geste ; InfiniteTalk et HunyuanVideo-Avatar visent plus
  large, avec le coût GPU correspondant.

## Photo source adaptée

- Photo demi-corps nette avec mains visibles et séparées du
  visage pour un plan gestuel.
- Éviter mains croisées complexes, doigts entrelacés, objets
  tenus fins (stylo, téléphone) au départ.
- Tenue unie, fond simple : les motifs et le fond chargé
  amplifient les déformations de bras.

## Diriger le geste

- Gestes lents et amples plutôt que rapides et petits ; les
  mains rapides deviennent des traînées.
- Un geste par réplique importante, calé sur le mot
  accentué.
- Retenue explicite dans la direction quand le modèle sur-
  joue des mains — défaut rapporté sur les modèles type
  Hedra.
- Si le geste échoue deux fois, resserrer le cadrage plutôt
  qu'insister : le dialogue prime.

## QA mains

- Compter les doigts quand la main est lisible ; main floue
  de passage acceptable, main déformée fixe rejetée.
- Pas de main qui fusionne avec menton, cou ou tenue ; pas
  de bras qui traverse le torse.
- Bijoux, montres et manches stables d'une image à l'autre.

## Pièges

- Partir d'une photo tête-épaules et demander des mains : le
  modèle invente bras et tenue.
- Gestuelle continue sans pause : personnage qui brasse
  l'air pendant une phrase triste.
- Cadrage large pour un petit écran vertical : visage trop
  petit pour lire l'émotion.

## Critères de sortie

- Cadrage justifié par le geste, mains QA passées ou hors
  cadre assumé, geste calé sur l'accent.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
