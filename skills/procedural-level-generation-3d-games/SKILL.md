---
name: procedural-level-generation-3d-games
description: "Use when generating 3D game levels procedurally: seeded randomness, rooms/corridors, placement rules, solvability checks and difficulty scaling. Not for hand-authored narrative levels."
---

# Procedural Level Generation 3D Games

La génération procédurale donne de la rejouabilité à condition d'être contrôlée : graine reproductible, niveaux toujours terminables, difficulté réglée par paramètres, pas par hasard pur.

## Principes

- Générateur à graine (seed) : même graine = même niveau, indispensable pour déboguer et partager.
- Règles avant hasard : grille de salles/couloirs, motifs assemblés, ou bruit contraint — choisir selon le genre.
- Toujours vérifier la terminabilité : chemin du départ à l'objectif par recherche de chemin sur la grille.

## Placement

- Objets placés par règles (distance au joueur, densité par zone, pas dans les murs) avec rejet borné.
- Ennemis et récompenses budgétés par niveau : la difficulté vient des paramètres, pas d'un tirage cruel.
- Points d'intérêt garantis : départ sûr, objectif visible ou signalé, récompense avant le passage dur.

## Difficulté et variété

- Paramètres par niveau : taille, densité, types d'ennemis, rareté des soins — courbe testée, pas devinée.
- Variété visuelle par palettes et modules de décor, sans multiplier les assets lourds.
- Journaliser les graines problématiques signalées par les joueurs pour reproduire les bugs.

## Performance

- Niveau généré = instances et décor fusionné ; génération en tâche découpée pour ne pas geler l'écran.
- Chargement du niveau suivant pendant le jeu quand c'est possible.

## Exemple / repère concret

```
seed -> grille -> salles/couloirs -> placement par règles
-> vérification chemin départ->objectif (A*)
-> si échec : régénérer avec graine suivante (borné)
```

## Critères de qualité (QA)

- [ ] 100 graines testées automatiquement : toutes terminables.
- [ ] Même graine = même niveau sur deux appareils.
- [ ] Difficulté croissante mesurée (temps, morts) sur les premiers niveaux.
- [ ] Aucun objet dans un mur, aucun ennemi sur le point de départ.

## Déroulé pas à pas

1. Cadrer le besoin « Procedural Level Generation 3D Games » : public, appareils cibles, durée de session, budget de poids et de chargement.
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
