---
name: builder-exclusions-non-goals-scope
description: "Use when: écrire ce qu'une app générée ne fera pas en V1 pour empêcher le builder d'ajouter écrans, comptes ou paiements non demandés et protéger le périmètre. Not for: refuser une demande utilisateur explicite — les exclusions se renégocient avec lui."
---

# Builder IA — exclusions et non-objectifs

Les builders ajoutent volontiers ce qui « se fait d'habitude » : comptes, blog, newsletter, faux témoignages. Les exclusions écrites sont le frein le plus efficace.

## Exclusions à envisager systématiquement

- Comptes utilisateurs si le parcours n'en exige pas ; newsletter et blog par défaut.
- Paiement en ligne si la commande WhatsApp suffit en V1 ; prestataires inéligibles au Bénin (Stripe en direct).
- Faux contenus : témoignages inventés, compteurs, avis, données de démonstration non étiquetées.
- Écrans « au cas où » : paramètres avancés, multi-langues, thèmes, avant usage réel.
- Notifications et e-mails automatiques non demandés ; collecte de données personnelles sans usage nommé.
- Vidéo lourde ou avec filigrane ; médias qui ralentissent le premier écran.

## Formuler une exclusion utile

```text
Exclu V1 : <fonction> — raison : <pas nécessaire au parcours / coût / risque> — réexamen : <quand ou à quelle condition>
```
Exemple : « Exclu V1 : vote public du concours — raison : risque de fraude et modération — réexamen après la finale, avec règles écrites. »

## Faire respecter pendant la génération

1. Répéter les exclusions dans le brief initial et dans chaque message qui touche la zone concernée.
2. Après génération, chercher activement les ajouts non demandés (écrans, liens, formulaires) et les retirer un par message.
3. Toute exclusion levée passe par une porte de validation (builder-validation-gates-checkpoints) avec son coût annoncé.

## Lien avec le MVP

Exclusions et découpage MVP se renforcent : le MVP dit ce qui entre, les exclusions disent ce qui reste dehors et pourquoi. Les deux listes vivent dans le même fichier de décisions.

## Critères de réussite

- Aucune fonction non demandée livrée en silence ; chaque exclusion a raison et condition de réexamen.
- Le périmètre V1 reste livrable dans le temps et les crédits annoncés.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne les exclusions de périmètre ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter les exclusions de périmètre de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : les exclusions de périmètre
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
