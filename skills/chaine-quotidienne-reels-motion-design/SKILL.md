---
name: chaine-quotidienne-reels-motion-design
description: >-
  Use when [nom] wants a repeatable daily production line for vertical
  motion-design reels from one idea: script, local French voice, HTML/CSS/GSAP
  scenes, synchronized subtitles, 720x1280 render, QA and caption, using the
  already-installed local tools (HyperFrames, Remotion, GSAP, FFmpeg,
  Piper/Kokoro, faster-whisper). Do not use for photorealistic image-to-video
  series episodes, client ads with exact product photos as the hero, or any
  paid voice/model credit spend without explicit approval.
---

# Chaîne quotidienne de reels motion design — idée → reel publié

Le secret des pages qui publient un reel motion graphics par jour n'est pas
un logiciel : c'est une **chaîne déterministe** où le scénario, la voix, les
scènes et les sous-titres sont des fichiers versionnés, rendus par code.
Ici, l'équivalent du trio « Claude Desktop + Node.js + FFmpeg + ElevenLabs »
existe déjà sans compte ni crédit : Muse écrit la composition,
HyperFrames 0.10.39 (Apache-2.0) ou Remotion 4.0.549 rendent en local,
GSAP 3.15.1 anime, FFmpeg 8.1.2 encode et mesure, Piper/Kokoro parlent
français hors-ligne. ElevenLabs reste une option payante en crédits, jamais
le défaut.

## Contrat de sortie (règles de la maison, non négociables)

- **720×1280, 30 fps, H.264 + AAC, aucun watermark**, jamais de 1080p.
- Durées : pub ≥ 40 s, **[boulangerie] ≤ 30 s**, série 45–90 s, reel quotidien
  libre selon le brief mais annoncé avant production.
- Voix féminine naturelle, **prise entière jamais découpée mot à mot** :
  on synchronise les images et sous-titres sur la voix, pas l'inverse.
- Motion design riche, glassmorphism blanc léger, texte contenu sans
  débordement, lisible en muet, safe zones TikTok/Instagram respectées.
- Un son discret par action visible, sans whoosh excessif ; niveau final
  mesuré (cible ≈ −14 LUFS, true peak ≤ −1 dB), jamais deviné.
- Aucun prix, contact, date ou promesse inventés ; produits et lieux réels
  depuis des photos réelles quand le brief parle d'un produit réel.
- Aucun crédit dépensé (ElevenLabs, modèle hébergé) sans accord explicite
  nommant le service et le budget, solde vérifié avant.

## La chaîne, étape par étape

### 1. Idée → brief verrouillé (2 minutes, pas plus)
Une phrase d'accroche (≤ 8 mots, dite dans les 3 premières secondes), une
idée par scène, un appel à l'action. Écrire le brief dans le dossier du
reel : sujet, durée cible, texte exact à l'écran, assets réels, voix.
Si le brief contient un prix ou un nom propre, le relire caractère par
caractère depuis la source validée.

### 2. Script parlé
Écrire pour l'oreille : phrases courtes, chiffres en forme parlée si le
moteur TTS les lit mal, ponctuation = respiration. Compter environ
2,2–2,6 mots/seconde en français posé ; un reel de 45 s ≈ 105–115 mots.
Le script est la source unique : voix, sous-titres et texte écran en
dérivent, jamais trois versions divergentes.

### 3. Voix locale d'abord
- **Piper** `fr_FR-siwis-medium` (féminine, hors-ligne, ~5 s de calcul pour
  4 s d'audio) : brouillons et cadence quotidienne.
  `echo "texte" | ~/workspace/tools/venv-audio/bin/piper -m ~/workspace/tools/audio-voix/models/fr_FR-siwis-medium.onnx -f voix.wav`
- **Kokoro** `ff_siwis` (Apache-2.0, plus naturel, ~14 s CPU pour 4 s) :
  version finale quand la voix porte le reel.
- **ElevenLabs** seulement sur accord explicite + solde vérifié ; ne jamais
  re-enregistrer une voix validée sans accord. Clonage : consentement écrit.
- Vérifier la prise par ré-écoute ou transcription faster-whisper relue
  contre le script exact ; un mot avalé = régénérer la phrase, pas bricoler.

### 4. Timestamps réels
Transcrire la voix avec faster-whisper `word_timestamps=True`
(`~/workspace/tools/bin/transcribe-media voix.wav fr small`, modèle small
int8 hors-ligne). Corriger le texte transcrit contre le script validé en
gardant les timestamps. Ces temps pilotent scènes et sous-titres.

### 5. Scènes HTML/CSS/GSAP déterministes
- Composition HyperFrames : timeline GSAP **en pause**, enregistrée sur
  `window.__timelines`, aucun `Date.now()`, aucun hasard non seedé, aucune
  requête réseau. Chaque élément temporel porte `data-start` + durée.
- Une scène par idée, entrée calée sur le début de la phrase parlée,
  texte écran = mots-clés (≤ 3–5 mots) ou sous-titre complet selon le format.
- Glassmorphism : cartes blanches translucides, bordure fine, ombre douce,
  un seul accent couleur, typographie OFL locale (Inter/Montserrat/Poppins).
- Alternative Remotion quand la composition vit déjà en composants React
  (gratuit individuel / ≤ 3 employés ; au-delà, licence entreprise).
- La source éditable (HTML/CSS/JS + assets + script + voix) est livrée avec
  le MP4 : une correction se fait dans le code, jamais en ré-enregistrant.

### 6. Sous-titres synchronisés
Lignes de 3–6 mots, max 2 lignes, affichage ≥ 0,7 s, avance 80–120 ms,
base vers y = 900–980 px, rien d'essentiel sous y = 1080 ni dans la
colonne boutons droite. Mot actif surligné si le format l'exige
(voir `clip-vertical-sous-titres-mot-a-mot`). Ne jamais couvrir un visage,
un prix ou le produit nommé au même instant.

### 7. Sons d'action et mix
Un pop/clic discret synthétisé ou libre de droits par apparition majeure,
placé sur le timestamp de l'action, jamais en boucle décorative. Voix
devant, musique éventuelle duckée dessous. Normalisation loudnorm mesurée,
contrôle true peak après, pas avant.

### 8. Rendu
HyperFrames local (env complet dans
`~/workspace/tools/design-motion/js/README.md` : TMPDIR hors /tmp,
télémétrie off, Chrome Remotion réutilisé), ou Remotion
`npx remotion render ... --codec=h264 --crf=20 --concurrency=2`.
Limites mesurées sur cette machine (4 cœurs partagés, 7,8 Gio, sans GPU) :
HyperFrames ≈ 1,4 s/frame (2 s de vidéo = 1 min 39), Remotion ≈ 85 s pour
3 s à chaud. Un reel de 45 s = de l'ordre de 20–30 min de rendu navigateur :
planifier la cadence quotidienne en conséquence, rendre en arrière-plan,
ne jamais promettre « instantané ». Vérifier la RAM disponible avant de
lancer un rendu pendant d'autres chantiers ; si elle est basse, différer
et le dire avec la mesure.

### 9. QA avant de dire « prêt »
- `ffprobe` : 720×1280, durée exacte, 30 fps, piste audio présente.
- Frames extraites début/milieu/fin + **quatre coins** : aucun watermark,
  aucun texte débordant, aucun élément coupé par les safe zones.
- Lecture muette : l'histoire se comprend sans le son.
- Synchro : 5 mots vérifiés image par image, écart ≤ 120 ms.
- Volume mesuré, pas d'écrêtage ; taille de fichier rapportée.
- Tout écart est annoncé comme réserve, jamais présenté comme validé.

### 10. Caption et publication
Caption structurée : accroche, révélation, question à l'audience,
hashtags sobres. Publier seulement la version QA-passée, sur le compte et
avec le texte exact validés quand la délégation ne couvre pas le compte
([boulangerie] : jamais sans accord explicite nommant les comptes).
Journaliser date, fichier, lien public vérifié après publication.

## Cadence quotidienne réaliste
Idée + script 10 min, voix + timestamps 5 min, composition 20–40 min
(template réutilisé : 10 min), rendu 20–30 min en arrière-plan, QA 5 min.
Le template est le vrai accélérateur : même grille, mêmes animations,
seuls texte, couleurs d'accent et assets changent. Sans template, chaque
reel repart de zéro et la cadence s'effondre au bout de trois jours.

## Pièges connus
- « Tu donnes seulement l'idée » est faux : brief, relecture du script,
  QA frames et caption restent humains ; l'automatisation déplace le
  travail, elle ne le supprime pas.
- Voix IA commerciale : vérifier les droits du plan avant de vendre avec ;
  une voix locale Piper/Kokoro évite le sujet, une voix clonée exige un
  consentement documenté.
- Rendu navigateur lent + RAM partagée : compositions courtes, un rendu à
  la fois, `concurrency` bas.
- Ne jamais découper la voix pour « faire rentrer » une scène : raccourcir
  le script ou allonger la scène.

## Voisines
`open-design-motion-720p` (routage OpenDesign/HyperFrames),
`motion-design-extreme-outils-locaux` (outils installés et commandes),
`clip-vertical-sous-titres-mot-a-mot` (sous-titres ASS),
`piper-tts-local` / `kokoro-tts` (voix), `hyperframes-*` (framework),
`remotion-*` (React). Cette skill orchestre ; elle ne remplace aucune.
