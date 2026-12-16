---
name: demo-monde-ouvert-rapide-perimetre-honnete
description: "Use when scoping, building or fact-checking a rapid open-world game demo made with an AI coding agent plus Unreal Engine, Unity, Godot, Blender or generated 3D assets, especially claims like a city built in 12 hours. Separates template, sample-project, asset-pack and generated-asset contributions from new code, sets an honest playable perimeter, checks hardware and licences, and defines proof (playable build, frame rate, prompt log) before any public claim. Not for general game design, browser mini-games, or asset generation alone."
---

# Démo monde ouvert rapide — périmètre honnête

## Quand l'utiliser

- Évaluer une annonce du type « ville monde ouvert construite en 12 heures avec un modèle IA ».
- Cadrer une démo jouable courte : marcher, conduire, quelques piétons qui réagissent.
- Choisir entre Unreal Engine 5, Unity, Godot ou navigateur selon la machine réelle.
- Préparer une vidéo de présentation sans promettre un jeu fini.

Ne pas l'utiliser pour le game design général (voir `game-design-core-loop-retention`),
les mini-jeux navigateur (`game-universe-studio`, `threejs-game-architecture`),
ni la génération d'assets isolés (`game-asset-production`, `fal-gamedev`).

## Principe directeur

Une démo rapide impressionnante repose presque toujours sur quatre couches
préexistantes. Les nommer dès le départ, sinon l'annonce devient trompeuse :

1. **Moteur et templates** : contrôleur personnage, véhicule, caméra, physique,
   éclairage, post-traitement fournis par le moteur.
2. **Projets exemples et animations** : par exemple un pack d'animations gratuit
   de l'éditeur du moteur, un rig de mannequin standard.
3. **Assets** : modèles générés par IA (personnages, props), modèles faits dans
   Blender par script ou à la main, kits de ville, textures, enseignes.
4. **Code nouveau de l'agent** : assemblage, scripts d'interaction, réactions
   simples des piétons, HUD, logique de mission minimale, corrections.

Le travail réel de l'humain compte aussi : choix du périmètre, prompts,
sélection des sorties, corrections manuelles, réglages de lumière, montage vidéo.
Un agent qui tourne des heures en mode persistant consomme un quota payant :
le noter dans le budget, jamais le présenter comme gratuit.

## Vérifier une annonce tierce

Classer chaque affirmation avant de la répéter :

- **Prouvé par source primaire** : publication originale, vidéo, dépôt, build jouable.
- **Affirmé par l'auteur** : durée, part de l'IA, origine des assets, coût en quota.
- **Repris par des tiers** : articles qui citent l'auteur sans vérification propre.
- **Introuvable** : build, journal de prompts, frame rate, machine utilisée.

Questions minimales : qui est l'auteur et quel est son métier, quels outils
exactement (modèle, moteur, générateurs 3D, plateforme), les assets viennent-ils
d'un marketplace ou d'une génération, les animations d'un pack gratuit, le temps
annoncé est-il écoulé ou mains sur le clavier, quel abonnement et quel quota
consommés, un build jouable est-il publié.

Sans build ni journal de prompts, conclure « démo vidéo convaincante, processus
non vérifié », jamais « jeu construit en X heures » comme fait établi.

## Périmètre réaliste en une journée

Faisable avec templates et assets, par un développeur expérimenté :

- Une rue ou un quartier dense, pas une ville entière explorable sans couture.
- Personnage troisième personne : marcher, courir, sauter, caméra libre.
- Un véhicule conduisible : entrer/sortir, accélérer, freiner, caméra cockpit.
- Piétons décoratifs : trajets simples, esquive ou cri quand la voiture approche.
- Ambiance : néons, pluie ou nuit, reflets, enseignes, sons d'ambiance.
- Une interaction ou mini-objectif, un HUD minimal, un menu de démarrage.

Hors de portée en une journée, même avec un agent fort :

- Quêtes, dialogues, économie, inventaire, sauvegarde robuste, carte complète.
- Trafic complet avec règles, police, IA de foule crédible, intérieur des bâtiments.
- Optimisation multi-machines, tests, accessibilité, localisation, équilibrage.
- Un jeu commercial fini, équilibré et sans bugs bloquants.

## Matériel avant moteur

- Unreal Engine 5 : recommandation éditeur Windows 11, CPU quad-core 2,5 GHz+,
  32 Go de RAM, GPU DirectX 12 avec 8 Go de VRAM ou plus. Sans GPU dédié,
  l'éditeur est impraticable pour une ville dense.
- Machine sans GPU et RAM partagée limitée : ne pas promettre UE5. Routes
  honnêtes : jeu navigateur Three.js/Babylon, Godot en rendu léger, ou
  préparation d'assets Blender en CPU lent, puis assemblage sur un PC adapté.
- Toujours mesurer : frame rate moyen et 1 % bas, résolution, machine exacte,
  temps de chargement, taille du build. Une courte vidéo ne prouve
  ni la fluidité ni la stabilité.

## Licences à vérifier avant publication ou vente

- Moteur : Unreal Engine est gratuit pour les développeurs de jeux jusqu'à
  1 million USD de revenu brut à vie du produit, puis redevance de 5 %
  (3,5 % possible sous conditions de sortie sur Epic Games Store).
  Revérifier la page officielle de licence avant tout lancement commercial.
- Assets de marketplace et projets exemples : licence par asset, usage
  commercial, redistribution du projet source interdite en général.
- Assets générés par IA : conditions du générateur, droits commerciaux,
  ressemblance avec une œuvre protégée (ville, personnages, marques, enseignes).
  « Inspiré de » ne donne aucun droit sur l'univers d'origine.
- Modèle IA de code : abonnement ou prix API, quota consommé, droits sur le code.
- Musique, polices, logos : licence séparée, jamais supposée libre.

Tenir un registre simple : asset, source, licence, date, usage autorisé, preuve.

## Méthode de production

1. Écrire le périmètre en une page : lieu, verbes du joueur, durée de démo,
   critères de réussite mesurables, ce qui est explicitement exclu.
2. Partir du template officiel le plus proche, le lancer et le mesurer avant
   tout ajout. Noter ce qu'il fournit déjà.
3. Générer ou modéliser les assets par lots, vérifier échelle, pivot, collisions,
   matériaux et droits avant import.
4. Assembler une rue test, puis étendre par duplication contrôlée, pas par
   promesse de ville infinie.
5. Ajouter les interactions une par une : véhicule, piétons, objectif, HUD.
   Tester après chacune, garder une version qui démarre toujours.
6. Journaliser prompts, quota consommé, temps humain et temps agent séparément.
7. Preuve finale : build jouable ou vidéo continue sans coupe, frame rate affiché,
   machine nommée, liste des templates/assets/packs utilisés.

## Présentation honnête

Dire : « démo technique », durée réelle, outils et packs utilisés, part de
l'agent, limites connues. Ne pas dire : « jeu AAA », « monde ouvert complet »,
« fait par l'IA seule », « en 12 heures » sans préciser temps écoulé, quota et
compétences préalables. Pour un public francophone et mobile, prévoir une
version légère ou une vidéo 720p plutôt qu'un build exigeant un gros PC.

## Critères de réussite

- Le joueur peut marcher, monter en voiture, conduire et voir au moins une
  réaction de piéton, sans softlock, pendant toute la durée annoncée.
- Frame rate et machine publiés, aucun chiffre inventé.
- Registre de licences complet, aucun asset d'origine inconnue.
- Annonce publique alignée sur la preuve : démo, pas jeu fini.
