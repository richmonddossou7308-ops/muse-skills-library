---
name: flutter-state-management-selection
description: >
  Use when choosing how a Flutter app holds state: setState vs Provider vs Riverpod vs Bloc, decision criteria by app size and team, migration paths, avoiding over-engineering. Not for architecture layering in general (use flutter-apply-architecture-best-practices) or React state.
---

# Flutter : choisir sa gestion d'état sans sur-ingénierie

## La question à poser d'abord
Qui a besoin de cette donnée, combien de temps vit-elle, et qui la modifie ?
La réponse choisit l'outil ; choisir l'outil d'abord produit des usines à gaz
pour un compteur et des bricolages pour un panier partagé.

## Échelle de complexité
1. `setState` : état local à un écran ou un widget (onglet sélectionné,
   champ déplié, animation). Aucune dépendance, parfait jusqu'à ce que deux
   écrans doivent partager la même vérité.
2. `ValueNotifier` / `ChangeNotifier` + Provider : état partagé simple
   (session, panier, réglages), lisible par les débutants, peu de cérémonie.
3. Riverpod : état partagé typé, testable, sans dépendance au contexte de
   widget ; bon choix par défaut pour une app moyenne qui va grandir.
4. Bloc/Cubit : flux d'événements explicites, traçabilité forte, équipes
   habituées ; cérémonie réelle, à réserver aux domaines complexes
   (commande multi-étapes, machine à états métier).

## Critères de décision
- Taille d'équipe et expérience Dart : l'outil que l'équipe comprend bat
  l'outil à la mode ; un junior seul avec Bloc produit du code copié fragile.
- Testabilité : logique métier hors widgets, testable sans monter l'UI.
- Données asynchrones : chargement/erreur/données doivent être des états
  explicites, pas des booléens éparpillés (`isLoading`, `hasError`, `data`).
- Persistance et hors ligne : l'état critique vit dans la base locale
  (voir flutter-offline-first-outbox-sync), le gestionnaire d'état ne fait
  que l'exposer ; confondre les deux perd les données au redémarrage.

## Anti-patterns fréquents
- Un seul énorme objet d'état global modifié de partout : couplage total,
  reconstructions en cascade, bugs impossibles à localiser.
- Stocker l'état du serveur en double (cache HTTP + copie manuelle) sans
  règle de fraîcheur : afficher des prix périmés avec assurance.
- Mélanger trois bibliothèques d'état dans la même app « selon les écrans ».
- Mettre la navigation et les dialogues dans la logique d'état sans garde :
  effets de bord rejoués à chaque reconstruction.

## Structure recommandée quelle que soit la bibliothèque
- Widgets : affichage et intentions utilisateur seulement.
- Contrôleurs/notifiers/blocs : transitions d'état et appels repositories.
- Repositories : réseau, base locale, cache ; aucune connaissance de l'UI.
- Modèles immuables avec égalité de valeur pour éviter les reconstructions
  inutiles et comparer les états en test.

## Migration sans tout casser
1. Commencer simple (`setState` + Provider) pour un MVP livrable.
2. Extraire d'abord les repositories : c'est eux qui rendent la migration
   d'état peu coûteuse ensuite.
3. Migrer écran par écran vers Riverpod/Bloc quand la douleur est réelle
   (partage, tests, complexité), pas par principe.
4. Écrire le choix et sa raison dans le README du projet pour l'équipe suivante.

## Critères de validation
- Chaque donnée partagée a un propriétaire unique identifiable.
- États chargement/erreur/vide explicites sur chaque écran de données.
- Logique métier testée sans monter de widgets.
- Aucune donnée critique uniquement en mémoire.
