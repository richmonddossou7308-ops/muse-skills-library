---
name: babylonjs-game-systems
description: "Use when building gameplay systems in Babylon.js: Havok physics, collisions, GUI, animation groups, particles and scene optimization. Not for generic Babylon scene setup already covered elsewhere."
---

# Babylon.js Game Systems

Babylon.js fournit davantage de briques « moteur de jeu » que Three.js : physique Havok, GUI intégrée, système d'actions, optimiseur de scène. Cette skill couvre leur usage gameplay, pas l'initialisation de base.

## Physique Havok

- Activer Havok via le plugin officiel ; corps statiques pour le décor, dynamiques seulement pour ce qui bouge vraiment.
- Formes de collision simplifiées (boîtes, capsules, sphères) : jamais le mesh détaillé comme forme de collision dynamique.
- Régler masse, friction et restitution par famille d'objets dans une table de données, pas au cas par cas dans le code.
- Désactiver (`sleep`) les corps au repos ; limiter les corps actifs simultanés sur mobile (ordre de grandeur : quelques dizaines).

## Collisions et déclencheurs

- Distinguer collision physique (réponse) et zone de déclenchement (événement sans réponse) : collectibles, portes, zones de dégâts.
- Utiliser les groupes/masques de collision pour éviter les tests inutiles entre objets qui ne se rencontrent jamais.
- Journaliser les événements de gameplay (ramassage, mort, victoire) dans un bus unique pour le HUD et les statistiques.

## GUI et animation

- GUI Babylon pour les éléments dans la scène (étiquettes 3D), HTML pour les menus et le HUD principal.
- `AnimationGroup` pour les personnages : fondu enchaîné marche/course/saut, vitesse synchronisée avec le déplacement réel.
- Particules GPU quand c'est possible, nombre plafonné par qualité ; couper les émetteurs hors champ.

## Optimisation de scène

- `SceneOptimizer` avec cibles de fps par palier de qualité, jamais de dégradation brutale visible en pleine action.
- Instances (`thin instances`) pour les éléments répétés : arbres, caisses, projectiles.
- Geler les matrices monde du décor statique (`freezeWorldMatrix`) et les matériaux partagés.

## Exemple / repère concret

```
const havok = await HavokPhysics();
scene.enablePhysics(new Vector3(0,-9.81,0),
  new HavokPlugin(true, havok));
const body = new PhysicsAggregate(mesh,
  PhysicsShapeType.CAPSULE, {mass:1, friction:0.6}, scene);
```

## Critères de qualité (QA)

- [ ] Physique stable à 30 comme à 60 fps, aucun objet qui traverse le sol.
- [ ] Chute de qualité automatique testée en bridant le CPU, sans saccade majeure.
- [ ] GUI et HUD utilisables au tactile, aucune zone morte sur les boutons.
- [ ] Temps de chargement initial mesuré sur réseau 4G lent, écran d'attente honnête.

## Déroulé pas à pas

1. Cadrer le besoin « Babylon.js Game Systems » : public, appareils cibles, durée de session, budget de poids et de chargement.
2. Prototyper la mécanique ou le système central en version grise, sans assets définitifs, et le faire tester.
3. Mesurer sur l'appareil modeste de référence : fps, mémoire, temps de chargement, avant d'ajouter du contenu.
4. Produire les assets au budget fixé (triangles, textures, audio) et les valider un par un.
5. Brancher l'interface, les réglages et la sauvegarde ; vérifier tactile, clavier et reprise après interruption.
6. Tester en conditions réelles : 4G, luminosité forte, batterie faible, navigation privée si le web est visé.
7. Corriger les blocages d'abord (plantage, perte de progression, contrôle injouable), le polish ensuite.
8. Publier une version datée avec journal des changements et moyen de retour utilisateur.

## Erreurs fréquentes à éviter

- Concevoir sur poste puissant puis découvrir les limites mobiles à la fin.
- Ajouter du contenu avant que la boucle principale soit amusante et stable.
- Promettre un coût, une plateforme ou un délai sans vérifier les conditions en vigueur.
- Négliger le premier écran : si l'utilisateur ne comprend pas en quelques secondes, il part.
- Oublier la pause, la reprise et la sauvegarde dans les tests.
- Copier des assets, musiques ou textes sans licence claire.

## Livrables attendus

- Build jouable testé sur l'appareil cible, avec poids total et temps de chargement mesurés.
- Liste des réglages qualité et de leur effet, choix par défaut justifié.
- Crédits et licences des assets, coûts de plateforme écrits honnêtement.
- Journal des versions et liste des limites connues, sans les cacher.

## Limites honnêtes

- Vérifier les conditions, prix et limites des plateformes à la date du projet : ils évoluent.
- Tester sur un vrai téléphone Android d'entrée de gamme et sur réseau 4G, pas seulement en émulateur.
- Aucun compte, paiement ou publication sans l'accord explicite de l'utilisateur.
- Pas de mécanique de jeu d'argent ni de promesse de gain ou de viralité.
