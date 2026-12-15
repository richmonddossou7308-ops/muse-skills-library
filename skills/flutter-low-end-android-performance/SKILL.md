---
name: flutter-low-end-android-performance
description: >
  Use when a Flutter app janks, starts slowly, or is too large on entry-level Android phones (2-3 GB RAM, Mali GPUs, Tecno/Infinix/Itel). Covers profile-mode measurement, Impeller, list virtualization, image memory, split-per-abi and size analysis. Not for general widget design.
---

# Flutter sur Android entrée de gamme : fluidité et taille

## Le matériel réel d'abord
Au Bénin, la cible typique est un téléphone 2-4 Go de RAM, GPU Mali d'entrée
de gamme, écran 720p, stockage quasi plein. Un émulateur Pixel ne prouve rien.
Tester sur un vrai appareil bas de gamme ou, à défaut, limiter CPU/RAM et
activer « Ne pas conserver les activités » dans les options développeur.

## Mesurer avant d'optimiser
1. Toujours mesurer en mode profile : `flutter run --profile`. Le mode debug
   est 5-10x plus lent et fausse toutes les conclusions.
2. DevTools > Performance : viser < 16 ms par frame (60 fps) ; sur bas de
   gamme, 30 fps stables valent mieux que 60 fps avec des à-coups.
3. Repérer les frames « jank » : phase build longue = trop de widgets
   reconstruits ; phase raster longue = effets graphiques coûteux.
4. `flutter build apk --analyze-size` pour savoir ce qui pèse avant de couper.

## Réduire les reconstructions
- `const` partout où possible : les widgets const ne se reconstruisent pas.
- Découper les gros `build()` : un `setState` au sommet reconstruit tout l'arbre.
- `ListView.builder` obligatoire pour les listes longues ; jamais de `Column`
  avec 200 enfants ni de `shrinkWrap: true` dans un scroll imbriqué.
- `RepaintBoundary` autour des zones qui s'animent seules (compteur, lecteur).
- Éviter `Opacity` animée sur de grandes surfaces : préférer `FadeTransition`
  ou animer la couleur ; l'opacité force un calque hors écran.

## Effets graphiques coûteux sur Mali
- `BackdropFilter` (flou verre) : très cher, le réserver à de petites surfaces
  ou le supprimer sur bas de gamme via un flag de qualité.
- Ombres floues multiples, `ClipRRect` sur de grandes images défilantes :
  rasteriser une fois, ou utiliser des coins pré-dessinés.
- Impeller est le moteur par défaut sur Android récent ; vérifier qu'aucun
  shader de compilation ne cause de saccades au premier affichage des écrans.

## Images : le premier poste mémoire
- Décoder à la taille d'affichage : `cacheWidth`/`cacheHeight` sur
  `Image.network`, sinon une photo 4000px occupe ~48 Mo de RAM décodée.
- Servir des vignettes WebP dimensionnées côté serveur (voir skill
  low-bandwidth-data-budget-design) plutôt que l'original.
- `ResizeImage` pour les assets locaux trop grands ; compresser les PNG,
  préférer WebP pour les photos, SVG/vectoriel pour les icônes.

## Taille de l'application
1. Publier en App Bundle (AAB) : Google Play ne livre que l'ABI et la densité
   de l'appareil, gain typique 30-50 % vs APK universel.
2. Hors Play Store (partage APK direct) : `--split-per-abi` et ne distribuer
   que `arm64-v8a` + `armeabi-v7a` selon le parc visé.
3. Activer R8/minification et `--obfuscate --split-debug-info` en release.
4. Deferred components pour les gros modules rarement ouverts (rapport PDF,
   scanner) : téléchargés à la demande, pas à l'installation.
5. Chasser les assets morts et les polices complètes : sous-ensemble de police
   (latin + accents français) au lieu de la famille entière.

## Démarrage
- Différer tout ce qui n'est pas le premier écran : analytics, préchargements,
  initialisations lourdes après le premier frame (`addPostFrameCallback`).
- Écran de démarrage natif léger ; ne pas bloquer `runApp` sur le réseau.
- Mesurer le temps jusqu'au premier frame utile sur l'appareil le plus lent.

## Critères de validation
- Défilement de la liste principale sans saccade visible sur l'appareil cible.
- Taille de téléchargement Play affichée et assumée (viser < 30 Mo si possible).
- Aucun crash OOM après navigation aller-retour sur les écrans images.
- Démarrage à froid acceptable mesuré, pas estimé.
