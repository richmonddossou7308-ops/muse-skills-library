---
name: talking-multi-speaker-dialogue-plan
description: >-
  Use when planning a dialogue scene with two or more talking characters: who speaks when, separate audio tracks, MultiTalk or HunyuanVideo-Avatar style multi-face handling, and reaction shots. Not for single-character clips or voice casting. Real people only with documented consent.
---

# Talking Multi Speaker Dialogue Plan


## Découper la scène

- Écrire la scène en tours de parole : locuteur, réplique,
  émotion, action, qui écoute.
- Une piste audio propre par locuteur ; ne jamais envoyer un
  mixage de deux voix à un modèle mono-locuteur.
- Prévoir les plans d'écoute : un personnage qui écoute en
  silence vend le dialogue autant que celui qui parle.

## Choix de mise en scène

- Plan unique multi-visages (MultiTalk est conçu pour le
  dialogue interactif ; HunyuanVideo-Avatar sépare l'audio
  par visage) : tester la confusion d'identité sur un
  extrait court.
- Champ-contrechamp en clips séparés : plus de contrôle,
  identité plus stable, montage classique ; souvent
  préférable en série verticale.
- Hybride : plan d'ensemble court pour situer, puis champs-
  contrechamps pour les répliques importantes.

## Synchro et chevauchements

- Éviter les chevauchements de voix sauf interruption
  scénarisée ; les modèles attribuent mal les bouches quand
  deux voix se croisent.
- Laisser une micro-respiration entre tours pour la coupe et
  la réaction.
- Vérifier que seul le locuteur bouge les lèvres ; un
  auditeur qui articule en silence = rejet.

## Cohérence

- Mêmes photos maîtres, fonds et lumière pour les deux
  personnages dans la même scène.
- Regards croisés cohérents : si A regarde à gauche, B
  regarde à droite dans le contrechamp.
- Tenues et positions stables entre le plan d'ensemble et
  les plans serrés.

## QA spécifique

- Attribution des bouches tour par tour, identité de chaque
  visage, regards, niveaux audio entre locuteurs.
- Réactions : hochement, sourire, surprise calés sur le mot
  qui les déclenche, pas en boucle.

## Pièges

- Deux personnages trop semblables dans le même cadre : le
  modèle mélange les identités.
- Réplique longue d'un seul tenant sans plan d'écoute :
  rythme mort.
- Changer d'angle à chaque réplique sans raison :
  désorientation.

## Critères de sortie

- Tours de parole écrits, pistes séparées, mise en scène
  testée sur extrait, bouches attribuées correctement.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
