---
name: relecture-qc-video-lecteur-image-par-image
description: "Use when a human must re-watch a finished or near-finished video interactively in a desktop player (mpv, VLC, Celluloid, Haruna, or a young libmpv frontend such as Samovar Lite) for quality control: frame stepping around cuts, subtitle legibility and sync, A-B loops on suspect passages, screenshots with timecodes, resume points. Not for automated render QA (see video-qa), not for contact-sheet extraction (see montage-qa-frames-controle-final and ai-video-qc-frames-contact-sheet), and not for choosing a generation model."
---

# Relecture QC vidéo dans un lecteur, image par image

## Principe
Les mesures automatiques (ffprobe, loudnorm, planche contact) prouvent les
chiffres ; la relecture interactive prouve ce qu'un spectateur voit et entend :
raccord qui saute, bouche floue une demi-seconde, sous-titre illisible sur fond
clair, produit nommé avant d'apparaître. Les deux se complètent, aucun ne
remplace l'autre. Une vidéo n'est « vérifiée » qu'après les deux passes.

## Quand activer / ne pas activer
Activer quand : relecture avant envoi ou publication, doute sur un raccord,
une synchro voix/image, un sous-titre, un flash d'une frame, un visage qui
dérive entre deux plans.
Ne pas activer pour : les mesures techniques seules (video-qa), l'extraction
de frames en planche (montage-qa-frames-controle-final), ou le choix d'un
lecteur à installer sans vérification préalable de licence et de maturité.

## Choisir le lecteur
- **mpv** : référence technique, raccourcis image par image natifs, captures,
  sous-titres ASS/SRT excellents, scriptable. Interface minimale assumée.
- **VLC** : le plus répandu, tout format, image par image présent mais moins
  fluide, captures et sous-titres corrects. Bon choix sur le PC de l'utilisateur.
- **Celluloid / Haruna** : frontends mpv établis, interface graphique propre,
  même moteur de lecture que mpv.
- **Frontend jeune type Samovar Lite** (libmpv + Qt, ergonomie PotPlayer,
  raccourcis riches, reprise par fichier) : confort réel si l'utilisateur vient
  de PotPlayer, mais projet jeune = installation depuis les sources ou wheel,
  script d'installation à relire avant exécution, aucune signature à supposer.
  Le moteur reste libmpv : la qualité de lecture ne dépasse pas mpv, seul le
  confort d'interface change.
- Ici, dans l'environnement Muse : ffmpeg/ffprobe présents, mpv/VLC absents
  du PATH au 15 déc 2026. La relecture interactive se fait donc sur la machine
  de l'utilisateur ; côté Muse, extraction de frames et mesures.

## Déroulé de relecture
1. **Mesures d'abord** : durée, résolution, fps, LUFS, noirs/silences
   (video-qa, montage-qa-frames-controle-final). Ne pas relire à l'œil ce
   qu'une mesure tranche.
2. **Lecture complète à vitesse normale, son ouvert**, sans pause : noter les
   timecodes suspects, ne pas corriger pendant cette passe. C'est la passe
   « spectateur ».
3. **Passe ciblée sur chaque timecode noté** : boucle A-B sur 2-3 secondes
   autour du raccord, puis image par image sur les 5 frames avant et après la
   coupe. Chercher flash, frame dupliquée, fond qui change, bouche, mains,
   texte qui déborde, filigrane ou étoile d'outil en coin.
4. **Sous-titres** : relire chaque carton à vitesse normale (lisible en une
   fois ?), vérifier synchro début/fin, contraste sur fond clair, safe zones
   TikTok/Instagram, orthographe des noms et prix contre la source.
5. **Captures horodatées** des défauts : capture avec sous-titres pour prouver
   le rendu spectateur, capture sans sous-titres pour le défaut image seul.
   Nommer `qc-MMSS-description.png` pour retrouver le passage.
6. **Taille téléphone** : réduire la fenêtre à environ 390 px de large ou
   regarder sur le téléphone ; un texte lisible en plein écran peut être
   illisible en vertical mobile.
7. **Verdict écrit** : livrable, ou liste de corrections avec timecodes.
   Jamais « vérifié » sans la liste de ce qui a été regardé.

## Raccourcis utiles (à confirmer dans le lecteur utilisé)
- mpv : espace pause, flèches avance/retour, `.` frame suivante, `,` frame
  précédente, `s` capture, `S` capture sans sous-titres, `[` `]` vitesse.
- Samovar Lite (documenté README v1.0.0) : F/D frame suivante/précédente,
  `[` `]` `\` boucle A-B, Ctrl+E capture fichier, Ctrl+C capture presse-papiers,
  `,` `.` synchro sous-titres, reprise automatique par fichier.
- VLC : espace pause, `e` frame suivante, Shift+S capture.
Toujours vérifier la touche dans l'aide du lecteur avant de la promettre :
les frontends remappent librement.

## Pièges
- Relire seulement les frames extraites : les déformations entre frames et les
  flashes d'une frame échappent aux planches contact.
- Relecture muette : la synchro voix/produit et les bégaiements ne se voient pas.
- Accélération matérielle qui dégrade : si un défaut n'apparaît qu'en lecture
  (bandes, couleurs), comparer avec décodage logiciel avant d'accuser le fichier.
- Fichier média d'origine inconnue dans un lecteur jeune : les décodeurs
  FFmpeg/libmpv sont la surface d'attaque ; garder le lecteur et libmpv à jour,
  ne pas ouvrir de fichier suspect avec un frontend non maintenu.
- Confondre confort d'interface et qualité : un frontend PotPlayer-like ne
  rend ni l'image ni les sous-titres meilleurs que mpv, il rend la relecture
  plus rapide pour qui connaît ces raccourcis.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais HD sans demande explicite.
- Aucun filigrane livré, y compris petite étoile d'outil en coin : recadrer,
  régénérer et le signaler.
- Voix off gardée entière, jamais découpée mot à mot ; synchro vérifiée à l'oreille.
- Aucun paiement, compte ou installation sans accord explicite ; un lecteur
  tiers jeune se vérifie (licence, maturité, script d'installation relu)
  avant tout geste sur la machine de l'utilisateur.
- Verdict honnête : dire ce qui a été regardé, ce qui reste non vérifié.
