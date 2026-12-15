# Verity (Codacy) — état local, 12 déc. 2026

- Paquet officiel npm `@codacy/verity-cli` 0.39.0 (homepage verity.md,
  Node ≥ 20), installé en préfixe local : `node_modules/.bin/verity`.
  Taille totale du dossier : 35 Mo. Licence propriétaire
  (Qamine Portugal, S.A., voir `node_modules/@codacy/verity-cli/LICENSE`).
- Testé sur cette machine Linux : `verity --version` → 0.39.0,
  `--help` OK, `verity doctor` OK (Node 24.22.1 ✓, git 2.43.0 ✓,
  analysis-cli 0.29.0 embarqué ✓, Claude Code absent, Lean absent).
  `verity status` → aucun token (aucun compte créé, aucune connexion).
- **Limites bloquantes ici** : Linux officiellement non supporté
  (macOS/Windows seulement, doc quickstart/troubleshooting) et Claude
  Code absent — aucune revue réelle possible sur cette machine.
  `verity init` volontairement NON lancé (contacterait le service
  Verity, câblerait des hooks Claude Code, téléchargerait Trivy DB +
  Lean 4 ~800 Mo).
- Pour l'activer vraiment : machine macOS/Windows + Claude Code, puis
  plugin `/plugin marketplace add codacy/verity` +
  `/plugin install verity@verity`, ou `npm install -g @codacy/verity-cli
  && verity init`. Plan Free 0 $, sans carte, connexion GitHub optionnelle.
- Skill associée : `~/workspace/custom-skills/verity-codacy-agent-review/`
  (prix, limites, commandes, sources officielles).
