---
name: laravel-livewire-production-free-hosting
description: "Use when: building a PHP admin, CRM, school or shop back-office with Laravel and Livewire/Inertia, and choosing honest low-cost hosting. Not for: WordPress sites, shared-hosting-only constraints with no SSH, or realtime games."
---

# Laravel + Livewire en production à petit budget

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: building a PHP admin, CRM, school or shop back-office with Laravel and Livewire/Inertia, and choosing honest low-cost hosting. Not for: WordPress sites, shared-hosting-only constraints with no SSH, or realtime games.

## Architecture

- Laravel : routes, contrôleurs fins, Form Requests pour validation, Policies pour autorisations.
- Livewire pour l'interactif sans SPA, ou Inertia+Vue/React si l'équipe est JS ; pas les deux partout.
- Eloquent avec eager loading, migrations versionnées, seeders de démo séparés des données réelles.
- Queue + scheduler : emails, exports et rappels hors requête HTTP.
- Stockage fichiers : disque local au début, S3-compatible quand le volume grandit.

## Étapes concrètes

1. Installer en local (Herd/Valet ou Docker), .env jamais commité, APP_KEY générée par environnement.
2. Modéliser migrations + factories + tests Pest/PHPUnit avant les écrans admin.
3. Brancher auth (Breeze/Fortify), rôles, puis CRUD Livewire avec pagination serveur.
4. Optimiser : config/route/view cache, OPcache, index sur colonnes filtrées, N+1 traqués (barre de debug en local).
5. Déployer : VPS petit ou plateforme PHP ; HTTPS, sauvegardes base automatiques testées par restauration.

## Pièges

- Hébergement mutualisé sans queue ni cron : emails et tâches planifiées silencieusement morts.
- Livewire partout pour des pages de contenu : requêtes serveur à chaque frappe, lenteur mobile.
- APP_DEBUG=true en production : fuite de configuration.
- Uploads sans validation MIME/taille : faille et disque plein.

## Critères testables

- Tests Pest verts sur auth, rôles et le flux métier principal.
- Page admin principale < 800 ms serveur sur données réalistes, zéro N+1 dans les logs.
- Restauration d'une sauvegarde prouvée sur une base vierge.

## Prérequis, prix et limites du gratuit

- Laravel/Livewire gratuits open source ; hébergement PHP sérieux rarement gratuit durable : prévoir un petit VPS payant ou les limites strictes des offres gratuites.
- Laravel Cloud/Forge sont payants ; ne jamais promettre 'gratuit à vie' pour du PHP dynamique.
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
