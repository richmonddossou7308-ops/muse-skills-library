---
name: builder-validation-gates-checkpoints
description: "Use when: placer les points de contrôle où l'utilisateur valide avant que la génération continue (brief, carte, MVP, paiement, publication). Not for: la validation technique automatisée (tests, lint) qui relève de Testing."
---

# Builder IA — portes de validation utilisateur

Générer sans portes produit vite une app que personne n'a approuvée. Les portes coûtent un message et évitent des refontes entières.

## Les cinq portes

1. **Brief** : type, objectif V1, rôles, exclusions — valider avant toute génération.
2. **Carte d'architecture** : écrans, routes, données, parcours — valider avant le code (builder-architecture-map-before-generation).
3. **MVP visible** : parcours principal cliquable sur téléphone — valider avant d'ajouter des fonctions.
4. **Argent et données réelles** : prix FCFA, paiement SASPay/Flutterwave, données personnelles — valider avant activation, montants exacts montrés.
5. **Publication** : domaine, textes publics, comptes de publication — valider le contenu et le compte exacts avant mise en ligne.

## Forme d'une porte

```text
À valider : <décision en une phrase>
Preuve : <capture, lien de préversion, montant exact, liste d'écrans>
Options : valider / corriger <point> / arrêter
Conséquence si on continue : <ce qui sera construit ou publié>
```
Une porte sans preuve n'est pas une porte : montrer l'app, pas la décrire.

## Règles

- Ne jamais franchir une porte en silence parce que « ça semblait évident ».
- Une validation vaut pour ce qui a été montré ; tout changement de prix, de texte public ou de compte rouvre la porte concernée.
- Si l'utilisateur ne répond pas, continuer seulement le travail réversible et sans publication ni paiement.
- Consigner validations et corrections avec dates dans le journal du projet.

## Exemple

Avant d'activer le paiement du concours : montrer le montant total exact (1 100 FCFA + frais éventuels affichés), l'écran de reçu et le compte SASPay concerné ; attendre le feu vert explicite.

## Critères de réussite

- Aucune publication, aucun paiement, aucune donnée réelle activés sans validation montrée.
- Chaque porte franchie est consignée avec sa preuve.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne les portes de validation ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter les portes de validation de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : les portes de validation
Fait et prouvé : <résultat + preuve>
Fait non prouvé : <ce qui reste à vérifier et comment>
Décisions consignées : <liste courte datée>
Bloqué : <cause exacte, ou « rien »>
Prochaine tranche proposée : <une seule, avec son critère de fin>
```

Ce rapport tient en dix lignes maximum ; il remplace les longs résumés qui noient les décisions importantes.

## Voir aussi

- builder-prompt-brief-six-points, builder-architecture-map-before-generation, builder-one-change-per-message, builder-mvp-slicing-iterations (même vague, à combiner selon l'étape).
- biela-dev-app-builder pour le SaaS hébergé Biela.dev (compte et tokens, pas d'installation locale) ; app-builder et multi-agent-patterns pour l'orchestration générique déjà présente.
