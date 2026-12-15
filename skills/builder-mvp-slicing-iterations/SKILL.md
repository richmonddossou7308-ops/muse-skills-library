---
name: builder-mvp-slicing-iterations
description: "Use when: découper une app demandée en MVP minimal de bout en bout puis en itérations ordonnées, pour livrer vite sans construire la V3 d'abord. Not for: estimer un budget commercial ni rédiger un cahier des charges contractuel."
---

# Builder IA — découpage MVP puis itérations

Le MVP d'un builder n'est pas « la moitié des écrans » : c'est le parcours principal complet, même moche, avec de vraies données et une vraie confirmation.

## Trouver la tranche MVP

1. Nommer l'action qui prouve la valeur : commander, s'inscrire et payer, réserver, publier un score.
2. Garder uniquement les écrans de ce parcours, plus l'admin minimal pour voir le résultat.
3. Données réelles dès le MVP (vrais produits, prix FCFA) ; le faux contenu retarde la découverte des débordements.
4. Paiement réel ou simulé étiqueté comme tel : jamais un faux bouton « payer » présenté comme fonctionnel.
5. Tout le reste part en itérations nommées, pas en « plus tard » vague.

## Ordonner les itérations

| Ordre | Itération type | Pourquoi là |
|---|---|---|
| 1 | Parcours principal + confirmation | prouve la valeur |
| 2 | Admin minimal + données persistées (Neon) | exploiter sans le développeur |
| 3 | Paiement Mobile Money SASPay/Flutterwave | encaisser pour de vrai |
| 4 | Confort : recherche, filtres, favoris | seulement si l'usage le demande |
| 5 | Notifications, statistiques, multi-langues | après usage réel mesuré |
Chaque itération se termine par une vérification sur téléphone et un point de restauration.

## Garder le périmètre

- Toute demande nouvelle pendant une itération va dans la file de suivis (builder-followup-queue-while-generating), pas dans l'itération en cours.
- Une itération qui dépasse le double du temps prévu est redécoupée, pas prolongée en silence.
- Les exclusions V1 sont écrites et montrées à l'utilisateur : ce qui n'y est pas n'existe pas encore.

## Exemple — concours d'éloquence

MVP : règlement, inscription, paiement 1 100 FCFA, reçu. Itération 2 : admin candidats et export. Itération 3 : textes à lire publiés par l'admin. Exclu V1 : vote public, classement en direct.

## Critères de réussite

- Le MVP est utilisable de bout en bout par un vrai utilisateur, sur téléphone.
- Chaque itération suivante a un nom, un but et un critère de fin avant de commencer.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne le découpage MVP et itérations ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter le découpage MVP et itérations de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : le découpage MVP et itérations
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
