---
name: talking-model-router-photo-audio
description: >-
  Use when choosing between Hallo2/3, EchoMimicV2/V3, Sonic, InfiniteTalk, MultiTalk, HunyuanVideo-Avatar, FantasyTalking, OmniAvatar, Memo, LivePortrait or Wav2Lip for a photo-plus-audio talking character, by input type, framing, emotion, duration, GPU and licence. Not for running one named model (use that model's own skill) or generic avatar production. Real people only with documented consent.
---

# Talking Model Router Photo Audio


## Décision en 6 questions

1. Entrée : photo unique + audio, vidéo source à redoubler,
  ou vidéo de conduite (driving) sans audio ?
2. Cadrage : tête seule, tête-épaules, demi-corps avec
  mains, ou corps entier ?
3. Émotion : neutre, expressive guidée par la voix, ou
  émotion de référence séparée ?
4. Durée : réplique courte, clip long continu, ou dialogue
  multi-locuteurs ?
5. Matériel : VRAM réellement disponible et temps
  acceptable, pas la carte espérée.
6. Licence : usage commercial, territoire et licence des
  poids (pas seulement du code).

## Arbre de choix (faits publics à revérifier)

- - Photo + audio, tête-épaules, GPU modeste :
  EchoMimicV3-Flash est documenté jusqu'à 768x768 avec
  environ 12 Go de VRAM, Apache-2.0 code et poids selon les
  revues de dépôts de fin 2026.
- - Longue durée avec tête et corps, 480p ou 720p :
  InfiniteTalk (base Wan2.1 14B, Apache-2.0) vise le
  doublage long photo ou vidéo ; lourd, prévoir dérive
  couleur sur très long plan photo.
- - Dialogue entre plusieurs personnages : MultiTalk est
  conçu pour l'interaction multi-locuteurs ; HunyuanVideo-
  Avatar sépare l'audio par visage mais exige officiellement
  24 Go minimum (96 Go recommandé) et une licence
  communautaire Tencent restrictive.
- - Émotion expressive depuis image + audio : Memo (memory-
  guided, emotion-aware) et FantasyTalking (base Wan2.1,
  expressions et corps) sont des candidats à tester sur un
  extrait court avant engagement.
- - Portrait long haute résolution en anglais : Hallo2 prend
  photo carrée + WAV, visage à moins de 30 degrés de la
  caméra selon sa doc ; Hallo3 vise les scènes dynamiques
  (transformer vidéo).
- - Conduite par vidéo, pas par audio : LivePortrait anime
  depuis une vidéo de conduite, avec retargeting yeux/lèvres
  ; il ne résout pas seul la synchro à une voix.
- - Sonic (Tencent) : portrait piloté par l'audio complet ;
  sa doc publique renvoie l'usage commercial vers l'API
  Tencent Cloud — ne pas le traiter comme libre commercial
  sans preuve.
- - Wav2Lip : bouche seule, basse résolution faciale et non-
  commercial — dernier recours, pas un remplaçant
  Hedra/AKOOL.

## Protocole de test comparatif

- Choisir 2 candidats maximum par cas ; même photo préparée,
  même extrait audio de 5 à 10 secondes, même cadrage cible
  720p.
- Noter : synchro labiale, identité, dents/yeux, mains,
  flicker, temps de rendu, VRAM pic, filigrane éventuel.
- Éliminer d'abord sur licence et consentement, ensuite sur
  qualité ; un beau rendu non commercialisable est un échec
  si l'usage est commercial.
- Consigner le choix et la raison dans la fiche personnage
  pour ne pas re-débattre à chaque épisode.

## Pièges

- Confondre licence du code et licence des poids ou d'un
  détecteur de visage dépendant.
- Choisir un modèle corps entier pour un plan tête-épaules :
  plus de surface = plus d'artefacts mains/vêtements.
- Promettre temps réel sans mesurer sur la carte réelle ; la
  plupart des modèles diffusion ci-dessus sont hors-ligne.

## Critères de sortie

- Un modèle principal + un repli nommés, avec entrée,
  cadrage, durée max par clip, VRAM et statut licence
  écrits.
- Vérifier le README et la licence du dépôt officiel le jour
  de l'usage : versions, VRAM et droits changent. Aucun
  chiffre de ce skill ne remplace cette vérification.
