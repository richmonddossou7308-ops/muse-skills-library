---
name: talking-720p-pipeline-assembly
description: >-
  Use when running the full photo-to-talking-clip pipeline at 720p without watermark: segmentation, short image-to-video clips, assembly, optional subtitles and export checks. Not for choosing the model or designing the character. Real people only with documented consent.
---

# Talking 720p Pipeline Assembly


## Chaîne complète

1. Photo maître préparée et validée par un clip test.
2. Audio segmenté par réplique, niveaux homogènes, une
  intention par segment.
3. Génération segment par segment avec le modèle et les
  réglages verrouillés.
4. QA de chaque clip avant montage (lèvres, dents, yeux,
  mains, flicker, filigrane).
5. Assemblage dans l'ordre des segments, coupes sur les
  respirations et changements d'angle.
6. Sous-titres optionnels, mixage final, export et contrôle
  du fichier livré.

## Règles de format

720p par défaut (720x1280 en vertical) sauf demande
  contraire explicite ; pas de sur-résolution inutile qui
  alourdit sans gain.
- Clips courts assemblés pour les longs montages plutôt
  qu'un rendu unique : dérive et coût de retake restent
  maîtrisés.
- Aucun filigrane : vérifier coins et centre du cadre sur le
  fichier exporté, pas sur l'aperçu de l'outil.
- Même cadrage et même fond d'un segment à l'autre sauf
  changement de lieu scénarisé.

## Assemblage

- Caler chaque clip sur sa première syllabe visible ; garder
  la respiration de tête quand elle sert le jeu.
- Transitions simples : coupe franche ou carton de
  transition si le lieu change sans explication visuelle.
- Musique sous les voix seulement au mixage final, jamais
  dans l'audio envoyé au modèle.
- Vérifier la continuité aux coupes : identité, lumière,
  tenue, niveau audio.

## Sous-titres optionnels

- Sous-titres seulement si le format le demande ; certaines
  séries exigent zéro texte à l'écran — respecter la
  consigne du projet.
- Quand ils existent : synchronisés mot à mot sur la voix
  finale, zone sûre basse, jamais sur la bouche.
- Exporter aussi le fichier de sous-titres séparé quand la
  plateforme le permet.

## Export et livraison

- Contrôler durée, résolution, poids du fichier et
  lisibilité sur téléphone avant de déclarer terminé.
- Nommer le fichier avec épisode et version ; garder les
  segments acceptés pour un remontage sans régénération.
- Signaler honnêtement tout plan non généré en vraie vidéo
  (image animée, Ken Burns) au lieu de le présenter comme un
  clip modèle.

## Pièges

- Assembler avant QA : un défaut découvert au montage coûte
  tout le montage.
- Changer de résolution entre segments puis laisser
  l'exporteur étirer.
- Publier sans vérifier le filigrane sur le fichier final
  téléchargé.

## Critères de sortie

- Fichier 720p sans filigrane, segments QA passés, synchro
  vérifiée aux coupes, specs mesurées annoncées.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
