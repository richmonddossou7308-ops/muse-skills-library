---
name: rwx-captain-tests
description: RWX (rwx.com) CI hébergée au compteur avec 100 $ de crédit initial, et Captain CLI open source MIT gratuite sans compte pour partitionner/quarantaine de tests. Captain installée et testée localement en mode OSS.
---

# RWX — CI hébergée payante + Captain OSS gratuit

## Faits vérifiés (14 déc. 2026, sources officielles)
- Éditeur : RWX / ReadWriteExecute, Inc. Prix : https://www.rwx.com/pricing
  et https://www.rwx.com/docs/pricing.
- CI hébergée : pas de palier gratuit permanent ; 100 $ de crédit offerts à
  l'inscription (compte requis), puis 0,00007 $/seconde/vCPU (General Purpose,
  4 Go/vCPU), minimum 1 minute par taille de runner et par run, 100 Go cache
  et 10 Go artefacts inclus. Crédits gratuits possibles pour projets OSS.
- Pipelines en YAML sous .rwx/, tâches en graphe, cache par contenu, retry
  par étape, débogage SSH — puissant mais facturé dès le crédit épuisé.
- Captain : CLI open source MIT (github.com/rwx-research/captain), mode OSS
  gratuit avec configuration par fichiers, sans compte ni token. Le mode
  Cloud (analytics, quarantaine pilotée) est payant : 10 $/million de résultats.
- Captain v2.10.0 installée dans ~/workspace/tools/ci-hebergee/bin/captain,
  sha256 vérifié contre le digest GitHub officiel. Test réel sans compte :
  partition round-robin de 4 fichiers en 2 lots (test_1+test_3 / test_2+test_4),
  avertissement OSS explicite, fichiers .captain/ créés localement.

## Quand l'utiliser
- Captain OSS dès maintenant, gratuitement : partitionner une suite de tests
  entre jobs parallèles GitHub Actions, retenter les tests instables,
  quarantaine par fichiers flakes.yaml/quarantines.yaml versionnés.
- RWX hébergée seulement si la CI GitHub devient le goulot mesuré et que
  l'utilisateur accepte un compte + facturation au compteur.

## Procédure Captain (sans compte)
1. Vérifier : ~/workspace/tools/ci-hebergee/bin/captain --version.
2. Partition : captain partition --suite-id <suite> --index <i> --total <n>
   --round-robin '<glob des tests>' ; brancher la sortie sur le lanceur de tests.
3. Exécution + résultats : captain run --suite-id <suite> --test-results
   <fichier> -c '<commande tests>' selon le framework (voir --help).
4. Silencer l'avertissement et forcer l'OSS : config cloud.disabled: true.
5. Versionner .captain/<suite>/ (timings, flakes, quarantines) dans le repo
   pour un partitionnement équilibré d'un run à l'autre.
6. En GitHub Actions : action rwx-research/setup-captain épinglée par version,
   sans secret tant qu'on reste en OSS.

## Garde-fous
- Ne pas créer de compte RWX ni consommer le crédit de 100 $ sans accord :
  après le crédit, chaque run coûte de l'argent réel.
- Estimer le coût avant : vCPU × secondes × 0,00007 $ ; une suite lourde peut
  brûler le crédit en quelques jours.
- Captain Cloud exige RWX_ACCESS_TOKEN : secret GitHub uniquement, jamais chat.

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
