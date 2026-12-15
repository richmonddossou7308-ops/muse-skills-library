---
name: builder-database-provisioning-migrations
description: "Use when: provisioning or connecting a database in an AI builder (Supabase/Neon type), structuring schema, migrations, row security and data export. Not for: generic SQL tutoring or warehouse analytics design."
---

# Builder IA — base de données du builder et migrations

Les builders branchent une base en un clic (Supabase chez Biela/Lovable, Neon dans notre
  pile) et l'agent crée des tables au fil des prompts. Sans discipline, on obtient un
  schéma sans migrations, des règles d'accès ouvertes et des données prisonnières. La base
  est la partie la plus coûteuse à reconstruire : on la traite en premier.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Schéma et migrations

- Toute évolution du schéma passe par une migration versionnée dans Git, jamais par un clic
  console non tracé.

- Noms de tables/colonnes stables et parlants ; clés étrangères et contraintes dès le
  départ, l'agent les oublie volontiers.

- Données de démonstration séparées des vraies données, supprimables en une commande.

## Accès et sécurité

- Règles d'accès par ligne (RLS Supabase) ou requêtes serveur uniquement (Neon) : un
  visiteur ne doit jamais pouvoir lire les commandes des autres.

- Clés : clé publique limitée côté navigateur, clé service uniquement côté serveur.

- Admin protégé, journal des actions sensibles (validation paiement, suppression).

## Sauvegarde et sortie

- Export/dump testé régulièrement : restaurer dans une base vide et vérifier les comptages.

- Branche de base pour tester les migrations (Neon branching) avant production.

- Plan de sortie : schéma + données exportables en SQL standard, sans dépendance
  propriétaire du builder.

## Exemple concret

Exemple : boutique builder dont l'agent a créé les tables produits/commandes sans
  contrainte ni RLS : reprise avec migrations versionnées, accès commandes côté serveur
  seulement, dump restauré en base de test pour prouver la sortie.

## Pièges à éviter

- Laisser l'agent modifier le schéma en production sans migration.

- Ouvrir toutes les tables en lecture publique « temporairement ».

- Ne jamais tester la restauration d'une sauvegarde.

## Critères d'acceptation

- [ ] Migrations versionnées, schéma relisible dans Git.

- [ ] Accès vérifiés par un test visiteur non connecté.

- [ ] Dump restauré avec succès au moins une fois.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.


## Vérifications complémentaires

- Tester une inscription et une commande complètes en staging avant
  d'ouvrir la production, puis vérifier les lignes créées en base.
- Contrôler les index sur les colonnes filtrées souvent (statut,
  date, téléphone) pour éviter les lenteurs quand les données
  grandissent.
- Prévoir l'archivage des anciennes commandes plutôt que leur
  suppression définitive.
- Documenter chaque table en une phrase dans le README du projet.
