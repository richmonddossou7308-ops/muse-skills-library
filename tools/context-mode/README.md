# context-mode 2.2.17 — installé local, non branché à un agent (13 déc. 2026)

- Source officielle : https://github.com/mksglu/context-mode — paquet npm `context-mode@2.2.17` (12 déc. 2026), licence Elastic-2.0 (source-available, gratuit usage perso/pro, pas d'offre hébergée concurrente).
- Installé ici : `app/node_modules/context-mode/` (6,9 Mo, zéro dépendance npm, aucun script d'installation, `--ignore-scripts`). Audit : `audit/context-mode-2.2.17.tgz` + extraction.
- NON fait volontairement : aucun `context-mode setup`, aucun branchement Codex/Claude Code, aucun compte Gateway (service hébergé payant séparé, `npx @context-mode/cli` ≠ plugin).
- Test réel MCP stdio (HOME temporaire) : initialize OK, 9 outils ctx_*, ctx_execute JS (somme 4999950000, 19 B retournés), ctx_index + ctx_search mot-clef retrouvés, DB SQLite créée sous $HOME/.context-mode/projects/<hash>/context.db, 0,49 s total.
- Machine : `claude` ABSENT, `codex` 0.164.0-alpha.9 présent, Node v24.22.1 (requis >=24.15.0 OK).
- Muse n'est pas dans les 11 agents supportés : aucun effet automatique sur les conversations Muse. Utile si Claude Code installé un jour, ou branchement Codex sur décision explicite.
- Risque principal : « sandbox » = sortie hors contexte, PAS isolation sécurité : le code ctx_execute tourne comme l'utilisateur (fichiers, réseau, env sauf preload). Garder les permissions de l'agent hôte.
