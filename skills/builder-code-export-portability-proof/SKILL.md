---
name: builder-code-export-portability-proof
description: "Use when: exporting code from an AI builder and proving it runs outside it: fresh clone, install, build and run locally or on our Vercel. Not for: rewriting the app in another stack or auditing licences of dependencies."
---

# Builder IA — export du code et preuve de portabilité

« Vous pouvez exporter votre code » est une promesse marketing ; la portabilité est une
  preuve : un clone frais, une installation propre, un build qui passe et un site qui
  tourne sans le builder. Tant que cette preuve n'existe pas, le projet est prisonnier,
  quel que soit le discours. Chez Biela, les CGU attribuent le Generated Output à
  l'utilisateur (réserve §8.2 à relire) — encore faut-il pouvoir l'exécuter ailleurs.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Exporter complètement

- Code source, assets, schéma de base, liste des variables (noms), instructions de
  lancement. Un zip sans README ni lockfile est un export incomplet.

- Vérifier l'absence de dépendances cachées au builder : SDK propriétaire, fonctions
  hébergées chez lui, images servies depuis son CDN, auth maison.

- Pousser l'export sur GitHub (repo du client ou le nôtre) : c'est la copie de référence.

## Prouver, dans un environnement propre

- Clone frais dans un dossier vide sur la machine Muse (node/npm du registre d'outils),
  installation depuis le lockfile, build de production, lancement local.

- Parcourir les pages clés en local mobile : accueil, produit, panier, formulaire.

- Noter chaque écart : variable manquante, script absent, version Node, service externe à
  recréer. Corriger dans le repo, pas dans le builder seulement.

- Répéter la preuve à chaque jalon majeur, pas seulement à la sortie.

## Critères de portabilité

- Build vert sans compte builder, sans token du builder, sans son CDN.

- Temps de reprise mesuré : de clone à site local en moins d'une heure pour un site
  vitrine/boutique simple.

- README suffisant pour qu'un autre développeur reprenne sans nous appeler.

## Exemple concret

Exemple : export d'une boutique builder → clone local → build échoue : les images produits
  pointent sur le CDN du builder. Correction : images rapatriées dans le repo/stockage
  propre, nouvel export, build vert, preuve consignée avec date et hash du commit.

## Pièges à éviter

- Archiver le zip d'export sans jamais l'ouvrir.

- Découvrir à la sortie que l'auth ou les paiements dépendent d'un service du builder non
  exportable.

- Exporter le code mais pas les données (produits, commandes, clients).

## Critères d'acceptation

- [ ] Clone + install + build + run prouvés hors builder, datés.

- [ ] Dépendances cachées listées et éliminées ou assumées par écrit.

- [ ] Export poussé sur GitHub avec README de reprise.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

