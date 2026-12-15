---
name: verity-codacy-agent-review
description: "Use when setting up or evaluating Verity by Codacy (verity.md), the independent quality/security/intent gate that reviews a coding agent's work at turn, commit and push inside Claude Code. Not for Codacy platform PR analysis, generic code review without Verity, or Linux machines (unsupported yet)."
---

# Verity (Codacy) — revue indépendante des agents de code

Verity (https://verity.md/, éditeur Codacy, licence propriétaire
Qamine Portugal, S.A.) est une porte qualité indépendante pour code écrit
par un agent IA : un modèle différent de celui qui écrit relit chaque tour,
commit et push **avant** la Pull Request, avec analyse statique
déterministe en dessous (Trivy via `@codacy/analysis-cli` embarqué ;
ESLint/Semgrep et 30+ outils cités sur la page AI-info). Trois lentilles :
sécurité (OWASP Top 10, secrets, supply chain), qualité (bugs, types,
tests) et intention (le code fait-il ce qui a été demandé). Verdict
PASS / WARN / FAIL contre un « Standard » partagé du projet ; sur FAIL,
l'agent corrige, plafonné à 2 itérations. S'y ajoutent une mémoire projet
en Markdown versionné dans le repo (`.verity/memory/`, compatible
Obsidian) et le suivi des tokens/coûts par modèle, session et agent.
Vérification formelle au push : modèle formel d'une fonction risquée,
recherche de la séquence qui casse la règle, rejeu sur le vrai code ;
seul un échec reproductible bloque le push.

Marketing à corriger : « 2× plus de vrais bugs » et « −45 % de mauvaises
PR » viennent du benchmark interne de Codacy (23 tâches, effort maximal,
modèle PR de comparaison nommé sur la page) — pas d'une étude
indépendante. Les citer comme chiffres éditeur, jamais comme faits.

## Prérequis réels (doc officielle, vérifiés 12 déc. 2026)

- **macOS ou Windows uniquement — Linux non supporté** (quickstart +
  troubleshooting officiels). Sur Windows, git = Git for Windows ; Trivy
  ne tourne pas sous Windows (analyse statique off, revue modèle seule).
- **Claude Code obligatoire aujourd'hui** : Verity s'installe comme ses
  skills et hooks. Codex, CI/CD, GitHub Agentic Workflows, AI Gateway :
  annoncés « Soon », pas live.
- Node.js 20+, git, un repo git. Remote `origin` sur GitHub = projet
  partagé équipe ; autre hébergeur ou aucun remote = « local project »
  (revue IA pour soi seul, pas d'app GitHub requise).
- Compte : aucun compte Codacy requis. Connexion GitHub **optionnelle**
  (device flow, valable 90 jours, couvre tous les repos inscriptibles) :
  sans elle la porte tourne en local mais rien n'est enregistré — pas
  d'historique, pas de mémoire, pas de dashboard. L'app GitHub ne lit que
  l'e-mail et les métadonnées de repo, pas le code sur GitHub.
- Confidentialité annoncée : session lue sur la machine ; sortent les
  fichiers relus et des faits sur les commandes (programme, sous-commande,
  succès/échec, jamais les valeurs d'arguments). Code analysé en mémoire
  puis supprimé, non stocké.
- Aucun filigrane (outil dev, sans rapport). Pas d'API/MCP public
  documenté : CLI + plugin Claude Code + dashboard web seulement.

## Prix (verity.md/pricing, USD, par membre pas par agent)

- **Free : 0 $ pour toujours, 1 personne, sans carte.** Revues commit+push
  10/session · 25/semaine ; revues de tour 60/session · 300/semaine ;
  1 vérification formelle/session. Session = fenêtre fixe de 6 h
  (00/06/12/18 UTC), semaine reset lundi 00:00 UTC, seules les revues
  terminées comptent.
- **Pro : 40 $/membre/mois** (400 $/an) : 60·300 commit+push, 200·1000
  tours, vérification formelle incluse, connaissance org cross-repos,
  limites hebdo mutualisées, une facture.
- **Fleet : 200 $/membre/mois** (2 000 $/an) : 5× toutes les limites Pro.
- **Enterprise** : 50+ devs, SSO/SCIM, audit log, tarifs contrat.
  Remise bundle pour clients Codacy (sur devis).
- Dépassement Pro/Fleet, off par défaut, plafond mensuel admin :
  20 ¢ par revue commit+push, 2 ¢ par revue de tour.

## Installation (deux voies officielles, même porte)

Plugin Claude Code (voie courte, CLI épinglé embarqué) :

```
/plugin marketplace add codacy/verity
/plugin install verity@verity
/verity:init        # dans le projet
```

CLI global (aussi ce qu'utilise la CI) :

```bash
npm install -g @codacy/verity-cli && verity init
```

`verity init` = tout le setup : vérifie Node/git/Claude Code, copie les
8 skills `/verity-*` dans `.claude/skills/`, câble les hooks dans
`.claude/settings.json`, propose la connexion GitHub (`s` pour sauter),
écrit le Standard (celui de l'équipe s'il existe, sinon packs de règles
adaptés à la stack, + règles projet si on envoie le profil du repo —
sans code source, lisible avant envoi dans `.verity/repo-profile.json`),
crée `.verity/`, `VERITY.md`, le bloc géré dans `CLAUDE.md`, ajuste
`.gitignore`, migre un ancien `.gate/`. Moments par défaut : tour +
commit + push (`verity config moments turn,commit,push` pour changer).
Téléchargements de fond au premier init : base de vulnérabilités Trivy et
Lean 4 (~800 Mo annoncés). Redémarrer Claude Code après init (hooks lus
au démarrage). « Not finished » + exit 1 = aucun Standard utilisable.
Init est ré-exécutable sans perdre les réponses ; `--yes` ne demande
rien (pas de connexion sauf si déjà connecté, pas de profil envoyé).
Ancien nom marketplace `codacy` (≤ 0.32.1) : désinstaller
`verity@codacy` puis réinstaller en `verity@verity`, sinon plus de MAJ.

Fichiers à committer : `.verity/standard.yaml`, `.verity/memory/`,
`.claude/settings.json`, `.claude/skills/verity-*/`, `VERITY.md`,
`CLAUDE.md`. Machine-locaux : `.verity/setup.json`,
`.verity/static-analysis.json`, `~/.verity/credentials` (0600).

## Commandes utiles

```bash
verity --version        # version installée
verity doctor           # prérequis, hooks, ce qui manque, quoi lancer
verity status           # compte, Standard, moments, verdicts ouverts
verity hooks check      # câblage hooks effectif
verity config moments turn,commit,push
verity login            # reconnexion GitHub (device flow, headless OK)
verity standard generate  # règles projet depuis le profil du repo
verity usage            # limites du plan et consommation session/semaine
npm install -g @codacy/verity-cli@latest   # MAJ CLI ; puis init --force
                                            # si les skills ont changé
```

Dans Claude Code : `/verity-setup` confronte les règles au code et amorce
la base de connaissance depuis README/`CLAUDE.md`. Dashboard :
verity.md/login (Continue with GitHub) — sessions, runs, tâches, mémoire,
usage par repo lisible.

## État sur la machine Muse (12 déc. 2026)

CLI officiel `@codacy/verity-cli` 0.39.0 installé en local sous
`~/workspace/tools/verity/` (35 Mo avec dépendances, licence propriétaire
dans le paquet) : `--version`, `--help` et `doctor` tournent sous Linux,
mais **Linux n'est pas supporté officiellement et Claude Code est absent**
de cette machine — aucune revue réelle n'y est donc possible, et
`verity init` n'a pas été lancé (il contacterait le service et câblerait
des hooks Claude Code inexistants ici). Ne pas présenter Verity comme
actif sur cette machine. Usage concret pour l'utilisateur : pertinent
seulement s'il code avec Claude Code sur macOS/Windows (ex. sites
Next.js [boulangerie] / concours) pour attraper failles sécu et régressions
avant commit ; inutile pour vidéos, contenu et publication sociale.
Alternative immédiate ici : revue par sous-agent indépendant + analyse
statique locale (ESLint, Semgrep/Trivy si installés), sans compte.

## Sources officielles

- https://verity.md/ — produit, benchmark interne, plateformes
- https://verity.md/pricing — plans et limites chiffrées
- https://verity.md/ai-info — résumé structuré éditeur (nov. 2026)
- https://verity.md/docs/quickstart — prérequis, install, fichiers créés
- https://verity.md/docs/cli — référence des commandes
- https://verity.md/docs/troubleshooting — Linux non supporté, Windows
- npm : `@codacy/verity-cli` (homepage verity.md, Node ≥ 20)
