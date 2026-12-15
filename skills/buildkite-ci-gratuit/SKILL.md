---
name: buildkite-ci-gratuit
description: Buildkite : plan Free 0 $, CLI bk et agent MIT installés localement, pipelines YAML, agents auto-hébergés vs hébergés, limites et compte requis. À utiliser pour évaluer ou préparer une CI Buildkite pour [chaîne]/DOXAMI sans payer.
---

# Buildkite — CI hébergée, plan gratuit, CLI locale

## Faits vérifiés (14 déc. 2026, sources officielles)
- Éditeur : Buildkite Pty Ltd. Page prix : https://buildkite.com/pricing/
- Plan Free : 0 $, jusqu'à 5 utilisateurs, 10 jobs concurrents, 2 000 minutes
  vCPU Linux hébergées/mois, 250k exécutions de tests/mois, rétention 30 jours.
- Pro : 30 $/utilisateur actif/mois. Essai all-access 30 jours, sans carte.
- Le plan de contrôle est hébergé et exige un compte Buildkite : aucun usage
  du service sans inscription. Ne jamais créer de compte sans accord explicite.
- CLI `bk` : open source MIT (github.com/buildkite/cli), installée localement
  en v3.77.0 dans ~/workspace/tools/ci-hebergee/bin/bk, sha256 vérifié contre
  le digest GitHub officiel. Testée : `bk --version`, aide, et refus propre
  sans authentification (« you are not authenticated »).
- Agent `buildkite-agent` : open source MIT (github.com/buildkite/agent),
  tourne sur sa propre infrastructure, connexion sortante HTTPS uniquement.

## Quand l'utiliser
- Comparer Buildkite à GitHub Actions pour un repo ([chaîne], DOXAMI) : pipelines
  dynamiques générés à l'exécution, agents sur sa propre machine, files par
  type de job (GPU, macOS, Windows).
- Préparer un pipeline.yaml sans compte, prêt à brancher le jour où
  l'utilisateur crée lui-même le compte gratuit.
- Piloter builds/jobs/artefacts depuis le terminal une fois authentifié.

## Procédure
1. Vérifier le binaire : ~/workspace/tools/ci-hebergee/bin/bk --version.
2. Sans compte : ne rien lancer contre l'API ; rédiger/valider le YAML en local.
3. Pipeline minimal (.buildkite/pipeline.yml) : steps avec label, command,
   agents.queue ; secrets jamais en dur, via l'interface Buildkite ou OIDC.
4. Agents auto-hébergés : installer buildkite-agent sur la machine cible,
   token d'agent fourni par l'organisation (jamais dans le chat ni le repo).
5. Agents hébergés Linux : surveiller le quota Free de 2 000 vCPU-min/mois ;
   au-delà, facturation — poser un plafond et alertes avant tout usage réel.
6. Après accord + compte : `bk auth login`, puis bk pipeline list, bk build
   list, bk job retry, bk artifact download selon l'aide intégrée.

## Garde-fous
- Aucun compte, aucune carte, aucun essai démarré sans accord explicite.
- Ne pas confondre Free (quota dur) et essai 30 jours (tout accès, temporaire).
- Pour un repo public GitHub, GitHub Actions gratuit reste souvent suffisant ;
  Buildkite ne se justifie que par agents propres ou pipelines dynamiques.
- Vérifier prix/quotas sur la page officielle avant toute décision : ils changent.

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
