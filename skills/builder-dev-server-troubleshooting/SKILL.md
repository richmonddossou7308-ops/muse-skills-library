---
name: builder-dev-server-troubleshooting
description: "Use when: the builder preview is blank, the dev server crashed, HMR loops or ports conflict, and you must diagnose from logs without burning tokens. Not for: debugging application business logic or local IDE setup."
---

# Builder IA — dev server en panne dans le builder

Preview blanche, serveur qui redémarre en boucle, port déjà pris : dans un builder, chaque
  tentative de réparation par prompt consomme des tokens et peut aggraver. On diagnostique
  d'abord avec les journaux, on répare ensuite en un geste ciblé.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Lire avant de prompter

- Journaux du dev server : première erreur, pas la dernière ; une erreur de syntaxe ou
  d'import explique souvent tout l'écran blanc.

- Vérifier : processus vivant ? port attendu ? variables manquantes au démarrage ?
  dépendance installée ?

- Comparer avec le dernier checkpoint sain : qu'est-ce qui a changé depuis (diff) ?

## Causes fréquentes et gestes

- Port occupé par un ancien serveur : arrêter le processus fantôme, relancer proprement.

- Lockfile et node_modules désynchronisés après pull : réinstaller depuis le lockfile, pas
  supprimer le lockfile.

- Variable manquante : la déclarer dans le builder (nom exact, environnement dev),
  redémarrer.

- Boucle HMR/rechargement : chercher un effet qui écrit un fichier surveillé ou un état qui
  se régénère sans fin.

- Quota workspace épuisé ou machine hibernée : ce n'est pas un bug de code, vérifier le
  compteur d'heures avant de tout réécrire.

## Ne pas aggraver

- Un seul changement à la fois, checkpoint avant les réparations structurelles.

- Si l'agent propose de régénérer la page entière pour une erreur d'import, refuser et
  cibler l'erreur.

- Consigner la panne et le geste qui l'a résolue dans NOTES-PROJET.md.

## Exemple concret

Exemple : preview blanche après pull d'une correction Muse. Journal : module introuvable,
  le pull a ajouté une dépendance. Réinstallation depuis le lockfile, redémarrage, preview
  revenue — zéro token de régénération dépensé.

## Pièges à éviter

- Prompter « répare tout » sans lire les journaux.

- Supprimer node_modules et le lockfile au hasard.

- Confondre quota épuisé et bug applicatif.

## Critères d'acceptation

- [ ] Cause identifiée dans les journaux avant réparation.

- [ ] Un geste ciblé, preview revenue, diff de réparation minimal.

- [ ] Panne consignée pour la prochaine fois.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

