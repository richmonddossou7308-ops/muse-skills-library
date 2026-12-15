---
name: builder-github-repo-branch-import
description: "Use when: importing an existing GitHub repository or a single branch into an AI app builder as a project (Biela imports repo and branch), auditing it first and choosing the right branch. Not for: creating a repo from scratch, GitHub administration, or migrating a monorepo without a build audit."
---

# Builder IA — import d'un repo ou d'une branche GitHub

Les builders récents (Biela l'annonce explicitement : import d'un repo ET d'une branche
  comme projet, page GitHub avec carte des branches) permettent de partir d'un code
  existant au lieu d'un prompt. L'import est irréversible dans ses effets de bord :
  l'agent va lire, modifier et parfois reformater. On audite avant, on importe une branche
  jetable, jamais la production directe.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Audit pré-import (15 minutes)

- Cloner localement d'abord (nos outils : git/gh sur la machine Muse) et vérifier : le
  projet s'installe et build-t-il hors builder ?

- Repérer : secrets commités dans l'historique, .env présent, lockfile, version Node exigée
  (engines/.nvmrc), scripts package.json.

- Mesurer la taille : un repo de plusieurs GB ou avec médias lourds saturera le disque
  workspace (1 GB en Free Biela).

- Vérifier la licence et la propriété du code importé : importer le code d'un client sans
  accord écrit est un risque, pas une commodité.

## Choisir la branche

- Créer une branche dédiée builder/import-AAAA-MM-JJ depuis la branche cible ; importer
  celle-là.

- Si le builder importe une branche comme projet autonome, noter de quelle branche mère elle
  diverge et à quelle date.

- Protéger main sur GitHub (revue obligatoire) avant de donner au builder un accès en
  écriture.

## Premier passage de l'agent

- Premier prompt = lecture seule : « décris l'architecture, liste les commandes, ne modifie
  rien ». Comparer sa description à l'audit.

- Deuxième prompt = changement minuscule et visible (titre de page) pour prouver la chaîne
  import → preview → push.

- Vérifier le diff du premier push : reformattage massif, lockfile régénéré, fichiers
  supprimés = stop, on cadre l'agent.

## Accès et permissions

- Token GitHub au périmètre minimal : un seul repo, pas l'organisation entière.

- Révoquer l'accès du builder dès que le projet migre en production propre.

## Exemple concret

Exemple : importer le site concours d'éloquence (Next.js + Neon) dans un builder pour
  refaire la page d'accueil : branche builder/refonte-accueil, audit local d'abord (build
  OK, aucun secret, SASPay en variables), premier diff limité à la page visée.

## Pièges à éviter

- Importer main directement et laisser l'agent pousser dessus sans revue.

- Importer un repo contenant un .env commité : le secret part dans le cloud du builder.

- Choisir la branche la plus récente sans vérifier qu'elle build.

## Critères d'acceptation

- [ ] Audit écrit avant import ; branche dédiée importée, main protégée.

- [ ] Premier diff relu ligne par ligne ; preview fonctionnelle.

- [ ] Accès GitHub minimal et révocable documenté.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

