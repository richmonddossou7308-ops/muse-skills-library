---
name: builder-roles-permissions-matrix
description: "Use when: définir qui peut voir, créer, modifier et supprimer quoi dans une app générée (client, admin, coordinateur, public), avant que le builder n'improvise les accès. Not for: l'implémentation technique d'un fournisseur d'authentification précis."
---

# Builder IA — matrice rôles et permissions

Les fuites de données des apps générées viennent presque toujours de rôles jamais écrits : tout le monde voit tout, l'admin est un simple lien caché.

## La matrice

| Ressource | Public | Utilisateur | Admin |
|---|---|---|---|
| Catalogue et prix | voir | voir | voir, modifier |
| Commandes des autres | — | — | voir, changer statut |
| Sa propre commande | — | voir | voir |
| Candidats inscrits | — | — | voir, exporter |
| Contenus publics | voir | voir | publier (brouillon/publié) |
Une ligne par ressource, une colonne par rôle ; une case vide vaut « interdit », pas « à voir ».

## Règles de conception

1. Moindre privilège : chaque rôle ne reçoit que ce que son parcours exige.
2. L'admin n'est jamais seulement caché dans l'interface : l'accès est vérifié côté serveur ou base, pas seulement le bouton masqué.
3. Les données personnelles (téléphone, e-mail, commandes) ne sont jamais publiques par défaut ; l'export est réservé à l'admin nommé.
4. Distinguer brouillon et publié pour tout contenu public ; seul le rôle prévu publie.
5. Prévoir la récupération d'accès (mot de passe oublié) et qui peut réinitialiser qui, dès la conception.
6. Journaliser les actions sensibles de l'admin (publication, suppression, changement de prix) avec date et auteur.

## Questions à trancher avec l'utilisateur

- Qui est admin nommément, et qui d'autre ne doit surtout pas l'être ?
- Un utilisateur voit-il les données des autres (classement, liste) ou seulement les siennes ?
- Que se passe-t-il quand un compte est supprimé : données effacées ou anonymisées ?

## Vérification après génération

Tester chaque rôle avec un compte réel de ce rôle : tenter l'accès interdit doit échouer proprement (message clair, pas d'écran blanc, pas de données affichées).

## Critères de réussite

- Matrice écrite et validée avant génération ; tests d'accès interdit réussis pour chaque rôle.
- Aucune donnée personnelle accessible au public ou aux autres utilisateurs sans décision explicite.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne la matrice des rôles et permissions ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter la matrice des rôles et permissions de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : la matrice des rôles et permissions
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
