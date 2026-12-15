---
name: builder-prompt-saas-dashboard
description: "Use when: prompting an AI app builder to create a SaaS product or admin dashboard — auth, multi-tenant data, subscription states, metrics that reflect real data, settings. Not for: SaaS pricing/metrics strategy (saas-metrics), multi-tenancy architecture deep-dives, or BI dashboards on existing warehouses."
---

# Prompt builder — SaaS et tableau de bord

Le piège du dashboard généré : des chiffres inventés, des courbes décoratives
et aucune donnée réelle derrière. Un SaaS utile commence par l'inverse :
quelles données, à qui appartiennent-elles, qu'est-ce qu'un abonné payant a
de plus qu'un gratuit, et que voit l'administrateur du service.

## Cadrage obligatoire
- **Locataires (tenants)** : chaque client du SaaS voit uniquement ses
  données ; l'isolation se fait côté base (règles d'accès par utilisateur),
  pas en cachant des éléments d'interface.
- **Plans** : gratuit / payant avec limites chiffrées (projets, utilisateurs,
  stockage) et comportement à la limite (blocage propre + invitation à
  passer au plan supérieur, jamais perte de données).
- **Paiement d'abonnement** : au Bénin, Mobile Money via SASPay/Flutterwave
  avec renouvellement manuel ou relance, plutôt que carte Stripe ; prévoir
  les états actif, en retard, suspendu, annulé, et ce que chaque état
  autorise encore (lecture seule plutôt que coupure totale).
- **Métriques honnêtes** : chaque chiffre affiché doit venir d'une requête
  réelle sur les données du locataire ; état vide propre quand il n'y a
  pas encore de données, jamais de courbe de démonstration.
- **Admin du service** : vue séparée (clients, abonnements, incidents),
  accès restreint, journal des actions sensibles.

## Gabarit prêt à copier
```text
Crée un SaaS web pour {public} : {service rendu}.
Objectif : {résultat pour l'abonné}.
Comptes : inscription e-mail + mot de passe, vérification, mot de
passe oublié par code ; chaque compte ne voit que ses propres données,
isolation vérifiée côté base de données.
Plans : Gratuit ({limites chiffrées}) ; Payant {prix} FCFA/mois
({limites}), paiement Mobile Money via {SASPay/Flutterwave} ;
à la limite : blocage propre, données conservées, invitation claire.
Écrans abonné : 1) Tableau de bord : indicateurs calculés depuis les
données réelles du compte, état vide propre si aucune donnée.
2) {Objet principal} : liste, recherche, création, détail, retour.
3) Équipe : inviter, rôles, retirer. 4) Abonnement : plan actuel,
échéance, payer/renouveler, historique des paiements.
5) Réglages : profil, sécurité, export de mes données, suppression
de compte avec confirmation.
Écrans admin (rôle séparé) : clients, abonnements et états,
journal d'actions. Aucun accès admin depuis un compte abonné.
Design : Brand Kit ci-joint ; mobile et bureau ; zéro débordement ;
retour sur chaque panneau ; formulaires lisibles ; français ; FCFA.
Interdits : chiffres ou graphiques inventés, données d'un compte
visibles par un autre, suppression sans confirmation, carte bancaire
comme seul paiement.
Vérifie : deux comptes de test ne se voient pas ; limite gratuite
atteinte = blocage propre ; abonnement en retard = lecture seule ;
export contient toutes mes données.
Commence par Auth + Tableau de bord vide + {objet principal}, validation.
```

## Après la première génération
Tester l'isolation avec deux comptes réels avant toute autre fonctionnalité :
c'est le défaut le plus grave et le plus fréquent des SaaS générés. Puis les
états d'abonnement, puis seulement les graphiques. Un dashboard qui affiche
juste, même sobre, vaut mieux qu'un dashboard spectaculaire qui invente.

## Contrôle avant de valider la génération
- Tester sur téléphone réel (360-390 px), tablette et ordinateur : aucun texte
  ne déborde de sa carte, aucun bouton coupé, aucun chevauchement.
- Chaque panneau, modale et écran secondaire a un retour visible (flèche,
  « Retour », fermeture) qui ramène exactement à l'écran précédent.
- Le texte tapé dans les formulaires reste lisible, y compris l'autofill
  du navigateur ; les libellés ne disparaissent pas quand on écrit.
- Défilement fluide : pas d'images/vidéos lourdes qui démarrent toutes en
  même temps, chargement paresseux des médias hors écran.
- Prix en FCFA avec séparateur de milliers (ex. 15 000 F), jamais en euros
  ni en dollars pour un public béninois, sauf demande explicite.
- Aucune donnée inventée : prix, numéros, dates et avis viennent du client ;
  si une information manque, afficher un état vide propre, pas un faux contenu.
- Aucun filigrane sur les visuels et vidéos livrés ; vidéo en 720p par défaut.
