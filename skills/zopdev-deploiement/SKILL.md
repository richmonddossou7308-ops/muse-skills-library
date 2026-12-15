---
name: zopdev-deploiement
description: zopdev (zop.dev) : zopday/zopcloud déploiement auto depuis git et zopnight gouvernance cloud, plan Free limité mais compte et cloud payants requis, CLI archivée. À utiliser pour évaluer sans engager de compte ni de cloud.
---

# zopdev — déploiement auto et infra gérée (compte requis)

## Faits vérifiés (14 déc. 2026, sources officielles)
- Éditeur : zopdev (zop.dev, fondé 2024). Prix : https://zop.dev/pricing.
- Trois produits : zopday (déploiement depuis git vers son propre AWS/GCP/
  Azure, Kubernetes ou VM, rollback, bases gérées), zopcloud (apps sur pool
  opéré par zopdev, 10 $ de crédit offerts, valables 60 jours, puis prépayé),
  zopnight (gouvernance/coûts cloud, facturé selon la dépense cloud :
  29 $/mois jusqu'à 500 $ de cloud, 69 $ jusqu'à 1 000 $, 149 $ jusqu'à 2 000 $).
- Plan Free zopday/zopcloud : 1 développeur, 100 minutes de build/mois,
  1 projet, 1 environnement, 1 base gérée, 1 domaine — mais compte zopdev
  obligatoire et, hors zopcloud, un compte cloud AWS/GCP/Azure payant à soi.
- Starter zopday : 39 $/développeur/mois, Pro 79 $. Essai zopnight 3 jours
  sans carte. Serveur MCP hébergé (api.zop.dev/mcp-server) avec OAuth/PAT :
  ne pas brancher sans accord, il peut agir sur l'infra.
- Pas de CLI locale utilisable : le repo public zopdev/zopdev est archivé,
  licence NOASSERTION, installation Docker (absent ici) — rien installé,
  honnêtement bloqué côté local.

## Quand l'utiliser
- Évaluer une alternative à Vercel pour [boulangerie]/concours ou DOXAMI : par
  défaut non — Vercel gratuit actuel suffit, zopdev ajoute compte + cloud
  payant + migration. Pertinent seulement pour une app avec base/queues
  devant tourner en continu hors Vercel.
- Préparer l'inventaire avant décision : services, bases, variables, domaines,
  coût cloud mensuel estimé, stratégie de rollback et de sortie.

## Procédure si l'utilisateur décide un jour
1. Il crée lui-même le compte (GitHub/Google/SSO), aucun mot de passe en chat.
2. Commencer par zopcloud et le crédit de 10 $ sur une app non critique,
   jamais la production [boulangerie]/concours en premier.
3. Connecter le repo en lecture d'abord, relire la topologie détectée
   (front, API, Postgres, Redis) avant tout déploiement.
4. Variables/secrets dans l'interface zopdev, jamais dans le repo ni le chat.
5. Plafond de dépense et alertes cloud dès le premier jour ; tester le
   rollback sur une révision volontairement cassée.
6. Garder Vercel en parallèle jusqu'à parité mesurée (perf, domaine, SSL).

## Garde-fous
- Aucun compte, aucune connexion cloud, aucun MCP branché sans accord explicite.
- « Free » ne veut pas dire gratuit de bout en bout : le cloud sous-jacent et
  le prépayé zopcloud après 10 $ sont facturés.
- Ne pas exécuter la vieille CLI archivée ni ses images Docker non auditées.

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
