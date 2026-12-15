---
name: talking-driving-video-vs-audio
description: >-
  Use when deciding between driving-video portrait animation (LivePortrait style) and audio-driven talking models, or combining both: expression transfer, lip retargeting and sync responsibilities. Not for running LivePortrait itself. Real people only with documented consent.
---

# Talking Driving Video Vs Audio


## Deux familles, deux promesses

- Audio-driven (Hallo, EchoMimic, InfiniteTalk,
  FantasyTalking, Memo, Sonic, OmniAvatar) : la voix crée
  bouche, expression et tête.
- Driving-video (LivePortrait) : une vidéo de conduite
  impose expression, pose et clignements à la photo ;
  l'audio n'est pas l'entrée.
- Confondre les deux produit le défaut classique : belle
  expression, bouche qui ne dit pas le texte.

## Quand choisir la conduite vidéo

- Reproduire une performance précise : mimique, regard,
  rythme de tête d'un acteur de référence consentant.
- Personnage stylisé ou animal où l'audio-driven échoue mais
  où une conduite humaine transfère bien l'expression.
- Contrôle fin des yeux et des lèvres via retargeting
  documenté de LivePortrait, quand la synchro exacte passe
  après l'expression.

## Quand choisir l'audio

- Dialogue avec synchro labiale comme critère principal,
  voix déjà enregistrée ou générée.
- Pas de vidéo de conduite propre : visage dégagé, lumière
  régulière, cadrage proche de la photo cible.
- Série récurrente : l'audio-driven segmenté est plus simple
  à industrialiser épisode après épisode.

## Combiner sans se mentir

- Conduite pour le haut du visage et la tête, puis passe de
  synchro labiale dédiée : vérifier que la seconde passe ne
  détruit pas l'expression.
- Tester la combinaison sur 5 secondes et comparer à
  l'audio-driven seul, mêmes critères QA.
- Documenter quelle étape est responsable de la bouche : en
  cas de défaut, on sait quoi régénérer.

## Pièges

- Vidéo de conduite avec lunettes, barbe ou coiffure très
  différentes de la cible : artefacts de transfert.
- Conduite trop expressive pour une réplique calme : sur-jeu
  importé.
- Oublier la licence des composants de détection dans la
  chaîne conduite.

## Critères de sortie

- Famille choisie selon le critère principal (synchro ou
  performance), responsabilité de la bouche écrite, test
  comparatif si combinaison.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
