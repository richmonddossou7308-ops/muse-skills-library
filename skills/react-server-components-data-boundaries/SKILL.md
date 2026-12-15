---
name: react-server-components-data-boundaries
description: "Use when: deciding what runs on the server vs the browser in a React/Next.js app, fixing hydration errors, bundle bloat or secret leaks across the RSC boundary. Not for: React Native, class components, or pure client SPAs without a server framework."
---

# React Server Components : frontières serveur/client

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: deciding what runs on the server vs the browser in a React/Next.js app, fixing hydration errors, bundle bloat or secret leaks across the RSC boundary. Not for: React Native, class components, or pure client SPAs without a server framework.

## Architecture

- Serveur par défaut : accès base, secrets, gros parsing, rendu de listes et pages de contenu.
- Client uniquement : useState/useEffect, événements, APIs navigateur, animations interactives.
- Frontière = props sérialisables : passer des données simples, jamais des fonctions serveur ni des objets de base bruts.
- Composition : un Server Component peut passer un Client Component en children sans le rendre client.

## Étapes concrètes

1. Lister chaque composant et marquer S (serveur) ou C (client) selon interactivité réelle, pas par habitude.
2. Descendre 'use client' le plus bas possible : bouton panier oui, page entière non.
3. Remplacer les useEffect de fetch par des lectures serveur avec cache/revalidation explicites.
4. Vérifier le bundle : analyser les plus gros modules client et sortir ce qui peut vivre côté serveur.
5. Tester l'hydratation : aucun avertissement console, aucun contenu qui saute au chargement.

## Pièges

- 'use client' en haut du layout : toute l'app devient cliente, bundle énorme, secrets à risque.
- Date/heure ou Math.random différents serveur/client : erreurs d'hydratation et CLS.
- Passer une ligne de base complète au client : fuite de champs internes (coûts, notes admin).
- Fetch client en cascade (waterfall) là où une requête serveur unique suffit.

## Critères testables

- Bundle JS initial mesuré avant/après, objectif chiffré tenu.
- Zéro erreur d'hydratation en console sur les 5 pages principales.
- Grep du bundle client : aucun nom de variable secrète, aucune clé.

## Prérequis, prix et limites du gratuit

- React/Next.js open source gratuit ; le coût est l'hébergement (voir limites Vercel/Cloudflare).
- RSC exige un framework serveur (Next.js, etc.) : pas d'hébergement 100 % statique gratuit pour les parties dynamiques.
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
