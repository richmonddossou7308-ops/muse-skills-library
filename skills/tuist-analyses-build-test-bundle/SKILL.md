---
name: tuist-analyses-build-test-bundle
description: "Use when: analyser build/test/bundle d'une app Apple (Xcode) ou Gradle/Bazel avec Tuist, générer un projet Xcode depuis un manifeste Swift, cache/selective testing/previews. Not for: un site web Next.js/Vercel, ni créer un compte Tuist sans accord."
---

# Tuist — analyses build/test/bundle, limites Linux prouvées

État local prouvé le 14 déc. 2026 : CLI **4.219.0** (MIT ; serveur Fair
Core hébergé) dans `~/workspace/tools/cli-infra/tuist/tuist`, asset officiel
`tuist-linux-x86_64.tar.gz` de github.com/tuist/tuist. Sous Linux x86_64 :
`tuist version` et l'aide répondent, mais `auth whoami` = non connecté,
`inspect bundle mini.apk` est refusé (« run tuist init to connect to the
Tuist server ») et `generate` ne propose que `list`/`show` — **pas de
génération Xcode ni d'insights sans compte/serveur, et Xcode exige macOS**.
Plan Air gratuit sans carte (quotas : cache egress 100 Go, 100 min macOS +
2 500 min Linux/mois, Test Insights 5M cas) ; Pro = usage au-delà. Aucun
compte créé ici : toute connexion (`tuist auth login`, `tuist init`) exige
l'accord de l'utilisateur.

## Quand l'appliquer

- Projet iOS/macOS réel : manifeste `Project.swift`/`Workspace.swift`
  (DSL Swift) → `tuist generate` sur Mac, `tuist build`/`tuist test`,
  selective testing (sauter les cibles non impactées), cache de modules.
- Analyses : Build Insights (cibles lentes), Test Insights (tests flaky,
  durée), Bundle Insights (`inspect bundle` sur .app/.ipa/.aab/.apk :
  doublons d'assets, poids) — toutes remontent au serveur Tuist, donc
  compte + `fullHandle` dans `Tuist.swift` requis.
- Gradle/Bazel/Cargo : cache distant et runners macOS/Linux hébergés
  (payants au-delà des quotas) — comparer au gratuit GitHub Actions avant.
- Previews : lien de partage d'app pour relecture, pas une publication
  App Store.

## Procédure

1. Vérifier la plateforme : génération/build Apple = Mac + Xcode épinglé
   (`compatibleXcodeVersions`) ; Linux = auth/cache/consultation seulement.
2. Épingler la version CLI du projet (mise.toml `tuist = "4.219.0"`),
   jamais « latest » en CI.
3. Lire les insights avant d'optimiser : cible la plus lente, test le plus
   flaky, plus gros asset du bundle ; corriger une cause, remesurer.
4. Ne jamais brancher runners/sandboxes hébergés (facturés à la minute)
   sans accord et sans vérifier les minutes gratuites restantes.

## Pièges

- Aucun des projets actuels ([chaîne], [boulangerie], concours, DOXAMI web) n'a
  besoin de Tuist : ne l'introduire que pour une vraie app Apple/Android.
- Les données build/test partent chez Tuist dès l'insight activé : le dire
  avant `tuist init` sur un repo privé.

## Lecture d'un rapport d'analyse

- Build : classer les cibles par durée, chercher recompilations inutiles
  (dépendances implicites via `tuist inspect dependencies` sur Mac),
  scripts de build lents, modules trop gros à découper.
- Test : tests flaky d'abord (même test, résultats alternés), puis les
  plus lents ; selective testing ne doit jamais masquer un test cassé —
  vérifier la couverture des cibles sélectionnées après un gros refactor.
- Bundle : plus gros assets, doublons (mêmes images/polices en double),
  frameworks embarqués inutilisés ; comparer avant/après en Mo, pas en
  impressions.
- Cache : taux de hit et egress consommé par rapport au quota Air
  (100 Go) ; un cache qui ne touche jamais coûte du temps, pas seulement
  des octets.

## Rapport à rendre

Plateforme d'exécution (Mac/Linux), version CLI, compte utilisé ou non,
chiffres mesurés (durées, Mo, taux de cache), cause retenue, correction
appliquée et remesure. Si l'analyse exige le serveur et qu'aucun compte
n'est autorisé, rendre le blocage prouvé plutôt qu'une estimation.
