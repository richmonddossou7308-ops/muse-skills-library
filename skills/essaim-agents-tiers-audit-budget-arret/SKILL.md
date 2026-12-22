---
name: essaim-agents-tiers-audit-budget-arret
description: "Use when evaluating or trialling a third-party multi-agent swarm harness that installs into a coding agent (queen/worker agents, hooks, MCP server, daemon/background workers, shared vector memory, federation): what init writes into the project, which API keys and token budgets it burns, unsandboxed hook/plugin code, persistent memory and cross-machine data flow, and whether the host agent's native subagents already cover it. Not for designing your own multi-agent architecture (see multi-agent-patterns), not for auditing a single Claude Code mod (see mods-claude-code-audit-avant-chargement), and never to install an unpinned latest package without reading it first."
---

# Essaim d'agents tiers : auditer avant de lui donner le projet

## Principe
Un harness d'essaim n'est pas une skill : c'est une couche d'exécution qui
s'installe dans le projet (agents, hooks, serveur MCP, daemon, mémoire
persistante) et qui fait travailler des dizaines d'agents sur le forfait ou
les clés de l'utilisateur. Le nombre d'agents n'est pas un bénéfice en soi :
chaque agent supplémentaire coûte des tokens, du contexte et de la
coordination. On compare d'abord à ce que l'agent hôte fait déjà nativement
(sous-agents, mémoire, planification), et on n'ajoute la couche tierce que
pour un manque prouvé.

## Vérification avant tout essai
- **Ce que l'init écrit** : lister les fichiers et dossiers ajoutés ou
  modifiés (`.claude/`, mémoire locale, `CLAUDE.md`, settings, helpers) et
  vérifier qu'ils sont réversibles par un simple retrait, sans polluer le
  dépôt ni écraser les instructions existantes du projet.
- **Hooks et daemon** : les hooks tournent à chaque événement avec les droits
  de l'utilisateur, sans bac à sable ; les workers d'arrière-plan et boucles
  autonomes travaillent même quand personne ne regarde. Lire les scripts,
  pas seulement le README. Un installeur en une ligne qui enchaîne
  téléchargement et exécution, ou un paquet lancé en version « latest » sans
  épinglage, est refusé : version exacte, lue, puis installée.
- **Clés et coûts** : quels fournisseurs sont appelés, avec quelle clé
  (variable d'environnement, forfait de l'agent hôte, modèle local), et quel
  est le coût réel d'une tâche type mesuré avant/après. Les promesses
  d'économie de tokens de l'éditeur sont des affirmations, pas des mesures :
  exiger un compteur de budget avec plafond dur et alerte, pas seulement un
  tableau de bord.
- **Mémoire persistante** : ce qui est stocké entre sessions (trajectoires,
  embeddings, décisions), où, et comment l'effacer. Une mémoire qui apprend
  des erreurs ou des secrets les rejoue plus tard ; vérifier le filtrage des
  secrets avant écriture.
- **Fédération et réseau** : tout échange entre machines ou organisations est
  une sortie de données. Par défaut : désactivé. Activation seulement avec
  périmètre écrit, filtrage des données personnelles vérifié et journal
  d'audit lisible.
- **Compatibilité hôte** : un harness conçu pour Claude Code ou Codex ne
  s'installe pas dans un autre agent parce qu'il expose un MCP. Vérifier ce
  qui reste fonctionnel via MCP seul, sans les hooks ni les agents natifs de
  l'hôte d'origine.

## Essai encadré, si l'audit passe
1. **Projet jetable** : dépôt de test sans secret ni client, version épinglée,
   diff complet de l'init relu avant le premier lancement.
2. **Petit essaim d'abord** : 3 à 5 agents maximum, une tâche bornée avec
   critère de réussite vérifiable (tests qui passent, diff relu), jamais
   « 98 agents » d'emblée.
3. **Budget dur** : plafond tokens/coût par tâche et par jour, arrêt
   automatique au plafond, compteur visible pendant le run.
4. **Arrêt testé** : tuer le daemon, désactiver les hooks et retirer les
   fichiers d'init doit ramener le projet à son état d'avant ; le vérifier
   pendant l'essai, pas après adoption.
5. **Comparaison honnête** : même tâche avec les sous-agents natifs de
   l'hôte ; n'adopter que si le gain mesuré (temps, qualité, coût) dépasse
   le coût de la couche supplémentaire.

## Signaux d'arrêt définitif
- Hooks ou plugins illisibles, minifiés ou mis à jour silencieusement.
- Boucles autonomes sans plafond de budget ni bouton d'arrêt vérifié.
- Mémoire ou fédération impossibles à désactiver ou à effacer.
- Clés demandées dans le chat, le dépôt ou un fichier non protégé.
- Économies de tokens promises sans mesure reproductible sur ses propres
  tâches.
