# Codacy — analyse locale gratuite (installé le 12 déc. 2026)

- Outil : `@codacy/analysis-cli` **0.36.0** (npm officiel, licence **MIT**),
  commande `bin/codacy-analysis`. Prérequis : Node.js ≥ 20 + git (présents).
  Ni Java, ni Docker, ni compte, ni token pour l'analyse locale.
- `HOME` est confiné dans `home/` par le wrapper : les analyseurs
  téléchargés au premier run (`--install-dependencies`) vivent dans
  `home/.codacy/` et restent comptabilisés ici.
- Usage : dans un dépôt, `codacy-analysis init --auto` une fois, puis
  `codacy-analysis analyze --install-dependencies --parallel-tools 2`,
  ensuite `--staged` / `--diff` avant commit ou déploiement Vercel.
  Codes de sortie : 0 = rien, 1 = problèmes, 2 = flags invalides.
- Plan Developer Codacy : gratuit pour toujours, local seulement.
  Cloud/PR/gates = plan Team 18 $/dev/mois (annuel), compte requis —
  ne pas créer de compte sans accord de l'utilisateur.
- Skills : `codacy-local-analysis`, `codacy-cloud-review`
  (~/workspace/custom-skills/, rédaction originale depuis la doc officielle).
- `test-projet/` : mini-projet Next.js/React + Python de preuve
  (init --auto : 11 outils, 522 patterns).
- Sources : https://www.codacy.com/pricing ·
  https://docs.codacy.com/codacy-analysis-cli/
- Preuve 12 déc. 2026 : `analyze . --install-dependencies` sur test-projet
  → 11 outils (ESLint 9.39.5, Ruff 0.16.8, Opengrep 1.33.1, Bandit 1.9.4,
  Pylint 4.0.8, Checkov 3.3.19, Trivy 0.74.0, Spectral, Prospector,
  Lizard, Jackson), 2 issues sécurité trouvées (Bandit B605 os.system,
  B307 eval), exit 1. `analyze` SANS chemin n'analyse rien : toujours « . ».
- Taille : 1,6 Go après purge. Trivy télécharge ~1,9 Go de base de
  vulnérabilités dans home/.codacy/cache/trivy : à supprimer après usage.
