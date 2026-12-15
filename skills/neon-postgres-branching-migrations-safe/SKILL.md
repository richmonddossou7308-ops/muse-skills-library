---
name: neon-postgres-branching-migrations-safe
description: "Use when: running production Postgres on Neon with preview branches, safe migrations and scale-to-zero behaviour handled in the app. Not for: self-hosted Postgres tuning or non-Postgres databases."
---

# Neon Postgres : branches, migrations sûres, scale-to-zero

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: running production Postgres on Neon with preview branches, safe migrations and scale-to-zero behaviour handled in the app. Not for: self-hosted Postgres tuning or non-Postgres databases.

## Architecture

- Un projet par produit, branche main = production, branches éphémères pour previews et tests de migration.
- Connexion poolée pour serverless, connexion directe pour migrations et outils admin.
- ORM/migrations versionnées (Drizzle/Prisma/SQL) relues avant application.
- Restauration instantanée courte en gratuit : exports logiques en complément.

## Étapes concrètes

1. Créer une branche de test, appliquer la migration dessus, vérifier données et requêtes clés.
2. Migrations compatibles ascendantes : ajouter avant de retirer, déployer code et schéma en deux temps si besoin.
3. Gérer le réveil après scale-to-zero : timeouts généreux, retry sur lectures idempotentes.
4. Surveiller stockage (1 Go gratuit) : purger logs/sessions, indexer, archiver.
5. Exporter un dump hebdomadaire hors Neon et tester une restauration.

## Pièges

- Migration destructive directe sur main un vendredi soir sans branche de test.
- Connexions non poolées depuis des fonctions serverless : épuisement de connexions.
- Croire que la branche copie les secrets applicatifs : reconfigurer les variables preview.
- Dépasser 1 Go : écritures bloquées, pas de facturation surprise mais service figé.

## Critères testables

- Migration testée sur branche puis appliquée en prod avec plan de retour écrit.
- Première requête après sommeil mesurée et acceptable pour l'UX.
- Dump restauré dans une base locale vierge.

## Prérequis, prix et limites du gratuit

- Free 0 $ : 100 projets, 10 branches/projet, 100 CU-heures/projet/mois, 1 Go/projet (20 Go total), 5 Go egress, scale-to-zero 5 min non désactivable (doc officielle déc. 2026).
- Au-delà : usage facturé, ou écritures suspendues en gratuit ; annoncer le seuil au client.
- Aucun compte, aucune clé et aucun abonnement ne sont créés par
  cette skill : toute inscription ou tout paiement exige l'accord
  explicite de l'utilisateur, avec le prix annoncé avant.
- Mobile-first quand il y a une interface : 360 px d'abord, fluidité
  du scroll, zéro débordement de texte, cibles tactiles ≥ 44 px,
  test sur téléphone réel avant de déclarer terminé.

## Livrable attendu

Un résultat vérifié et mesuré (chiffres, captures ou logs), les
limites restantes écrites noir sur blanc, et la prochaine étape
payante éventuelle chiffrée — jamais présentée comme gratuite.

## Checklist de mise en production

- Variables d'environnement de production distinctes de celles de test.
- Secrets absents du dépôt, des logs et du code livré au navigateur.
- Sauvegarde récente restaurée une fois, pas seulement créée.
- Parcours critique testé sur téléphone réel en réseau mobile.
- Erreurs surveillées : logs consultés après le premier déploiement.
- Quotas gratuits notés avec leur date de réinitialisation.
- Prix et frais affichés au client égaux aux montants réellement débités.
- Page de contact ou WhatsApp fonctionnelle en cas de blocage client.
- Retour arrière possible : version précédente ou procédure écrite.
- Limites restantes annoncées au client avant validation finale.
- Aucune donnée de test présentée comme une vraie donnée client.
- Documentation courte remise : accès, renouvellements, seuils payants.
