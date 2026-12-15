---
name: builder-git-merge-rebase-workflow
description: "Use when: merging an AI builder branch back to main or rebasing it onto updated main, choosing merge vs rebase for agent-generated history. Not for: day-to-day save/push/pull sync or hand-resolving conflicted hunks."
---

# Builder IA — merge et rebase des branches d'agent

Les agents IA produisent un historique bavard : dizaines de micro-commits, messages
  génériques, parfois des commits de reformatage global. Fusionner ça tel quel dans main
  pollue le repo ; tout écraser perd la traçabilité. Cette skill choisit entre merge,
  squash et rebase selon la taille et la durée de vie de la branche builder.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Choisir la stratégie

- Branche courte (< 1 semaine, un objectif) : squash merge en un commit propre décrivant
  l'intention, avec le détail dans le corps du message.

- Branche longue ou partagée : merge classique pour garder les points de synchronisation
  visibles.

- Rebase : seulement sur une branche personnelle non partagée, pour la remettre sur main à
  jour avant fusion ; jamais rebase une branche que quelqu'un d'autre a récupérée.

- Historique d'agent illisible mais précieux pour déboguer : garder la branche archivée
  (tag) même après squash.

## Avant de fusionner

- Mettre la branche à jour avec main (merge de main dans la branche, ou rebase) et résoudre
  les conflits dans la branche, pas dans main.

- Build + tests + preview de la branche fusionnée localement ou en preview Vercel avant le
  merge réel.

- Relire le diff total branche vs main : c'est ce diff qui entre en production, pas les
  prompts.

## Après fusion

- Déployer en preview, vérifier, puis promouvoir ; supprimer la branche builder fusionnée
  pour éviter les zombies.

- Si le builder continue sur une nouvelle tâche, repartir d'une branche fraîche depuis main
  à jour, pas de l'ancienne.

## Exemple concret

Exemple : branche builder/refonte-accueil, 47 micro-commits d'agent en 3 jours. Squash en
  « Refonte accueil : hero, cartes produits, retour partout », tag archive/refonte-
  accueil-2026-12 pour garder le détail, preview Vercel validée avant merge.

## Pièges à éviter

- Rebaser une branche partagée et forcer le push : tout le monde diverge.

- Fusionner sans avoir intégré main récent : les conflits explosent en production.

- Garder dix branches builder mortes qui pointent sur des états inconnus.

## Critères d'acceptation

- [ ] Stratégie choisie et justifiée en une phrase dans la PR.

- [ ] Diff total relu ; build et preview verts avant merge.

- [ ] Branche nettoyée ou archivée par tag après fusion.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

