---
name: supabase-auth-rls-storage-production-checklist
description: "Use when: using Supabase Postgres with Auth, Row Level Security and Storage buckets in a real app, and auditing that anon keys cannot read private data. Not for: plain Postgres without Supabase, or bypassing RLS with service-role keys in the browser."
---

# Supabase : Auth + RLS + Storage sans trou de sécurité

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: using Supabase Postgres with Auth, Row Level Security and Storage buckets in a real app, and auditing that anon keys cannot read private data. Not for: plain Postgres without Supabase, or bypassing RLS with service-role keys in the browser.

## Architecture

- Postgres + Auth (JWT), PostgREST, Storage S3-compatible, Realtime optionnel.
- RLS activée sur CHAQUE table exposée, politiques par rôle et par propriétaire (auth.uid()).
- Clé anon publique assumée ; clé service_role serveur uniquement, jamais dans le front.
- Buckets privés par défaut, URLs signées courtes pour les fichiers sensibles.

## Étapes concrètes

1. Activer RLS dès la création de table, écrire politiques SELECT/INSERT/UPDATE/DELETE séparées.
2. Tester avec deux utilisateurs réels : A ne voit ni ne modifie jamais les lignes de B.
3. Storage : politiques par dossier utilisateur, limites taille/MIME, antivirus si upload public.
4. Auth : confirmation email, réinitialisation, rate limits ; SMTP propre dès que le volume grandit (quota email gratuit très bas).
5. Sauvegardes : export pg_dump planifié hors Supabase tant qu'on est en gratuit (pas de backup auto).

## Pièges

- Table sans RLS exposée via l'API : lecture publique de tout, le piège n°1.
- Politique 'true' temporaire oubliée en production.
- service_role dans une variable NEXT_PUBLIC_ : accès total offert à tous.
- Projet gratuit en pause après ~1 semaine d'inactivité : site mort sans prévenir le client.

## Critères testables

- Script de test RLS : anon, user A, user B, admin — résultats attendus écrits et verts.
- Bucket privé : URL directe refusée, URL signée expirée refusée.
- Export de sauvegarde restauré en local au moins une fois.

## Prérequis, prix et limites du gratuit

- Free 0 $ : 2 projets actifs, 500 Mo base, 1 Go storage, 5 Go egress, 50k MAU, pause après 1 semaine d'inactivité, pas de backups auto (déc. 2026).
- Pro dès ~25 $/mois : fin des pauses, backups quotidiens ; budgéter avant de vendre du 'gratuit durable'.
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
