---
name: openwhip-fouet-agent-securite
description: Use when evaluating or safely using OpenWhip-style novelty desktop overlays that turn the mouse cursor into a whip and send Ctrl-C plus an encouragement message to a coding agent such as Claude Code, especially for licence, keyboard-automation security, Linux X11/Wayland limits, and safer interrupt alternatives. Not for cursor effects in websites (blobity-cursor, oversized-cursor) nor for making an agent actually faster.
---

# OpenWhip : fouet de curseur, en sécurité

## Ce que c'est vraiment

OpenWhip (github.com/GitFrog1111/OpenWhip) est un gag de bureau Electron :
une icône dans la barre système fait apparaître un fouet en surimpression
transparente, et le coup de fouet envoie un **Ctrl-C** (interruption) suivi
d'un des 5 messages d'encouragement, par automation clavier, à la fenêtre
active — pensée pour Claude Code quand il est trop lent. Ce n'est ni un
plugin de l'agent, ni un accélérateur : interrompre ne rend aucun modèle
plus rapide, cela coupe le travail en cours.

## Vérifications avant tout usage

1. **Licence** : le dépôt ne contient aucun fichier LICENSE à la racine
   (vérifié le 15 déc. 2026). Code public ne veut pas dire libre de droits :
   usage personnel amusant oui, copie/redistribution commerciale non, tant
   qu'aucune licence n'est publiée. Un fork peut annoncer MIT, cela ne
   relicencie pas l'original.
2. **Automation clavier = pouvoir total** : un outil qui tape à ta place peut
   taper n'importe quoi dans n'importe quelle fenêtre. N'installer que depuis
   le dépôt officiel, relire `main.js`, `preload.js` et `package.json`
   (scripts d'installation npm) avant `npm install -g`, épingler la version.
3. **Token « écosystème officiel »** : le README promeut un jeton crypto avec
   adresse de contrat. Le traiter comme de la blague ou du piège, jamais
   comme un investissement ; ne rien acheter, ne connecter aucun portefeuille.
4. **Roadmap humoristique** : « crypto miner », « cease and desist » sont des
   blagues du README, mais elles rappellent de vérifier chaque mise à jour
   avant de l'installer : un gag populaire est une cible de reprise malveillante.

## Faisabilité par système

- **Windows / macOS** : annoncés fonctionnels d'emblée ; macOS exigera
  l'autorisation Accessibilité pour l'automation clavier.
- **Linux** : exige `xdotool`, donc session **X11**. Sous Wayland, xdotool ne
  peut pas injecter de touches dans les autres fenêtres : le fouet s'affiche
  mais le Ctrl-C ne part pas. Machine virtuelle sans écran (pas de DISPLAY,
  pas de barre système) : impossible à lancer, rien à tester.
- Le Ctrl-C part vers la **fenêtre au premier plan**, pas vers « Claude » :
  mauvais focus = interruption du mauvais programme, perte de saisie possible.

## Usage sûr si l'utilisateur insiste

1. Sauvegarder le travail de l'agent avant de fouetter : Ctrl-C peut laisser
   un fichier à moitié écrit ou une commande à moitié exécutée.
2. Mettre le terminal de l'agent au premier plan, vérifier le titre de fenêtre.
3. Un coup, puis relire l'état de l'agent avant de relancer une consigne
   courte et précise : c'est la consigne, pas le fouet, qui débloque.
4. Désinstaller après la blague si l'outil ne sert pas : `npm uninstall -g openwhip`.

## Alternatives qui marchent vraiment

- **Échap / Ctrl-C au clavier** : même interruption, zéro installation.
- **Consigne de recentrage** : « arrête, résume où tu en es, propose le plan
  en 3 étapes » débloque plus qu'un message d'encouragement aléatoire.
- **Limites de temps et de périmètre** dès le départ : tâche bornée, critères
  d'arrêt, point d'étape imposé.
- Pour un curseur ludique **dans un site**, voir blobity-cursor et
  oversized-cursor : autre sujet, aucun pouvoir clavier.

## Critère de réussite

L'utilisateur rit, aucun travail n'est perdu, aucune touche n'est partie dans
la mauvaise fenêtre, aucun token n'a été acheté, et l'outil est soit assumé
comme gag épinglé et relu, soit désinstallé.
