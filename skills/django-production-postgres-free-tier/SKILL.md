---
name: django-production-postgres-free-tier
description: "Use when: shipping a Django app (admin, inscriptions, gestion) on Postgres with honest free-tier limits and a path to paid hosting. Not for: simple static sites, or APIs where FastAPI/Flask fit better."
---

# Django en production sur Postgres gratuit

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: shipping a Django app (admin, inscriptions, gestion) on Postgres with honest free-tier limits and a path to paid hosting. Not for: simple static sites, or APIs where FastAPI/Flask fit better.

## Architecture

- Django : apps par domaine, modèles + migrations, admin pour le back-office interne.
- DRF seulement si une API publique/mobile est réellement consommée.
- Postgres (Neon/Supabase) en production, SQLite uniquement en développement local.
- WhiteNoise ou CDN pour statiques, stockage objet pour médias utilisateurs.
- Gunicorn/Uvicorn derrière HTTPS, variables d'environnement pour secrets.

## Étapes concrètes

1. Créer le projet, séparer settings dev/prod, DEBUG=False et ALLOWED_HOSTS stricts en prod.
2. Écrire modèles, contraintes d'unicité et index ; générer les migrations, les relire avant commit.
3. Activer l'admin avec permissions par groupe, jamais superuser partagé.
4. Ajouter tests (pytest-django) sur vues critiques et permissions.
5. Déployer sur hébergeur Python, collectstatic, migrate en étape de release, sauvegardes planifiées.

## Pièges

- SQLite en production multi-utilisateurs : verrous et perte de données.
- Médias utilisateurs sur le disque éphémère d'un hébergeur gratuit : disparus au redéploiement.
- Free tiers Python qui dorment : premier accès très lent, à annoncer au client.
- Requêtes N+1 dans l'admin de listes : select_related/prefetch_related systématiques.

## Critères testables

- python manage.py check --deploy sans avertissement critique.
- Tests verts, dont un test de permission refusée.
- Upload média visible après redéploiement (stockage externe prouvé).

## Prérequis, prix et limites du gratuit

- Django gratuit open source ; Postgres Neon/Supabase gratuit avec quotas (1 Go / 500 Mo).
- Hébergement Python gratuit = sommeil, quotas CPU et disque éphémère ; production sérieuse = petit plan payant.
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
