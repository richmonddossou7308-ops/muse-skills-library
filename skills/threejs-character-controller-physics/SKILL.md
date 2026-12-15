---
name: threejs-character-controller-physics
description: "Use when implementing a 3D character controller in Three.js with a physics engine such as Rapier: capsule, ground detection, slopes, jumping and animation sync. Not for 2D platformers."
---

# Three.js Character Controller Physics

Le contrôleur de personnage fait ou défait un jeu 3D : capsule physique, sol détecté proprement, pentes et sauts prévisibles, animation synchronisée avec la vitesse réelle.

## Choix du moteur physique

- Rapier (WASM, rapide, déterministe) pour un jeu complet ; cannon-es (JS pur) pour un prototype léger ; éviter les moteurs abandonnés.
- Forme capsule pour le personnage, boîtes/cylindres pour le décor ; jamais de trimesh dynamique pour le joueur.
- Pas de simulation fixe synchronisé avec la boucle de jeu, interpolation visuelle entre pas.

## Mouvement

- Vitesse horizontale pilotée par l'entrée, gravité séparée, chute plafonnée (vitesse terminale).
- Détection du sol par rayon/capsule légèrement sous les pieds, tolérance aux petites marches (step offset).
- Pentes : glisser au-delà d'un angle max, monter sans ralentissement absurde en dessous.
- Saut : impulsion + temps de grâce (coyote time ~0,1 s) + tampon d'entrée pour un ressenti juste.

## Caméra et animation

- Caméra troisième personne avec collision (rayon) pour ne pas traverser les murs, lissage borné.
- Vitesse d'animation de marche/course proportionnelle à la vitesse réelle au sol, fondu entre clips.
- Rotation du personnage vers la direction de déplacement, vitesse angulaire limitée.

## Tests

- Parcours de test : escaliers, pente raide, bord de plateforme, plafond bas, plateforme mobile.
- Aucun tremblement à l'arrêt, aucune traversée de mur à grande vitesse (CCD si nécessaire).

## Exemple / repère concret

```
// Rapier : capsule + contrôleur cinématique
const desc = RAPIER.RigidBodyDesc.kinematicPositionBased();
const body = world.createRigidBody(desc);
const col = world.createCollider(
  RAPIER.ColliderDesc.capsule(0.5, 0.35), body);
```

## Critères de qualité (QA)

- [ ] Escaliers et pentes franchis sans accroc ni glissade involontaire.
- [ ] Saut réactif, coyote time et tampon d'entrée testés.
- [ ] Caméra sans traversée de mur sur le parcours de test.
- [ ] Animation synchronisée, aucun patinage visible des pieds.

## Déroulé pas à pas

1. Cadrer le besoin « Three.js Character Controller Physics » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
