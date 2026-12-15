# Eigenflow — Jeux style AAA avec Claude Code et Godot 4 : les 10 dépôts

Source : guide Eigenflow « Jeux AAA avec Claude Code : 10 dépôts GitHub et prompts » (Abyane Nabeebaccus, écrit et relu le 7 déc. 2026). Chiffres et licences relevés le 7 déc. 2026 — ils bougent chaque jour.

Utilise cette skill pour construire un petit prototype de jeu 3D qui a l'air d'un jeu de gros studio avec Godot 4 gratuit et dix dépôts open source, en demandant d'abord le plan à Claude Code avant d'installer quoi que ce soit.

## Le cadre

« Style AAA » veut dire ici un rendu et une physique de ce niveau, pas un jeu fini : viser un petit prototype (un coin de paysage, un personnage, quelques ennemis, un effet), pas un jeu de studio en un week-end. Aucun de ces dépôts ne fournit modèles 3D, animations de personnages ni sons — c'est le contenu qui pèsera le plus sur le rendu final.

Prérequis : Godot 4 (4.7.2 au 7 déc. 2026), gratuit, licence MIT ; Claude Code, lancé dans le dossier du projet Godot ; un projet 3D vide dans Godot.

## Les quatre dépôts déjà dans Godot 4 — rien à installer

- **Jolt Physics** (jrouwe, MIT, 12 822 ★) — physique corps rigides, utilisé par Horizon Forbidden West et Death Stranding 2. Moteur par défaut des nouveaux projets 3D depuis Godot 4.6. Choix manuel : Project Settings → Physics → 3D → Physics Engine → Jolt Physics.
- **Recast Navigation** (Zlib, 8 480 ★) — navmesh via NavigationRegion3D et NavigationAgent3D. Godot n'embarque que Recast, pas Detour : la foule DetourCrowd du reel n'y est pas.
- **meshoptimizer** (zeux, MIT, 9 185 ★) — LOD automatiques à l'import (glTF, .blend, Collada, FBX) ; gltfpack pour alléger un glTF en ligne de commande avant l'import. Utile pour alléger les modèles 3D de tes sites, pour qu'ils chargent vite sur téléphone.
- **FastNoiseLite** (Auburn, MIT, 3 582 ★) — bruit procédural (Perlin, OpenSimplex2, Voronoï…) ; classe FastNoiseLite intégrée à Godot. Générer une carte de hauteur et l'importer dans Terrain3D.

## Les trois addons à installer

- **Terrain3D** (TokisanGames, MIT, 5 051 ★, v1.1.0) — terrain sculptable, 32 textures, 64 m à 65,5 km, pas de surplomb. AssetLib ou zip de la release, puis activer le plugin. Sculpter et peindre se fait dans l'éditeur, à la main : Claude Code n'a pas de pinceau.
- **Voxel Tools** (Zylann, MIT, 4 233 ★) — terrain en volume creusable, tunnels, mondes façon Minecraft. GDExtension v1.7 (Godot 4.5+). Navigation expérimentale : garder la zone creusable petite.
- **Effekseer** (MIT, 2 384 ★) + plugin **EffekseerForGodot4** (123 ★, v1.80.5.1) — éditeur d'effets de particules, fichiers .efkefc joués par un nœud EffekseerEmitter. Effets de particules (confettis dorés, étincelles) réutilisables dans tes pubs.

## L'application à côté

- **Material Maker** (RodZill4, MIT, 6 405 ★, v1.8) — textures procédurales par nœuds (pierre, métal, bois, tissu), export PNG + .tres. Créer tes propres textures (tissu Kanvo, bois, métal) pour habiller des modèles 3D de tes produits sans acheter de textures. Prix itch.io/Steam non relevé par le guide — ne pas affirmer qu'il est gratuit partout.

## Les deux à ne pas brancher dans Godot

- **ozz-animation** (guillaumeblanc, MIT, 3 259 ★) — bibliothèque C++ d'animation de squelette. Godot a déjà AnimationPlayer et AnimationTree. Ne se branche pas dans Godot.
- **bgfx** (bkaradzic, BSD-2-Clause, 17 706 ★) — bibliothèque de rendu multiplateforme pour écrire son propre moteur. Des mois de travail, pas un week-end.

## L'ordre de travail

1. Projet Godot 3D vide, Jolt vérifié, une scène avec 200 caisses (1 h, pour savoir si l'ordinateur tient).
2. Terrain3D avec une seule région, un personnage dessus, puis la carte de hauteur via FastNoiseLite.
3. Un ennemi qui poursuit sur le terrain, avec le navmesh, puis dix, puis trente.
4. Un effet Effekseer, un seul, quand l'ennemi touche.
5. Un matériau de Material Maker sur le terrain ou un rocher.
6. Les LOD dès qu'il y a de vrais modèles 3D.
Un prompt à la fois, en regardant ce qui sort avant de passer au suivant. Demander le plan en mode plan avant d'exécuter : le test du guide (11 tours, 59 s, rien installé) montre que ça suffit pour vérifier la faisabilité.

## Limites — ne pas inventer

- Le contenu exact des dix prompts du guide : la page lue ne les contient pas (probablement dans le PDF à télécharger, non consulté). Ne pas les reconstituer.
- Aucun des dix prompts n'a été exécuté et aucune installation n'a été testée par le guide : ne pas affirmer que Claude Code écrit du GDScript qui marche du premier coup.
- Les résumés de licences ne sont pas un avis juridique : lire le fichier de licence de chaque dépôt avant de publier un jeu. Huit dépôts en MIT, Recast en Zlib, bgfx en BSD-2-Clause — garder l'avis de copyright dans les copies.
- Le guide n'a aucun lien avec ces projets et Eigenflow vend des agents et automatisations IA : ne pas le présenter comme une documentation officielle de Godot ou des dépôts.
