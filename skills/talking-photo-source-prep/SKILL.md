---
name: talking-photo-source-prep
description: >-
  Use when preparing the single source photo for a Hedra/AKOOL-style talking character: framing, resolution, light, background, sharpness and artefact prevention before any generation. Not for choosing the model or editing the finished video. Real people only with documented consent.
---

# Talking Photo Source Prep


## Cadrage

- Tête-épaules par défaut pour dialogue : visage assez grand
  pour les lèvres, épaules visibles pour éviter la tête
  flottante.
- Laisser de l'espace au-dessus de la tête et sur les côtés
  pour les mouvements de tête générés ; un visage collé au
  bord casse dès le premier hochement.
- Visage de face ou trois-quarts léger ; Hallo2 documente
  une limite d'environ 30 degrés — au-delà, tester avant de
  promettre.
- Mains hors cadre si le modèle ne les gère pas ; si les
  mains comptent, partir d'une photo demi-corps nette, pas
  d'un recadrage agrandi.

## Résolution et netteté

- Partir de la plus grande image nette disponible, puis
  redimensionner proprement vers l'entrée attendue par le
  modèle (carrée pour Hallo2, par exemple).
- Refuser les photos floues, surexposées ou compressées en
  blocs : le modèle invente dents et yeux, et l'invention se
  voit.
- Pas d'upscale agressif avant génération : il crée une
  fausse netteté que l'animation fait scintiller.
- Vérifier à 200 % : iris, dents, bord des lèvres, cheveux
  sur le front, boucles d'oreilles.

## Lumière et fond

- Lumière douce frontale, pas de contre-jour dur ni d'ombre
  de casquette sur les yeux.
- Fond simple et stable ; un fond chargé ou un autre visage
  derrière perturbe la détection et la cohérence.
- Éviter lunettes de soleil, masque, micro devant la bouche,
  main sur le menton : tout ce qui occulte la bouche dégrade
  la synchro.
- Tenue à motifs fins ou rayures serrées = moiré et flicker
  ; préférer des tissus unis pour les plans parlants
  récurrents.

## Préparation concrète

1. Garder l'original intact, travailler sur une copie nommée
  avec personnage et date.
2. Recadrer au ratio cible (vertical 9:16 pour série courte,
  par exemple 720x1280 en sortie).
3. Corriger exposition et balance sans lisser la peau :
  garder texture et grains de beauté, ce sont des marqueurs
  d'identité.
4. Exporter en PNG ou JPEG qualité haute ; nommer le fichier
  maître et ne plus le modifier en cours de série.
5. Générer un clip test de 5 secondes avant de valider la
  photo pour un épisode entier.

## Rejets immédiats

- Bouche fermée pincée ou sourire figé dents serrées :
  l'animation part d'une expression déjà extrême.
- Photo de groupe recadrée avec un demi-visage voisin
  visible.
- Filigrane, texte ou logo sur le visage ou le fond proche.

## Critères de sortie

- Photo maître unique, cadrage et ratio notés, clip test
  accepté, consentement documenté si personne réelle.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
