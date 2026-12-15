---
name: builder-followup-queue-while-generating
description: "Use when: pendant qu'un builder génère ou qu'un agent travaille, capturer les idées, corrections et questions dans une file priorisée au lieu d'interrompre ou d'oublier. Not for: les urgences qui invalident la génération en cours (mauvais prix, mauvaise règle) — celles-là interrompent."
---

# Builder IA — file de suivis pendant la génération

Interrompre une génération pour chaque idée coûte des crédits et casse le contexte ; tout noter sans trier crée une file ingérable. Cette skill tient la file et la vide dans l'ordre.

## Capturer sans interrompre

Format d'une entrée : `[type] écran/zone — demande — pourquoi`. Types : correction, ajout, question, idée-plus-tard.
Exemple : `[correction] /commande — total sans les frais SASPay — le client doit voir le montant exact à payer`.
Une entrée par ligne, dans un fichier du projet (SUIVIS.md) ou la note de session ; jamais dans la tête.

## Trier à la fin de la génération

1. **Bloquant** : empêche l'action V1 ou affiche une fausse information (prix, date, contact). À traiter en premier, un par message.
2. **Important** : gêne l'usage sans le bloquer (débordement de texte, bouton retour absent, lenteur).
3. **Confort** : amélioration visible mais différable.
4. **Plus tard** : idée de V2 ; la consigner dans les exclusions de la V1 pour protéger le périmètre.
Fusionner les doublons, supprimer ce que la génération a déjà réglé, reformuler le vague en observable.

## Vider la file

- Un élément à la fois, selon builder-one-change-per-message ; cocher avec la preuve (capture, test, commit).
- Réévaluer les priorités après chaque tranche : un « confort » peut devenir bloquant quand de vrais utilisateurs arrivent.
- File qui grandit plus vite qu'elle ne se vide sur trois tranches : le périmètre V1 est trop grand, revenir à builder-mvp-slicing-iterations.

## Quand interrompre quand même

Si la génération part sur une règle fausse (paiement Stripe imposé pour le Bénin, prix inventés, rôles inversés), arrêter tôt coûte moins cher que corriger après. Le dire explicitement et repartir du dernier point sain.

## Critères de réussite

- Aucune idée perdue, aucune génération interrompue pour un confort.
- La file restante est courte, priorisée et chaque élément est formulé en changement vérifiable.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne la file de suivis ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter la file de suivis de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : la file de suivis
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

Note de tenue de file : dater chaque entrée et noter qui l'a demandée (utilisateur, test, agent) pour arbitrer les priorités sans rouvrir toute la conversation.
Une file sans dates devient vite un cimetière d'idées ; une file datée se trie en deux minutes à la fin de chaque génération.
