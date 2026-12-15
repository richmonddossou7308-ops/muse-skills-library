---
name: builder-agent-parallel-arbitration
description: "Use when: lancer plusieurs agents en parallèle sur une app (écrans, recherche, tests) et arbitrer leurs conflits de fichiers, de design ou de données. Not for: paralléliser des tâches qui partagent le même fichier ou le même schéma sans isolation."
---

# Builder IA — parallélisme et arbitrage entre agents

Le parallélisme accélère seulement si les périmètres sont disjoints. Sinon il produit des conflits coûteux à démêler. Aucun prérequis payant.

## Quand paralléliser, quand séquencer

| Situation | Mode | Raison |
|---|---|---|
| Écrans indépendants, composants distincts | parallèle | aucun fichier partagé |
| Recherche de prix + maquette | parallèle | la maquette n'attend pas le prix exact si les emplacements sont prévus |
| Schéma de données + écrans qui le lisent | séquentiel | le schéma conditionne les écrans |
| Paiement SASPay + panier | séquentiel | le montant et les états de commande doivent être figés |
| Tests de régression pendant un correctif | séquentiel | tester un code qui bouge donne de faux résultats |

## Isolation

1. Un périmètre de fichiers par agent, écrit avant lancement ; les fichiers partagés (layout, tokens, schéma) ont un seul propriétaire.
2. Branches ou dossiers de travail séparés quand l'outil le permet ; fusion par l'orchestrateur, jamais entre agents en direct.
3. État partagé minimal : un fichier d'avancement (tranche, propriétaire, statut, preuve) lu par tous, écrit par l'orchestrateur.
4. Plafond de parallélisme réaliste : 3 à 4 agents actifs ; au-delà, l'arbitrage coûte plus que le gain.

## Arbitrage des conflits

- Conflit de fichier : la version dont la preuve (build/test/capture) est la plus récente et complète gagne ; l'autre est rejouée par-dessus, pas écrasée en silence.
- Conflit de design : le brief utilisateur et les règles durables (fluidité, zéro débordement, bouton retour) priment sur le goût d'un agent.
- Conflit de données : la source réelle (catalogue, prix FCFA confirmé, mesure) prime sur toute valeur inventée ou d'exemple.
- Conflit de périmètre : l'orchestrateur tranche et consigne la décision ; l'utilisateur tranche si le produit change.
- Deux échecs de fusion sur la même tranche : arrêter le parallèle, repasser en séquentiel sur cette zone.

## Exemple

Trois agents : écrans catalogue, page commande, recherche prix concurrents. Le layout partagé appartient à l'agent catalogue ; les autres demandent leurs changements de layout à l'orchestrateur au lieu de l'éditer.

## Critères de réussite

- Aucun conflit non consigné ; chaque arbitrage cite la règle ou la preuve qui l'a décidé.
- Le temps gagné est réel : pas de tranche refaite à cause d'un écrasement.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne le travail en parallèle et ses conflits ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter le travail en parallèle et ses conflits de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : le travail en parallèle et ses conflits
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
