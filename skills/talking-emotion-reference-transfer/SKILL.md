---
name: talking-emotion-reference-transfer
description: >-
  Use when transferring emotion from a reference image, reference audio or performance into a talking character (Memo and HunyuanVideo-Avatar style emotion guidance) without losing identity. Not for general expression intensity or model selection. Real people only with documented consent.
---

# Talking Emotion Reference Transfer


## Sources d'émotion possibles

- Voix jouée : source principale, toujours prioritaire sur
  les autres références.
- Image de référence émotionnelle : expression cible figée,
  utile quand la voix est neutre.
- Audio de référence séparé : prosodie à transférer quand le
  texte final est dit par une autre voix consentante.
- Performance vidéo de conduite : expression complète, voir
  le skill conduite vidéo contre audio.

## Choisir la référence

- Même personnage ou visage proche : une référence très
  différente tire l'identité vers elle.
- Émotion lisible mais pas extrême : bouche fermée ou
  entrouverte, sourcils nets, regard clair.
- Lumière et cadrage proches de la photo maître pour éviter
  un transfert de style involontaire.
- Une référence par émotion récurrente de la série, archivée
  dans la fiche personnage.

## Protocole de transfert

1. Générer la réplique sans référence émotionnelle : c'est
  la base de comparaison.
2. Générer avec référence, mêmes audio, photo et réglages.
3. Comparer identité d'abord, émotion ensuite ; si
  l'identité bouge, baisser l'influence ou changer de
  référence.
4. Valider sur téléphone et noter la référence retenue par
  émotion.

## Conflits à éviter

- Voix triste + référence joyeuse : le visage hésite et
  l'uncanny monte.
- Référence chantée pour une réplique parlée : bouche trop
  ouverte en permanence.
- Référence d'une autre personne réelle sans son
  consentement pour cet usage.
- Changer de référence au milieu d'une même scène sans
  raison de jeu.

## QA spécifique

- Identité comparée à la photo maître, pas à la référence
  émotionnelle.
- Émotion reconnue en muet par un œil neuf, sans connaître
  la réplique.
- Transition d'entrée et de sortie d'émotion sans saut de
  visage.

## Pièges

- Croire que la référence corrige une voix plate : elle
  amplifie, elle ne joue pas à la place de la voix.
- Empiler référence image + audio + conduite sans test
  séparé de chaque couche.

## Critères de sortie

- Émotion transférée, identité intacte, référence archivée
  et réutilisable par émotion.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
