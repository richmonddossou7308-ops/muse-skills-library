---
name: builder-architecture-map-before-generation
description: "Use when: avant la première génération d'une app, produire et faire valider la carte des écrans, routes, données et règles, plutôt que laisser le builder improviser la structure. Not for: l'architecture système d'infrastructure (Kubernetes, microservices) ni un correctif local."
---

# Builder IA — carte d'architecture avant génération

Les builders hébergés génèrent vite une structure qu'il est ensuite coûteux de défaire. Dix minutes de carte évitent des régénérations entières. Outils : un simple fichier Markdown suffit ; aucun compte requis.

## Contenu de la carte (une page)

1. **Écrans et routes** : chemin, but, rôle autorisé, action principale. Ex. `/commande` — panier et envoi WhatsApp — client.
2. **Données** : entités, champs clés, relations, source de vérité, caractère public/privé.
3. **Parcours principal** : suite d'écrans de l'action V1, du premier clic à la confirmation.
4. **Règles transverses** : authentification, paiement (SASPay/Flutterwave, FCFA), notifications, langues.
5. **Exclusions** : ce qui n'existe pas en V1, pour empêcher le builder de l'ajouter « par serviabilité ».
6. **Stack pressentie** : voir builder-stack-choice-by-app-type ; la carte reste valable si la stack change.

## Procédure

1. Rédiger la carte depuis le brief en 6 points ; signaler chaque trou comme question (builder-clarify-before-guessing).
2. La présenter à l'utilisateur en langage simple, écrans d'abord, technique ensuite.
3. Validation explicite ou corrections ; consigner la version validée avec sa date.
4. Générer tranche par tranche en suivant la carte ; tout écart découvert en cours de route met la carte à jour avant le code.
5. Après génération, comparer routes et écrans réels à la carte : écart non consigné = défaut.

## Exemple condensé — réservation

Routes : `/` accueil, `/services`, `/reserver` (créneau + coordonnées), `/confirmation`, `/admin` (coordinateur). Données : Service(nom, prix FCFA, durée), Réservation(client, téléphone, créneau, statut). Règle : un créneau confirmé bloque les autres ; paiement Mobile Money à la réservation ou sur place, au choix validé.

## Pièges

- Carte trop technique (noms de tables sans écrans) : l'utilisateur ne peut pas la valider.
- Carte exhaustive de la V3 : elle retarde la V1 ; marquer « plus tard » plutôt que détailler.
- Oublier les écrans d'erreur et de confirmation : ce sont eux qui rassurent l'utilisateur final.

## Critères de réussite

- L'utilisateur a validé écrans, parcours et exclusions avant la première génération.
- Chaque route générée existe sur la carte, ou l'écart est consigné et approuvé.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne la carte d'architecture ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter la carte d'architecture de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : la carte d'architecture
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
