---
name: builder-vague-idea-functional-spec
description: "Use when: transformer une idée vague (« une app pour ma boutique », « un site pour le concours ») en spécification fonctionnelle courte et validable avant tout prompt de génération. Not for: un produit déjà spécifié ni une étude de marché complète."
---

# Builder IA — spécification fonctionnelle depuis une idée vague

Entre l'idée et le prompt, il manque presque toujours : qui, quelle action, quelles données, quelles règles, quoi d'exclu. Cette skill produit la spec d'une page qui rend le brief en 6 points trivial.

## Entretien express (15 minutes)

1. « Qui va l'utiliser, sur quel téléphone, dans quel contexte ? »
2. « Quelle action doit réussir dès la première version ? »
3. « Quelles informations réelles faut-il afficher ou collecter ? » (produits, prix FCFA, dates, contacts)
4. « Qui administre, et que doit-il pouvoir faire sans aide ? »
5. « Comment l'argent circule-t-il, s'il circule ? » (Mobile Money SASPay/Flutterwave ; pas Stripe en direct au Bénin)
6. « Qu'est-ce qu'on ne fait surtout pas en V1 ? »

## Structure de la spec (une page)

```text
Produit : <nom> — <phrase de valeur>
Utilisateurs et rôles : <rôle = droits>
Parcours V1 : <étapes de l'action principale>
Écrans : <liste ordonnée + but de chacun>
Données : <entités, champs, source de vérité, public/privé>
Règles métier : <prix, délais, validations, interdits>
Style et contraintes : <mobile d'abord, fluide, zéro débordement, bouton retour>
Exclusions V1 : <liste>
Questions ouvertes : <à confirmer, avec responsable>
Critères d'acceptation : <voir builder-acceptance-criteria-screens>
```

## Règles de rédaction

- Phrases courtes et observables : « le candidat reçoit un reçu avec un numéro » plutôt que « expérience fluide ».
- Aucun fait inventé : prix, dates, lieux et contacts viennent de l'utilisateur ou sont marqués « à confirmer ».
- Chaque règle métier dit aussi ce qui se passe quand elle échoue (paiement refusé, créneau pris, stock épuisé).
- La spec est relue et validée par l'utilisateur avant le brief de génération ; ses corrections priment.

## Exemple — idée « app pour vendre des montres »

Spec : boutique mobile, catalogue montres avec prix FCFA et promo datée, commande par WhatsApp, admin pour changer prix et stock, exclusions : pas de paiement en ligne en V1, pas de comptes clients. Questions ouvertes : livraison ou retrait, zones desservies.

## Critères de réussite

- La spec tient en une page, est validée, et le brief en 6 points s'en déduit sans nouvelle devinette.
- Les questions ouvertes ont un responsable et ne bloquent pas le MVP.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne la spécification depuis une idée vague ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter la spécification depuis une idée vague de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : la spécification depuis une idée vague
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
