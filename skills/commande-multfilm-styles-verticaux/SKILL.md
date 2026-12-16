---
name: commande-multfilm-styles-verticaux
description: >-
  Use when [nom] gives a short style command like "/multfilm Style: ...
  Sujet: ..." or asks for a short French educational or entertainment
  animated video in one of five styles: personnages bâtons, dessin animé 3D,
  cosmos, monde de cubes, noir et blanc linéaire. Routes each style to the
  already-installed local skills and tools, with 720x1280 output, 3-second
  hook, 5-second scenes, whole French voice track, synchronized on-screen
  text and frame QA. Do not use for Les Histoires de Richo drama episodes
  (photoreal image-to-video chain), client ads with exact product photos as
  hero, or any paid model/voice spend without explicit approval.
---

# Commande multfilm — 5 styles d'animation courte verticale

Une commande, un style, un sujet : `/multfilm Style: <style>. Sujet: <sujet>.`
Cette skill est un routeur de production, pas un générateur : elle choisit la
chaîne locale (skills de la bibliothèque et outils du poste) qui rend le style demandé, impose la structure
narrative courte et les règles durables de [nom], puis livre une vidéo
mesurée. Aucune commande tierce à installer, aucun compte, aucun paiement.

## Règles durables (non négociables)

- Sortie **720×1280** (720p vertical), jamais HD, **aucun watermark**.
- Durée cible 30–45 s : hook 0–3 s, scènes de **5 s** maximum chacune,
  révélation ou chute dans les 5 dernières secondes, question au public en fin.
- Voix française naturelle, **prise entière jamais découpée mot à mot** :
  on synchronise les images et le texte à l'écran sur la voix, pas l'inverse.
  Voix locale gratuite d'abord (Kokoro/Piper via leurs skills locales ;
  vérifier l'installation sur la machine avant usage) ; ElevenLabs
  seulement avec accord explicite (crédits bas).
- Texte à l'écran synchronisé avec ce qui est dit, zéro débordement mesuré,
  lisible en lecture muette, zone sûre verticale respectée.
- Richo toujours **glabre** s'il apparaît ; lieux de Cotonou tracés de vraies
  photos, jamais inventés ; [boulangerie] sans nom personnel, prix exacts en
  F CFA seulement si le sujet les exige et qu'ils sont confirmés.
- Faits vérifiés avant script : un sujet éducatif (« pourquoi… », « est-ce
  que… ») se source d'abord ; ne jamais inventer un chiffre ou une date.

## Les 5 styles et leur chaîne locale

### 1. Personnages bâtons
- Skills : `stick-figure`, `stick-figure-shorts`, `stickman-video-director`,
  `2d-character-sketch` (personnages et dialogues dessinés en code),
  `whiteboard-animation` si effet tableau.
- Chaîne : code 2D local (SVG/canvas) → Remotion ou HyperFrames + GSAP →
  FFmpeg. Rapide sur CPU, aucun modèle externe.
- Idéal : anecdotes historiques, explications « pourquoi », humour court.

### 2. Dessin animé 3D
- Skills : `cartoon-3d-short` (personnages 2D dans monde 3D three.js +
  Remotion, prouvé en vertical), `blender-film`, `code-3d-explainer`.
- Chaîne honnête : three.js/Remotion d'abord (rendu tenable) ; Blender Cycles
  CPU seulement pour inserts courts basse échantillonnage — mesuré ici à
  environ 1–3 min par frame 720p, Eevee impossible sans GPU. Une 3D complète
  fluide de 40 s en Blender est hors de portée locale ; le dire avant de
  promettre, et proposer l'alternative three.js ou image-to-video gratuit
  (Flow → Vids → LoreMotion, clips 5 s depuis image de base).
- Idéal : reconstitutions, objets techniques, mécanique automobile INSTI.

### 3. Cosmos
- Skills : `educational-animation-production`, `animation-styles`
  (styles code dont hologramme HUD, blueprint), `isometric-animation`,
  `manim` via les skills d'explainer pour les échelles et orbites chiffrées.
- Chaîne : code 2D/2,5D (SVG, canvas, GSAP) + échelles dessinées à la vraie
  proportion quand le sujet est quantitatif ; vérifier les distances/tailles
  sur source avant de dessiner.
- Idéal : échelles, comparaisons de taille, phénomènes, « et si… ».

### 4. Monde de cubes
- Skills : `cartoon-3d-short` (look voxel type Minecraft documenté),
  `isometric-animation` (blocs extrudés, construction couche par couche),
  `animation-styles` (brick toy).
- Chaîne : three.js/Remotion ou SVG isométrique ; construction étape par
  étape synchronisée à la voix, une couche ou un élément par scène de 5 s.
- Idéal : construire une maison, un atelier, un moteur pièce par pièce,
  tutoriels d'assemblage.

### 5. Noir et blanc linéaire
- Skills : `line-art-animation` (encre fine sur papier, personnages qui
  marchent et réagissent, export vidéo), `anidoodle`, `animation-styles`
  (one line, pencil sketch, whiteboard).
- Chaîne : SVG/TypeScript local → export frames → FFmpeg ; trait qui se
  dessine synchronisé à la narration.
- Idéal : habitudes, développement personnel, récits calmes, citations.

## Structure de production

1. **Vérifier le fait** du sujet (source fiable) et noter la réponse en une
   phrase : c'est la révélation de fin, jamais donnée dès le hook.
2. **Script** : hook question ou affirmation choc (0–3 s), 5–7 scènes de 5 s
   maximum, une idée par scène, révélation, question au public. Écrire le
   texte à l'écran de chaque scène en même temps que la voix.
3. **Voix** : enregistrer/synthétiser la prise entière, mesurer sa durée,
   caler les scènes dessus. Relire par faster-whisper pour prouver le texte.
4. **Rendu** par la chaîne du style, 720×1280, H.264, audio nivelé fort et
   propre, un son discret par action si motion design.
5. **QA avant livraison** : ffprobe (durée, résolution, fps, audio), planche
   de frames relue image par image (débordement, visages, barbe éventuelle,
   coins sans watermark), lecture muette compréhensible, lien direct
   téléchargeable. Ne jamais dire « vérifié » sans ces mesures.
6. **Publication** : seulement après validation du texte exact et du compte ;
   caption structurée avec hook, question et hashtags de la niche.

## Limites à dire franchement

- 3D Blender complète : lente sans GPU (voir style 2) ; three.js ou
  image-to-video gratuit sont les voies réalistes.
- HyperFrames rend environ 1,4 s/frame et Remotion environ 85 s pour 3 s
  de vidéo ici : compositions courtes, prévoir le temps, ne pas promettre
  l'instantané.
- Un style ne crée pas le sujet : sans fait vérifié ni hook fort, la vidéo
  ne performera pas, quel que soit le rendu.
