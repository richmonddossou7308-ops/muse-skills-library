---
name: davinci-fusion-motion-design
description: "Motion design nodal dans la page Fusion de DaVinci Resolve (édition gratuite incluse) comme alternative à After Effects : titres animés Text+, cartes glassmorphism, lower thirds, logos, tracking planaire, keying Delta Keyer, particules et 3D Fusion, synchronisés à une voix off. Use when l'utilisateur veut un titre animé, un habillage, un effet type After Effects ou du compositing nodal dans Resolve/Fusion. Not for le pilotage Python de Resolve Studio (voir davinci-resolve), ni pour un rendu sur la machine Muse sans GPU (voir davinci-resolve-gratuit-linux-720p et les voies Natron/Remotion), ni pour Fusion Studio autonome payant sans accord."
---

# DaVinci Fusion — motion design nodal (alternative After Effects)

## Vérité de base (vérifiée sur sources officielles Blackmagic, déc. 2026)

- La page **Fusion est incluse dans l'édition gratuite** de DaVinci Resolve,
  au même titre que Cut, Edit, Color, Fairlight et Deliver (page Photo
  ajoutée en version 21). Ce n'est pas un essai : pas de limite de temps.
- Fusion est un **compositing nodal** : un arbre de nœuds (générateurs,
  transforms, masques, merges, effets) au lieu des calques d'After Effects.
  Blackmagic le présente pour les effets visuels et le motion graphics,
  avec des centaines d'outils 2D et 3D, un espace 3D réel, le tracking
  planaire et le Delta Keyer (fond vert/bleu).
- **Résolution gratuite** : mastering et sortie limités à l'Ultra HD
  3840×2160 et 60 i/s maximum ; les médias sources plus grands s'ouvrent,
  la timeline et l'export restent plafonnés. Studio monte à 32K / 120 i/s.
  Pour un livrable 720p (1280×720 ou 720×1280), le gratuit suffit largement.
- **Filigrane** : aucun filigrane général sur les exports gratuits.
  Piège unique : appliquer un effet **Studio uniquement** (certains
  Resolve FX, réduction de bruit temporelle/spatiale, motion blur,
  Magic Mask et autres outils IA Neural Engine, tracker de caméra Fusion,
  Cryptomatte, voix isolée…) dans l'édition gratuite fait apparaître un
  filigrane « Studio » à l'export. Si un filigrane apparaît, chercher
  l'effet Studio caché sur la timeline et le retirer, ne pas réexporter
  par-dessus.
- **Scripting Python externe : Studio uniquement** depuis la 21.1
  (Blackmagic l'a déplacé hors du gratuit). Ne jamais promettre
  d'automatisation Python de Resolve gratuit ; le pilotage scripté relève
  de la skill `davinci-resolve` (Studio, vérifiée sur macOS).
- **Machine Muse (4 cœurs partagés, 7,8 Go RAM, aucun GPU)** : Resolve
  n'y est **pas installé et ne doit pas y être promis**. Exigences
  officielles Linux (readme 21.2.1, 30 nov. 2026) : Rocky Linux 8.6,
  32 Go de RAM, GPU discret ≥ 4 Go VRAM OpenCL 1.2 ou CUDA 12.8.
  Sur Muse, les équivalents nodaux/motion déjà installés et testés sont
  Natron 2.5.0 (nodal headless), Blender 4.5.17 (Cycles CPU), Remotion et
  HyperFrames. Cette skill sert sur un **PC adapté de l'utilisateur**
  (voir `davinci-resolve-gratuit-linux-720p` pour la config), ou à
  préparer un arbre de nœuds et des réglages à appliquer là-bas.

## Équivalences After Effects → Fusion

| Besoin After Effects | Équivalent Fusion (gratuit) |
|---|---|
| Composition | Composition Fusion sur un clip (page Fusion) ou Fusion Clip |
| Calque texte animé | Nœud **Text+** (animation par caractère/mot, write-on) |
| Précomposition | Fusion Clip / Compound Clip, ou groupe de nœuds |
| Masque / forme | Masques spline (Polygon, BSpline), Rectangle/Ellipse |
| Fond uni / dégradé | **Background** (uni, dégradé), Fast Noise pour textures |
| Fusion de calques | **Merge** (avant-plan sur arrière-plan, modes de fusion) |
| Position/échelle/rotation | **Transform** (ou les réglages du Merge) |
| Flou, glow | Blur, Glow — vérifier qu'ils ne sont pas marqués Studio |
| Keylight (fond vert) | **Delta Keyer** |
| Suivi Mocha / tracking | Planar Tracker (gratuit) ; Camera Tracker = Studio |
| Particules | Outils pEmitter/pRender (particules Fusion) |
| Caméra 3D / calques 3D | Espace 3D Fusion : Camera3D, ImagePlane3D, Renderer3D |
| Expressions | Expressions Fusion sur les paramètres (nœud.curseur) |
| Rendu file d'attente | Page Deliver (ou Render In Place depuis Edit) |

Différence mentale clé : dans Fusion on **branche** les nœuds de gauche à
droite, le MediaOut est la sortie. Un même nœud peut alimenter plusieurs
branches (masque réutilisé, version floutée + version nette) sans dupliquer
le calque, contrairement à After Effects.

## Recette 1 — Titre animé synchronisé à la voix (Text+)

1. Timeline Edit au format final (ex. 720×1280, 25 ou 30 i/s), voix off
   posée en premier sur la piste audio ; c'est elle qui donne les temps.
2. Poser des **marqueurs** sur les mots d'ancrage (début de chaque phrase
   ou produit nommé) en écoutant la forme d'onde Fairlight.
3. Créer un Fusion Clip de la durée du titre, page Fusion :
   `Background (transparent) → Merge ← Text+`, puis `Merge → MediaOut`.
   Sur fond vidéo : `MediaIn → Merge ← Text+`.
4. Text+ : police, taille contenue dans le cadre (jamais de débordement),
   onglet Shading pour contour/ombre, onglet Layout pour la position.
5. Animer : keyframes sur l'opacité/position du Transform, ou animation
   par mot dans Text+ (Follower) pour un effet mot à mot calé sur les
   marqueurs. Courbes dans le Spline Editor : ease-out franc, pas de
   rebond mou sauf demande explicite.
6. Vérifier image par image aux marqueurs : le mot apparaît **quand** la
   voix le dit, pas avant. Rendre un aperçu, pas seulement la timeline.

## Recette 2 — Carte glassmorphism blanc (style maison)

1. Branche fond : MediaIn → Blur (fort) → Brightness/Contrast (éclaircir)
   → masque Rectangle arrondi en entrée de masque du Merge.
2. Branche carte : Background blanc semi-transparent (alpha ~0,75–0,9)
   avec le même masque Rectangle, légèrement décalé pour l'ombre portée
   (Drop Shadow ou copie noire floutée décalée de quelques pixels).
3. Texte et icônes par-dessus via Merge successifs, tout **contenu dans**
   le rectangle : marge intérieure constante, aucun texte ne dépasse.
4. Entrée de carte : Transform animé (montée + fondu 8–12 images),
   sortie symétrique. Un son discret par action si la bande-son le prévoit,
   jamais de whoosh excessif.

## Recette 3 — Lower third / bandeau produit

- Background en bande + masque Rectangle, Text+ nom + Text+ prix/détail,
  Merge en chaîne, entrée par glissement latéral masqué (le masque reste
  fixe, le contenu glisse dedans) pour un effet propre type broadcast.
- Garder les zones sûres : en 720×1280, laisser le bas libre pour les
  sous-titres et l'interface des réseaux sociaux.

## Recette 4 — Keying et tracking (gratuit)

- Fond vert : Delta Keyer, régler le spill, adoucir les bords (erode/dilate
  léger), puis Merge sur le fond. Vérifier les cheveux et les mains.
- Écran de téléphone / panneau à remplacer : Planar Tracker sur la surface,
  brancher le contenu via Corner Pin, vérifier les coins image par image.
- Le **Camera Tracker 3D est Studio** : ne pas le promettre en gratuit ;
  proposer le tracking planaire ou un plan fixe.

## Limites honnêtes du gratuit à annoncer avant de commencer

- Sortie UHD 3840×2160 / 60 i/s max (sans objet en 720p).
- Un seul GPU de traitement sur Windows/Linux ; multi-GPU = Studio.
- Outils IA Neural Engine, réduction de bruit, motion blur, certains
  Resolve FX, HDR Dolby Vision/HDR10+, audio immersif : Studio.
- Sur Linux gratuit : **pas de décodage/encodage H.264/H.265** et pas
  d'AAC (licences codecs) — transcoder en DNxHR + PCM avant import et
  encoder le MP4 final avec ffmpeg. Détail dans
  `davinci-resolve-gratuit-linux-720p`.
- Fusion demande de la RAM : Blackmagic exige 32 Go sous Linux, et
  32 Go « quand on utilise Fusion » sous Windows. Un PC à 16 Go sous
  Windows peut dépanner en 720p avec des comps légères, sans garantie.

## Contrôle qualité avant livraison

1. Export test court, regardé en entier : aucun filigrane, aucun texte
   débordant, aucun fond parasite au démarrage des clips.
2. Synchro voix vérifiée aux marqueurs, mot par mot sur les titres clés.
3. Résolution, cadence, durée et taille de fichier mesurées (ffprobe),
   pas supposées. Cible maison : 720p, audio nivelé fort et propre.
4. Si un effet Studio a été touché par erreur : le retirer et réexporter,
   puis revérifier l'absence de filigrane sur l'export final.
