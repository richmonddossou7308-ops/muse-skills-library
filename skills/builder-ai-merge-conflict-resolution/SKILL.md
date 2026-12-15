---
name: builder-ai-merge-conflict-resolution
description: "Use when: an AI builder and a human (or two agents) edited the same files and Git reports conflicts, especially generated files, lockfiles and reformatted code. Not for: generic Git conflict theory on hand-written code only."
---

# Builder IA — conflits de fusion générés par l'IA

Les conflits « IA contre humain » ont une signature : l'agent reformate tout un fichier
  pendant que l'humain corrige trois lignes, le lockfile diverge des deux côtés, les
  composants générés sont régénérés avec d'autres noms. Résoudre au hasard (tout garder
  d'un côté) réintroduit les bugs que l'autre côté avait corrigés. On résout par
  intention, fichier par fichier.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Classer les fichiers en conflit

- Code métier écrit à la main : résolution sémantique, comprendre l'intention des deux
  côtés.

- Lockfiles (package-lock.json, pnpm-lock.yaml) : ne jamais fusionner à la main ; prendre
  une version, réinstaller, régénérer le lockfile, vérifier le build.

- Fichiers générés (types, clients API, CSS compilé) : régénérer depuis la source fusionnée
  plutôt que fusionner le produit.

- Reformatage global de l'agent : accepter le formatage d'un côté, réappliquer les
  corrections métier de l'autre par-dessus.

## Méthode par fichier

- Lire les deux versions et le commit d'origine de chacune (git log/blame) : qui voulait
  quoi ?

- Écrire la version fusionnée à la main ou demander à l'agent avec les deux intentions
  explicitées, puis relire.

- Marquer résolu, lancer build + tests du périmètre touché avant de passer au fichier
  suivant.

- Ne jamais laisser de marqueurs de conflit (<<<<<<<) : grep de contrôle avant commit.

## Prévenir plutôt que guérir

- Petites branches courtes, pull fréquent, un seul auteur par fichier à la fois.

- Interdire à l'agent les reformattages globaux non demandés ; un formateur unique
  (Prettier) configuré dans le repo, utilisé des deux côtés.

- Checkpoint avant les prompts qui régénèrent des pages entières.

## Exemple concret

Exemple : Muse corrige le débordement du titre [boulangerie] sur GitHub pendant que l'agent
  builder régénère la page d'accueil. Conflit sur page.tsx : on garde la structure de
  l'agent, on réapplique la classe de containment de Muse, on vérifie en preview mobile
  360 px qu'aucun texte ne déborde.

## Pièges à éviter

- « Garder ma version » sur tout le lot pour aller vite.

- Fusionner un lockfile à la main et obtenir des dépendances incohérentes.

- Laisser l'agent résoudre seul sans relire : il choisit souvent la version la plus récente,
  pas la plus juste.

## Critères d'acceptation

- [ ] Chaque fichier résolu selon son type, intentions des deux côtés préservées.

- [ ] Build/tests verts, aucun marqueur de conflit restant.

- [ ] Cause racine notée et règle de prévention ajoutée au projet.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

