---
name: builder-screen-route-data-mapping
description: "Use when: relier chaque écran d'une app générée à sa route, ses données lues/écrites, ses états et son bouton retour, pour éviter écrans orphelins et données fantômes. Not for: le design visuel détaillé d'un écran isolé."
---

# Builder IA — correspondance écrans, routes et données

La plupart des défauts d'apps générées sont des ruptures de correspondance : un bouton qui mène nulle part, un formulaire qui n'écrit rien, une liste qui lit une autre source que le détail.

## La table de correspondance

| Écran | Route | Lit | Écrit | États | Retour vers |
|---|---|---|---|---|---|
| Catalogue | `/` | Produits (prix FCFA) | — | vide, chargement | — (accueil) |
| Produit | `/produit/[id]` | Produit + stock | Panier local | introuvable | Catalogue |
| Commande | `/commande` | Panier | Commande (Neon) | envoi, échec paiement | Produit/Catalogue |
| Admin | `/admin` | Commandes | Statuts | accès refusé | Accueil |
Remplir une ligne par écran avant de générer ; une case vide est une question, pas un détail.

## Vérifications systématiques

1. Chaque bouton ou lien pointe vers une route de la table ; aucun lien mort, aucun `#` décoratif.
2. Chaque formulaire écrit quelque part de nommé (table, API, message WhatsApp) et confirme visiblement l'envoi.
3. Liste et détail lisent la même source ; un prix modifié à un endroit change partout.
4. États couverts : vide (aucune donnée), chargement, erreur réseau, accès refusé, introuvable.
5. Bouton retour présent sur chaque écran secondaire, menant à un écran réel de la table.
6. Texte contenu : aucun débordement sur mobile avec les libellés réels les plus longs.

## Données fantômes à traquer

- Chiffres d'exemple restés dans un tableau de bord ; faux témoignages ; compteurs inventés.
- Données de démonstration mélangées aux vraies sans étiquette : les séparer ou les supprimer avant livraison.
- Images d'illustration présentées comme photos réelles du produit ou du lieu.

## Procédure après génération

Parcourir la table ligne par ligne dans l'app réelle (téléphone d'abord), cocher lecture, écriture, états et retour ; tout écart devient un correctif un-par-message (builder-one-change-per-message).

## Critères de réussite

- Zéro écran orphelin, zéro formulaire sans écriture, zéro lien mort.
- La table mise à jour décrit l'app livrée, pas l'app rêvée.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne la correspondance écrans-routes-données ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter la correspondance écrans-routes-données de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : la correspondance écrans-routes-données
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
