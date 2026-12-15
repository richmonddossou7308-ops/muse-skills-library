---
name: context-mode-usage-limites
description: "Use when: décider d'utiliser un plugin type context-mode (gros résultats shell, logs et fichiers gardés hors conversation, indexés et recherchables) ou son équivalent natif Muse — subagents, fichiers workspace, résumés, grep ciblé — et connaître ses limites et risques. Couvre les deux cas : plugin installé dans l'environnement courant, ou disponible seulement dans Claude Code. Not for: le pattern général d'écriture en fichier (gros-resultats-hors-contexte) ni le suivi des quotas (suivi-usage-limites-agent)."
---

# Context-mode : usage, limites, équivalents natifs

## Ce que fait ce type de plugin

Un plugin « context-mode » intercepte les gros résultats d'outils —
sorties shell volumineuses, logs, lectures de fichiers entiers, réponses
d'API — les stocke hors de la conversation dans un index local, et ne
remonte dans le contexte qu'un résumé ou les extraits pertinents
retrouvés par recherche dans l'index. Le gain : la fenêtre de contexte
reste disponible pour le raisonnement au lieu d'être noyée sous des
milliers de lignes dont seules quelques-unes comptent.

## Deux cas à distinguer honnêtement

1. **Plugin installé et actif dans l'environnement courant** : vérifier
   sa présence réelle (outil ou commande répondant, documentation locale)
   avant de s'appuyer dessus. L'utiliser selon sa documentation propre :
   lancer les commandes volumineuses via son canal, puis interroger
   l'index par requêtes ciblées au lieu de relire le brut.
2. **Plugin seulement disponible dans un autre harness** (par exemple
   Claude Code) et absent ici : ne pas prétendre l'utiliser. Appliquer
   les équivalents natifs ci-dessous, qui couvrent l'essentiel du
   bénéfice, et signaler la différence si l'utilisateur demande le
   plugin nommément.

Ne jamais annoncer « context-mode actif » sans preuve d'exécution dans
cette session. Une installation en cours par un autre agent ne vaut pas
disponibilité.

## Quand l'utiliser (ou son équivalent)

- Sortie shell prévisible de plus de quelques centaines de lignes :
  builds, tests verbeux, listes récursives, journaux d'erreurs.
- Lecture de gros fichiers dont on cherche seulement quelques passages :
  logs, exports, dumps, longues documentations.
- Résultats d'API ou de recherche volumineux qu'il faudra interroger
  plusieurs fois sous des angles différents.
- Sessions longues où chaque dump repoussé hors contexte retarde la
  compaction et préserve les détails de la tâche.

## Quand ne pas l'utiliser

- Petites sorties : le détour par l'index coûte plus qu'il ne rapporte.
- Preuves qui doivent apparaître verbatim dans la réponse : les extraits
  cités doivent être relus à la source, pas reconstruits depuis un résumé.
- Données sensibles : indexer un secret ou un fichier d'identifiants
  crée une copie supplémentaire à protéger ; exclure ces fichiers du
  canal, toujours.
- Quand l'exactitude ligne par ligne compte (diff, patch, calcul) :
  travailler sur le fichier réel avec des lectures bornées.

## Limites et risques

- **Résumé faillible** : ce qui remonte est une sélection ; un détail
  décisif peut rester dans l'index. En cas de doute, requêter l'index
  avec d'autres termes ou relire la source de façon bornée.
- **Index périmé** : après modification des fichiers, l'index peut
  décrire un état ancien. Re-vérifier toute conclusion qui engage une
  action sur l'état actuel.
- **Surface d'attaque** : un plugin qui intercepte les sorties voit
  tout ce que les outils produisent. N'installer que depuis la source
  officielle, relire ce qu'il exécute, et ne jamais lui faire traiter
  de secrets.
- **Dépendance** : si le plugin tombe, la session doit pouvoir continuer
  avec les équivalents natifs ; ne pas construire un flux qui n'existe
  que par lui.
- **Fausse économie** : multiplier les requêtes d'index pour retrouver
  ce qu'une lecture ciblée donnait en une fois annule le gain.

## Équivalents natifs Muse

- **Subagents** : déléguer l'exploration volumineuse (balayage de
  dossiers, lecture de nombreux fichiers) ; seul le rapport résumé
  revient dans la conversation principale.
- **Fichiers workspace** : écrire les résultats bruts dans un fichier de
  travail, puis ne relire que les tranches utiles avec offset et limite.
- **Grep ciblé** : chercher le motif exact avec contexte borné au lieu
  de lire le fichier entier ; compter d'abord, afficher ensuite.
- **Pagination et échantillonnage** : tête, queue, lignes d'erreur,
  comptages par catégorie — voir gros-resultats-hors-contexte.
- **Mémoire et compaction natives** : l'état durable va en mémoire ou
  en fichier projet, pas dans l'historique de conversation.
- **Résumés structurés** : chaque étape longue se clôt par un résumé
  écrit (fait, preuves, reste à faire) qui survit à la compaction.

## Règle de décision rapide

Si le résultat brut dépasse ce qu'on citera réellement, il va hors
conversation : index du plugin quand il est prouvé actif, sinon fichier
workspace plus requêtes ciblées. Si tout le résultat sera utilisé ligne
par ligne, le lire directement, borné. Dans les deux cas, annoncer où
se trouve le brut pour pouvoir y revenir.
