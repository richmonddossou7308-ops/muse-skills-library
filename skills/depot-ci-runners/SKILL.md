---
name: depot-ci-runners
description: Depot (depot.dev) : runners GitHub Actions et Depot CI hébergés payants sans palier gratuit, CLI MIT installée localement, migration de workflows. À utiliser pour évaluer Depot honnêtement avant tout compte.
---

# Depot — runners hébergés et Depot CI (payant, documenté)

## Faits vérifiés (14 déc. 2026, sources officielles)
- Éditeur : Depot (depot.dev). Prix : https://depot.dev/pricing (page lue via
  résultats datés nov.–déc. 2026 concordants).
- Aucun palier gratuit permanent. Essai 7 jours seulement, puis Developer
  20 $/mois (1 utilisateur, 2 000 min Actions, 2 000 min Depot CI, 500 min
  build conteneur, 25 Go cache) ou Startup 200 $/mois.
- Dépassement runners GitHub Actions : 0,006 $/min en 2 vCPU Linux, au niveau
  du tarif GitHub hébergé ; l'intérêt est la vitesse/cache, pas le prix unitaire.
- Depot CI : workflows type Actions exécutés entièrement sur le compute Depot,
  sans GitHub ; exige un compte Depot et l'app GitHub Code Access.
- CLI `depot` : open source MIT (github.com/depot/cli), installée localement
  en v2.103.48 dans ~/workspace/tools/ci-hebergee/bin/depot, sha256 vérifié
  contre le digest GitHub officiel. Testée : version et aide (ci, build, bake).
  Toute commande réelle (build, ci run distant, migrate) exige un compte/token.

## Quand l'utiliser
- Évaluer si des builds Docker lents ou une CI GitHub Actions saturée
  justifient 20 $/mois — pour [chaîne]/DOXAMI/[boulangerie], réponse par défaut : non,
  GitHub Actions gratuit (repo public) et Vercel couvrent le besoin actuel.
- Préparer une migration : `depot ci migrate` convertit les workflows Actions
  vers Depot CI ; ne l'exécuter que sur une copie, jamais sur le repo réel
  sans accord, et relire le diff entièrement.
- Builds conteneur distants avec cache persistant partagé (depot build/bake).

## Procédure
1. Vérifier : ~/workspace/tools/ci-hebergee/bin/depot --version.
2. Chiffrer avant tout : minutes CI mensuelles réelles du repo, taille cache,
   comparer au gratuit GitHub (2 000 min/mois repo privé, illimité public).
3. Si l'utilisateur décide de payer lui-même : il crée le compte, fournit le
   token via les secrets GitHub (DEPOT_TOKEN), jamais dans le chat.
4. Runners Actions : changer runs-on vers les labels Depot, un workflow
   d'abord, mesurer durée et coût sur une semaine avant généraliser.
5. Depot CI : connecter GitHub Code Access, migrer sur branche, garder
   GitHub Actions actif en parallèle jusqu'à parité prouvée.

## Garde-fous
- Service hébergé payant : bloqué tant que l'utilisateur n'a pas décidé de
  payer ; ne pas démarrer l'essai 7 jours « pour tester » sans accord, il
  engage un compte et une échéance.
- Ne jamais lancer le script d'installation officiel en aveugle : binaire
  GitHub épinglé + sha256, comme fait ici.
- Surveiller les dépassements au compteur (cache 0,20 $/Go/mois au-delà).

## Checklist d'application (projets de l'utilisateur)
- Identifier le repo concerné et son hébergement actuel avant de proposer.
- Mesurer le besoin réel : minutes CI, durée des builds, fréquence des pushes.
- Comparer au gratuit déjà en place (GitHub Actions, Vercel) chiffres à l'appui.
- Écrire le coût mensuel estimé et le plafond à ne pas dépasser.
- Lister ce qui exige un compte, une carte ou un secret, et qui le fournit.
- Préparer les fichiers de configuration en local, sans les pousser.
- Faire relire le diff par l'utilisateur avant tout branchement.
- Tester sur une branche ou un repo jetable, jamais la production d'abord.
- Vérifier les journaux et les artefacts du premier run de bout en bout.
- Prévoir le retour arrière : désactiver le service, revenir à l'ancien CI.
- Documenter la décision et les quotas dans le registre des plugins.
- Re-vérifier prix et quotas sur la source officielle à chaque réutilisation.
- Ne jamais promettre un gain sans mesure avant/après sur le même repo.
- Signaler honnêtement ce qui reste bloqué faute de compte ou de paiement.
