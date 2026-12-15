---
name: testing-pyramid-vitest-playwright-codacy-local
description: "Use when: setting up a pragmatic test pyramid for a web product (unit, integration, E2E) plus local static analysis with Codacy CLI. Not for: load testing at scale or testing other people's sites."
---

# Tests : Vitest, Playwright et Codacy local sans payer

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: setting up a pragmatic test pyramid for a web product (unit, integration, E2E) plus local static analysis with Codacy CLI. Not for: load testing at scale or testing other people's sites.

## Architecture

- Base : tests unitaires rapides (Vitest/Jest, pytest, Pest selon stack) sur logique métier et prix.
- Milieu : tests d'intégration API/base sur branche de test, jamais sur production.
- Sommet : quelques E2E Playwright sur parcours qui rapportent : inscription, commande, paiement simulé.
- Analyse statique locale Codacy CLI + linter/formatter en pré-commit ou CI gratuite limitée.

## Étapes concrètes

1. Lister les 5 parcours critiques et les règles métier qui coûtent cher si fausses.
2. Écrire d'abord les tests de calcul (totaux, frais, statuts) et de permissions.
3. Playwright mobile (viewport 360) sur le parcours d'achat avec données de test isolées.
4. Lancer Codacy local, trier les alertes par gravité, corriger ou justifier par écrit.
5. CI : tests à chaque push, échec = pas de déploiement production.

## Pièges

- 100 % de couverture sur du code trivial, zéro test sur le paiement.
- E2E fragiles basés sur des délais fixes au lieu d'attentes d'état.
- Tests qui écrivent dans la base de production.
- Ignorer toutes les alertes statiques sans tri : le bruit cache le vrai bug.

## Critères testables

- Suite verte en local et CI, durée mesurée.
- Parcours paiement E2E vert sur viewport mobile.
- Rapport Codacy local daté, alertes critiques à zéro ou justifiées.

## Prérequis, prix et limites du gratuit

- Vitest/Playwright/Codacy CLI gratuits en local ; Codacy cloud et CI hébergée ont des quotas gratuits.
- Navigateurs Playwright = téléchargement lourd ; prévoir espace disque et temps d'installation.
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
