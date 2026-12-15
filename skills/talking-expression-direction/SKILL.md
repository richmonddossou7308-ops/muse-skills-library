---
name: talking-expression-direction
description: >-
  Use when directing expression and emotion for a talking character: intensity, gaze, head gesture and avoiding the uncanny, across audio-driven models like Memo, FantasyTalking or HunyuanVideo-Avatar. Not for model selection or photo preparation. Real people only with documented consent.
---

# Talking Expression Direction


## Diriger par l'audio d'abord

- L'expression suit l'énergie de la voix : une voix plate
  donne un visage plat, quel que soit le prompt.
- Enregistrer ou générer la voix avec l'émotion jouée
  (colère contenue, joie, tristesse) avant de toucher aux
  réglages du modèle.
- Une émotion par segment ; un segment qui passe du rire aux
  larmes doit être scindé.

## Intensité

- Commencer bas : expression modérée, puis monter par
  paliers sur le même extrait test.
- Sur-jeu = bouche trop ouverte, sourcils figés en haut,
  tête qui balance en métronome : signes d'uncanny à
  rejeter.
- Les modèles type Hedra sont connus pour des gestes de
  mains parfois trop dramatiques ; formuler la retenue
  explicitement quand un prompt de direction existe.
- Pour une série dramatique, la retenue lit mieux en
  vertical petit écran qu'une grimace large.

## Regard et tête

- Regard caméra pour adresse directe, regard légèrement
  décalé pour dialogue avec un personnage hors champ :
  choisir et garder la convention par scène.
- Clignements naturels : absence de clignement sur un long
  plan = rejet, clignement frénétique = rejet aussi.
- Mouvements de tête liés aux accents de la phrase, pas un
  balancement continu.
- Éviter les rotations extrêmes depuis une photo de face :
  le profil inventé casse l'identité.

## Émotion de référence

- Memo et HunyuanVideo-Avatar documentent un guidage
  émotionnel (mémoire/émotion, module d'émotion audio) :
  fournir une référence cohérente avec la réplique, pas une
  image extrême.
- Tester la même réplique avec et sans référence
  émotionnelle ; garder la version qui préserve l'identité.
- Ne pas mélanger référence joyeuse et voix triste sauf
  intention dramatique écrite.

## Méthode de réglage

1. Extrait test de 5 secondes, émotion cible écrite en une
  phrase.
2. Trois variantes d'intensité maximum, même
  graine/paramètres quand le modèle le permet.
3. Choisir à taille réelle de diffusion (téléphone), pas en
  plein écran zoomé.
4. Noter le réglage retenu dans la fiche personnage par
  émotion récurrente.

## Critères de sortie

- Émotion lisible sans grimace, regard stable, clignements
  présents, identité préservée sur l'extrait test.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
