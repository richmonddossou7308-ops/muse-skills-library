---
name: builder-dev-staging-prod-environments
description: "Use when: mapping an AI builder workspace, preview deployments and production into clean dev/staging/prod environments with separate data and variables. Not for: enterprise multi-region platform design or generic environment parity theory."
---

# Builder IA — environnements dev, staging, production

Un builder mélange tout dans un seul workspace : on y code, on y teste avec de vraies
  données, on y déploie. Sans séparation, un prompt de test peut écrire dans la base de
  production ou envoyer un vrai e-mail client. On impose trois environnements, même à
  petite échelle.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Définir les trois rôles

- Dev : workspace builder ou local Muse, données fictives, paiements en mode test, aucun
  e-mail réel sortant.

- Staging : déploiement preview Vercel sur domaine de test, base Neon de staging (branche ou
  projet séparé), SASPay en test, accès restreint.

- Prod : domaine client, base production, paiements réels, seuls les déploiements promus
  depuis staging validé y entrent.

## Séparer données et variables

- Une base par environnement, jamais la prod branchée sur le builder.

- Variables par environnement dans Vercel (Development/Preview/Production) ; les valeurs de
  prod ne descendent jamais en dev.

- Clés de paiement test et live distinctes, visiblement nommées ; un garde-fou affiche
  l'environnement dans l'admin.

## Promouvoir, ne pas recopier

- Le même commit traverse dev → staging → prod ; on ne « refait » pas le changement en prod.

- Migration de base testée en staging avant prod, avec sauvegarde Neon avant application en
  prod.

- Journal des promotions : commit, date, validateur, résultat du contrôle fumée.

## Exemple concret

Exemple : concours d'éloquence : dev local, staging preview Vercel avec base Neon de test
  et SASPay test, prod sur domaine public ; la preuve de paiement réelle n'a été faite
  qu'en prod, en connaissance de cause, avec candidat test supprimé ensuite.

## Pièges à éviter

- Tester un prompt builder branché sur la base de production.

- Copier les variables de prod dans le workspace builder « pour que ça marche ».

- Corriger directement en prod sans passer par staging.

## Critères d'acceptation

- [ ] Trois environnements nommés, bases et clés séparées.

- [ ] Promotion du même commit, journal tenue.

- [ ] Aucun secret de prod dans le builder ni en dev.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.


## Vérifications complémentaires

- Afficher un bandeau visible hors production pour éviter de
  confondre staging et site réel pendant les tests.
- Protéger staging par mot de passe ou accès restreint quand il
  contient des données proches du réel.
- Purger régulièrement les données de test pour garder staging
  lisible et rapide.
- Vérifier chaque trimestre qu'aucune variable de production n'a
  fui vers un environnement inférieur.
