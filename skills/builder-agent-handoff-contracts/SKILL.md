---
name: builder-agent-handoff-contracts
description: "Use when: passer le relais entre agents d'un builder d'app (Design vers Coding, Coding vers Testing, Testing vers Git) sans perdre décisions, fichiers ni critères. Not for: la passation humaine d'astreinte (on-call) ni la documentation client finale."
---

# Builder IA — contrats de handoff entre agents

Un handoff n'est pas un résumé libre : c'est un contrat court et vérifiable. Méthode originale, aucun outil payant ; s'applique à Muse comme à tout builder hébergé.

## Le contrat en 8 champs

```text
HANDOFF de <agent> vers <agent> — tranche <nom>
Objectif : <une phrase, résultat observable>
Entrées : <fichiers, maquettes, données réelles, versions>
Décisions figées : <ce qui ne se rediscute pas sans l'utilisateur>
Fichiers autorisés : <liste> | Interdits : <liste>
Critère de fin : <test ou capture qui prouve>
Risques connus : <pièges déjà rencontrés>
Retour attendu : <rapport, captures, commit, questions>
```

## Règles de passation

1. L'émetteur prouve son livrable avant de passer (build, capture, test) ; un handoff sans preuve est refusé.
2. Le récepteur reformule objectif et critère de fin en une phrase ; divergence = clarification immédiate.
3. Les décisions figées citent leur source : brief utilisateur, capture, mesure, doc officielle datée.
4. Toute hypothèse est étiquetée « hypothèse à valider », jamais présentée comme un fait.
5. Les secrets ne transitent jamais dans un handoff : ni clé API, ni mot de passe, ni token ; seulement le nom de la variable d'environnement.

## Handoffs types

- Design → Coding : écrans, tokens couleur/typo, états vide/chargement/erreur, textes réels (pas de faux texte), règles anti-débordement.
- Coding → Testing : routes à visiter, comptes de test non sensibles, données d'exemple, ce qui doit échouer proprement.
- Testing → Coding : défaut reproduit pas à pas, capture, attendu vs obtenu, gravité ; pas de « ça marche pas ».
- Testing → Git : preuve de conformité jointe au message de commit ou au rapport de tranche.

## Anti-patterns

- « Fais comme d'habitude » sans référence écrite ; « le reste est évident » ; joindre 40 fichiers sans dire lequel fait foi.
- Changer une décision figée en cours de tranche sans repasser par l'orchestrateur et l'utilisateur.

## Critères de réussite

- Un nouvel agent peut reprendre la tranche en lisant le seul contrat, sans l'historique complet.
- Zéro décision perdue, zéro secret transmis, zéro fichier modifié hors périmètre.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne la passation entre agents ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter la passation entre agents de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : la passation entre agents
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
