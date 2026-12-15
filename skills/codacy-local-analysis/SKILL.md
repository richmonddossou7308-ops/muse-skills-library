---
name: codacy-local-analysis
description: "Use when: analyser localement la qualité et la sécurité d'un dépôt (Next.js/TypeScript, Python…) avec Codacy Analysis CLI avant un déploiement Vercel, sans compte ni clé (plan Developer gratuit, Node.js >= 20 + git requis, analyseurs téléchargés au premier run). Not for: tableau de bord cloud, revue de PR, quality gates ou upload de résultats — voir codacy-cloud-review (compte + token requis, Team 18 $/dev/mois en annuel)."
---

# Codacy — analyse locale (gratuite, sans compte)

Codacy est une plateforme de qualité et de sécurité de code (SAST, secrets
codés en dur, dépendances vulnérables/SCA, complexité, duplications,
49 langages côté cloud). Le plan **Developer est gratuit pour toujours** et
couvre l'analyse **locale** (extension IDE Guardrails, CLI, agents) ; il ne
donne ni tableau de bord cloud, ni commentaires de PR, ni quality gates.
Vérifié le 12 déc. 2026 sur https://www.codacy.com/pricing et
https://docs.codacy.com/codacy-analysis-cli/ .

## Installation sur cette machine (déjà faite)

- Paquet officiel npm `@codacy/analysis-cli` **0.36.0, licence MIT**,
  installé sous `~/workspace/tools/codacy/` (pas en global).
- Commande : `~/workspace/tools/codacy/bin/codacy-analysis`
  (wrapper qui confine `HOME` dans `tools/codacy/home` pour que les
  analyseurs téléchargés dans `~/.codacy` restent comptabilisés là).
- Prérequis officiels : **Node.js ≥ 20 et git**. Ni Java ni Docker pour
  l'analyse de code locale (l'ancien `codacy-analysis-cli` Java/Docker avec
  project token est dépassé ; ne pas l'installer).
- Aucun compte, aucun token, aucun envoi de code : « Local analysis works
  without authentication » (doc officielle). Un token ne sert qu'à
  `init --remote` (récupérer la config cloud) et `upload` — ne jamais lancer
  ces commandes sans décision explicite de l'utilisateur.

## Workflow (projets Next.js : [boulangerie], concours d'éloquence)

```bash
cd <depot>
# 1. Une fois par dépôt : détecte langages/frameworks, écrit .codacy/codacy.config.json
~/workspace/tools/codacy/bin/codacy-analysis init --auto
#    Variante resserrée si trop de bruit : init --auto Critical,High,Security

# 2. Premier run : télécharge les analyseurs manquants (ESLint 9, Ruff,
#    Opengrep/Semgrep, Bandit, Lizard… selon la stack), puis analyse.
#    RAM de cette VM limitée : limiter le parallélisme.
#    ATTENTION : toujours passer un chemin (« . ») — mesuré le 12 déc. 2026,
#    `analyze` sans argument n'a analysé aucun fichier (0 outil, 0 issue).
~/workspace/tools/codacy/bin/codacy-analysis analyze . --install-dependencies --parallel-tools 2

# 3. Runs suivants, ciblés (rapides, avant commit / avant déploiement Vercel)
~/workspace/tools/codacy/bin/codacy-analysis analyze --staged          # fichiers indexés
~/workspace/tools/codacy/bin/codacy-analysis analyze --diff            # vs branche par défaut
~/workspace/tools/codacy/bin/codacy-analysis analyze "src/**/*.ts"     # glob (quoter !)
~/workspace/tools/codacy/bin/codacy-analysis analyze --tool ESLint9    # un seul outil (IDs via `info`)

# 4. Sorties machine + complexité
~/workspace/tools/codacy/bin/codacy-analysis analyze --output-format json --output codacy.json
~/workspace/tools/codacy/bin/codacy-analysis analyze --output-format sarif --output results.sarif
~/workspace/tools/codacy/bin/codacy-analysis complexity --diff

# 5. Corrections automatiques sûres uniquement, puis relancer l'analyse
~/workspace/tools/codacy/bin/codacy-analysis analyze --fix
```

Codes de sortie : `0` aucun problème, `1` problèmes trouvés (utilisable en
gate pré-déploiement), `2` flags invalides.

## Règles de triage

1. Prioriser : secrets codés en dur et SAST critiques/hauts, puis SCA
   (dépendances vulnérables), puis qualité/complexité. Ne jamais « corriger »
   un secret en le déplaçant dans un autre fichier versionné : le sortir du
   code (variable d'environnement) et signaler qu'il doit être révoqué/roté
   par l'utilisateur.
2. `--fix` n'applique que les correctifs marqués sûrs ; `--unsafe-fixes`
   peut changer le comportement : relire le diff avant tout commit.
3. Bruit : exclure les dossiers générés (`.next/`, `node_modules/`, builds)
   via `exclude_paths` dans `.codacy.yaml`, puis `update-config` (éditer
   `.codacy.yaml` seul ne suffit pas). Valider avec
   `validate-configuration`.
4. Fichiers > 150 Ko ignorés par défaut (listés dans la sortie) ;
   `--max-file-size 1MB` si nécessaire. Les manifestes/lockfiles sont
   toujours analysés.
5. Un outil indisponible est signalé et l'analyse continue :
   `--inspect` pour voir ce qui manque sans analyser, `info` pour la table
   des analyseurs (nom, ID, version, installé ou non).
6. Après un changement de stack : `update-config` (incrémental, conserve
   les patterns désactivés) ; `--reset` régénère tout.
7. Ne pas committer `.codacy/generated/` (déjà ignoré par
   `.codacy/.gitignore`) ; committer `codacy.config.json` +
   `codacy.config.baseline.json` si l'équipe doit partager la config, ou
   ignorer tout `.codacy/` pour un usage purement local.

## Limites honnêtes

- Le gratuit local ne remplace ni la revue de PR cloud, ni le suivi de
  couverture, ni les gates de merge : c'est le plan Team (voir
  codacy-cloud-review).
- Premier run mesuré sur cette VM (mini-projet Next.js/React + Python,
  12 déc. 2026) : installation des 11 analyseurs en 7 min 33,
  **1,6 Go** sous `tools/codacy/` après purge des caches ; analyse
  complète ensuite 2 min 07, dont ~2 min pour Trivy (SCA) qui télécharge
  une base de vulnérabilités de **1,9 Go** dans `home/.codacy/cache/trivy`
  — supprimer ce cache après usage sur cette VM (il se re-télécharge), ou
  retirer Trivy de la config si le SCA n'est pas requis. Ensuite cibler
  `--staged`/`--diff` ou `--tool`.
- Sans `tsconfig.json`, les règles ESLint « type-aware » ne tournent pas
  (erreur signalée, le reste de l'analyse continue).
- Les résultats sont ceux d'outils open source orchestrés (ESLint, Ruff,
  Opengrep…) : faux positifs possibles, toujours vérifier le code avant de
  modifier.
- `container-scan` (Trivy) exige un daemon Docker pour lire les images
  locales : Docker est absent de cette VM, ne pas le promettre ici.

## Sources officielles

- https://www.codacy.com/pricing — plans et limites
- https://docs.codacy.com/codacy-analysis-cli/ — CLI locale, sans compte
- https://docs.codacy.com/codacy-skills/ — skills officielles MIT
  (codacy/codacy-skills) ; cette skill-ci est une rédaction originale
  adaptée à cette machine, pas une copie.
