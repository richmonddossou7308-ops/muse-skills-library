---
name: feature-dev
description: Structured seven-phase feature development workflow from Anthropic's official feature-dev plugin (claude-plugins-official), adapted as a guide for Muse — discovery, codebase exploration, clarifying questions, architecture design, implementation, quality review, summary. The original plugin files (command + 3 agents + README) are copied under commands/, agents/ and README-upstream.md.
---

# Feature Development (guide adapté du plugin officiel Anthropic)

Ce dossier adapte le plugin `feature-dev` du marketplace officiel Anthropic (`anthropics/claude-plugins-official`, version 1.0.1, auteur Sid Bidasaria). Le plugin d'origine n'a pas de `SKILL.md` : c'est une commande `/feature-dev` + 3 agents. La méthode ci-dessous résume fidèlement la commande (`commands/feature-dev.md`) et le README amont (`README-upstream.md`) ; rien n'a été inventé au-delà de ces fichiers. Les agents d'origine sont copiés tels quels sous `agents/` (leurs descriptions et outils citent Claude Code ; dans Muse, leurs rôles sont repris par l'agent, pas exécutés comme sous-agents Claude Code).

## Principe

Ne pas sauter directement dans le code. Comprendre la base de code, poser les questions, concevoir l'architecture, puis implémenter — et relire la qualité après. Suivre les phases dans l'ordre, avec un arrêt pour les réponses de l'utilisateur avant la conception, et une approbation explicite avant l'implémentation.

## Les 7 phases (d'après `commands/feature-dev.md`)

### Phase 1 — Discovery
Comprendre ce qu'il faut construire : quel problème, que doit faire la fonctionnalité, quelles contraintes. Créer une liste de tâches avec toutes les phases. Si la demande est floue, demander (problème, comportement attendu, contraintes), puis résumer la compréhension et la faire confirmer.

### Phase 2 — Codebase Exploration
Comprendre le code existant aux niveaux haut et bas. Lancer 2-3 explorations en parallèle, chacune sur un angle différent (fonctionnalités similaires, architecture globale, implémentation actuelle, patterns UI, tests, points d'extension), chacune rendant une liste de 5-10 fichiers clés à lire. Lire ensuite ces fichiers pour construire une compréhension profonde, puis présenter un résumé des découvertes et des patterns.

### Phase 3 — Clarifying Questions (NE PAS SAUTER)
Relever tout ce qui est sous-spécifié : cas limites, gestion d'erreurs, points d'intégration, limites de périmètre, préférences de conception, compatibilité ascendante, besoins de performance. Présenter toutes les questions dans une liste claire et **attendre les réponses avant de concevoir**. Si l'utilisateur dit « comme tu veux », proposer une recommandation et obtenir une confirmation explicite.

### Phase 4 — Architecture Design
Concevoir 2-3 approches avec des compromis différents : changements minimaux (plus petit changement, réutilisation maximale), architecture propre (maintenabilité, abstractions élégantes), équilibre pragmatique (vitesse + qualité). Présenter un résumé de chaque approche, un tableau des compromis, une recommandation argumentée et les différences concrètes d'implémentation. **Demander à l'utilisateur quelle approche il préfère.**

### Phase 5 — Implementation
**NE PAS COMMENCER SANS L'APPROBATION EXPLICITE DE L'UTILISATEUR.** Lire tous les fichiers pertinents identifiés avant, implémenter en suivant l'architecture choisie et les conventions de la base de code, écrire du code propre et documenté, mettre à jour la liste de tâches.

### Phase 6 — Quality Review
Relire le code sous 3 angles en parallèle : simplicité/DRY/élégance ; bugs et exactitude fonctionnelle ; conventions et abstractions du projet. Consolider les constats, identifier les problèmes les plus graves à corriger, **les présenter à l'utilisateur et lui demander quoi faire** (corriger maintenant, plus tard, ou laisser tel quel), puis agir selon sa décision.

### Phase 7 — Summary
Marquer toutes les tâches comme terminées et résumer : ce qui a été construit, les décisions clés, les fichiers modifiés, les prochaines étapes suggérées.

## Les 3 agents d'origine (copiés sous `agents/`)

- **code-explorer** : analyse en profondeur une fonctionnalité existante en traçant les chemins d'exécution (points d'entrée, flux de données, couches d'architecture, dépendances) et rend la liste des fichiers essentiels à lire.
- **code-architect** : conçoit l'architecture d'une fonctionnalité à partir des patterns de la base de code et rend un plan complet (décisions, composants, fichiers à créer/modifier, flux de données, ordre de construction).
- **code-reviewer** : relit le code (par défaut les changements non stagés de `git diff`) pour détecter bugs, erreurs de logique, vulnérabilités et écarts aux règles du projet, avec un filtre par confiance (ne rapporter que les problèmes à haute confiance).

## Quand l'utiliser / ne pas l'utiliser

- **Utiliser pour :** une nouvelle fonctionnalité qui touche plusieurs fichiers, qui demande des décisions d'architecture, une intégration complexe, ou des exigences floues.
- **Ne pas utiliser pour :** une correction d'un bug d'une ligne, un changement trivial, une tâche simple et bien définie, un correctif urgent.

## Limites de l'adaptation

- Dans Muse, il n'y a pas de commande `/feature-dev` ni d'agents Claude Code : les phases sont suivies par l'agent dans la conversation, et les rôles des 3 agents sont repris comme des angles d'analyse, pas comme des sous-agents séparés.
- Le plugin suppose un dépôt git et une base de code existante à explorer.
