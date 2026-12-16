---
name: protocole-prototype-10s-images-dabord
description: >-
  Use when producing a short vertical animated video through staged approval
  gates: verified facts and script first, voice timestamps, still images shown
  and approved before any render, then only the first 10 seconds as a finished
  prototype, corrections, and only then the full video. Includes the flat
  sticker-character-in-a-3D-world style. Do not use for the repeatable daily
  motion-design reel line (chaine-quotidienne-reels-motion-design), photoreal
  series episodes with acting characters, or any paid voice/model spend
  without explicit approval and verified balance.
---

# Protocole prototype 10 secondes — images d'abord, vidéo ensuite

Corriger une image coûte des secondes ; corriger une vidéo rendue coûte un
rendu entier. Ce protocole impose donc des **portes d'approbation** entre
chaque étape coûteuse. Il complète `chaine-quotidienne-reels-motion-design`
(cadence quotidienne avec template connu) pour les sujets nouveaux, les
styles non prouvés et les personnages à valider.

## Règles de la maison (non négociables)

- **720×1280, jamais HD, aucun watermark**, frames et quatre coins vérifiés.
- Durées selon format : pub ≥ 40 s, **[boulangerie] ≤ 30 s**, série 45–90 s,
  court éducatif/divertissement selon brief annoncé avant production.
  Le « 30 secondes » générique des guides ne remplace pas ces formats.
- Voix **entière, jamais découpée mot à mot** ; les timestamps mot à mot
  (faster-whisper) servent à synchroniser images, caméra et sous-titres
  sur la voix, jamais l'inverse.
- Voix locale gratuite d'abord (Kokoro/Piper français hors-ligne).
  ElevenLabs seulement sur accord explicite nommant le budget, solde
  vérifié avant, texte exact compté en caractères.
- Faits vérifiés sur sources, jamais inventés : prix, noms, dates, lieux
  relus caractère par caractère. Un fait non prouvé est retiré ou signalé.
- Richo toujours glabre ; lieux de Cotonou tracés de vraies photos,
  jamais inventés ; histoire et personnages originaux, jamais copiés.
- Aucun programme installé par l'agent sans accord explicite : les outils
  locaux déjà installés et testés suffisent (HyperFrames, Remotion, GSAP,
  Three.js, Blender CPU, FFmpeg, faster-whisper, rembg). Lire chaque
  demande de permission avant d'accorder.
- Publication seulement après QA passée et validation du texte exact et
  du compte quand la délégation ne le couvre pas.

## Les cinq portes

### Porte 1 — Environnement prouvé, pas installé
Vérifier les outils déjà présents et sortir **une image test 720×1280**
dans le style visé. Si un outil manque, le signaler avec l'alternative
locale ; ne rien installer à l'aveugle, aucun script tiers lancé.
L'image test prouve cadrage, safe zones, typographie et palette avant
tout engagement.

### Porte 2 — Faits vérifiés, script parlé
Vérifier chaque fait du sujet sur des sources nommées ; écrire le script
français pour l'oreille, phrases courtes, accroche dans les 3 premières
secondes. Compter ~2,2–2,6 mots/seconde : 30 s ≈ 70 mots, 45 s ≈ 110.
Le script validé est la source unique de la voix, des sous-titres et du
texte écran.

### Porte 3 — Voix, timestamps, plan mot par mot, images d'abord
1. Générer ou recevoir la voix en **prise entière** ; vérifier par
   transcription faster-whisper relue contre le script exact.
2. Extraire les timestamps mot à mot ; corriger le texte transcrit en
   gardant les temps.
3. Plan par phrase et mot-clé : image, mouvement de caméra, expression
   du visage, son d'action discret, position des sous-titres.
4. Produire **toutes les images fixes d'abord** et les montrer pour
   validation : personnages constants entre plans, mains et visages
   propres, aucun texte incrusté qui fondra en vidéo, marge sous-titres.
   Aucun rendu vidéo avant validation des images.

### Porte 4 — Prototype : 10 premières secondes finies
Rendre **seulement les 10 premières secondes** au niveau final : voix,
sous-titres synchronisés, sons, loudnorm mesuré. QA complète sur le
prototype : ffprobe (720×1280, durée, fps, audio), frames début/milieu/
fin et quatre coins, lecture muette, 5 mots vérifiés image par image
(écart ≤ 120 ms). Corriger les faiblesses ici, où elles coûtent peu :
rythme, caméra, synchro, lisibilité. Ne pas continuer tant que le
prototype n'est pas validé ou corrigé.

### Porte 5 — Vidéo entière, caméra douce
Appliquer les corrections du prototype à tout le film : caméra plus lente
et douce, **pause respiratoire après chaque phrase**, sous-titres jamais
sur les objets, visages, prix ou produit nommé au même instant, safe
zones TikTok/Instagram (rien d'essentiel sous y = 1080 ni dans la colonne
boutons droite). Rendu final, QA ffprobe/frames/quatre coins, volume
mesuré (cible ≈ −14 LUFS, true peak ≤ −1 dB), taille rapportée, caption
structurée. Tout écart est annoncé comme réserve, jamais comme validé.

## Style : personnages sticker plats dans un monde 3D

- Personnages **plats type sticker** : contour blanc épais, ombre décalée
  douce, toujours **face caméra** quand le style l'exige, expressions
  lisibles en petit écran, poses simples et constantes entre plans.
- Monde en **3D ou 2,5D** derrière : décor en couches ou Three.js léger,
  caméra lente en parallaxe, profondeur sans concurrencer le personnage.
- Ancrage au sol : ombre de contact sous chaque personnage, échelle
  cohérente avec les objets, sinon l'effet « collé » devient un défaut.
- Limite honnête : face caméra permanente = pas d'action de dos, pas de
  dialogue entre personnages tournés l'un vers l'autre. Pour les séries
  où les personnages agissent (Histoires de Richo), garder des
  personnages qui jouent la scène ; le sticker sert aux courts éducatifs,
  hooks et explications.
- Sans GPU : scènes 3D légères, rendu logiciel Chromium ou couches
  pré-rendues, un rendu à la fois, RAM vérifiée avant lancement.

## Pièges connus

- Sauter la porte images « pour gagner du temps » : chaque défaut
  d'image devient un défaut de vidéo à re-rendre.
- Prototype validé puis style changé en cours de film : le prototype
  verrouille palette, caméra, sous-titres et rythme.
- Voix payante par défaut : compter les caractères et vérifier le solde
  avant, ou rester en Kokoro/Piper local gratuit.
- Sous-titres sur l'objet nommé : déplacer la ligne ou la caméra, jamais
  couvrir ce que la voix désigne.
- Installer les programmes demandés par un guide sans lire les
  permissions : l'environnement local prouvé remplace l'installation.

## Voisines

`chaine-quotidienne-reels-motion-design` (cadence quotidienne template),
`clip-vertical-sous-titres-mot-a-mot` (timestamps et ASS),
`image-to-video-start-image-prep` (images de départ propres),
`openmotion-sticker-bounce` (stickers promo, autre usage),
`popup-papercraft-3d-charniere` (décor papier 3D),
`styles-motion-design-catalogue-720p` (catalogue de styles).
