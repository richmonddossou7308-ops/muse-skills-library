---
name: codacy-cloud-review
description: "Use when: l'utilisateur a (ou décide de créer) un compte Codacy et veut la revue de PR, les quality gates, la couverture, l'upload de résultats SARIF ou l'interrogation de Codacy Cloud via CLI/API/MCP (token API requis ; Team 18 $/dev/mois en annuel ou 21 $ en mensuel, jusqu'à 30 devs et 100 dépôts privés, gratuit pour l'open source, essai 14 jours sans carte ; Business sur devis au-delà). Not for: analyse locale sans compte — voir codacy-local-analysis (gratuit, déjà installé) ; ne jamais créer de compte ni saisir de token sans accord explicite."
---

# Codacy Cloud — ce que le gratuit local ne donne pas

Vérifié le 12 déc. 2026 sur https://www.codacy.com/pricing (et
https://radar.codacy.com/codacy/ pour les montants) :

| Plan | Prix | Périmètre |
|---|---|---|
| Developer | 0 $, gratuit pour toujours | Analyse **locale** IDE/CLI/agents seulement ; pas de cloud, pas de PR, pas de gates |
| Team | **18 $/dev/mois en annuel, 21 $ en mensuel** | Jusqu'à **30 développeurs** et **100 dépôts privés**, lignes de code illimitées, 49 langages, intégration GitHub/GitLab/Bitbucket Cloud, AI Reviewer, merge gates, couverture, Jira/Slack ; **gratuit pour les projets open source** ; essai 14 jours sans carte |
| Business | Sur devis (contacter les ventes) | > 30 devs ou > 100 dépôts privés, DAST, scan de conteneurs, licence scanning, re-scans SCA quotidiens, SSO/SAML, audit logs, CSM dédié |

Un siège est requis pour **chaque contributeur git** qui committe dans un
dépôt privé ajouté à Codacy. Après l'essai de 14 jours, les dépôts privés
exigent un plan payant ; les dépôts publics restent gratuits (plan
open source). Hébergeurs supportés : GitHub Cloud, GitLab Cloud,
Bitbucket Cloud uniquement (pas d'on-premise, pas d'Azure Repos).

**Règle dure : ne jamais créer de compte, connecter un dépôt, saisir un
token ou démarrer un essai sans accord explicite de l'utilisateur** (un
essai gratuit engage quand même son identité et ses dépôts). Pour les
projets actuels ([boulangerie], concours d'éloquence, dépôts privés, un seul
développeur), le plan Developer local suffit ; Team ne se justifie que si
l'utilisateur veut des gates de PR automatiques sur GitHub.

## Outils cloud (à n'installer que si le compte existe)

- **Codacy Cloud CLI** (`codacy`) : interroge les données déjà chez Codacy
  (dépôts, issues, findings sécurité, PR, outils, patterns).
  `npm install -g @codacy/codacy-cloud-cli` (v1.18.0 au 12 déc. 2026,
  licence ISC). À ne pas confondre avec `codacy-analysis` (local, MIT,
  déjà installé sous `~/workspace/tools/codacy/`).
- **MCP** : `@codacy/codacy-mcp` (v0.7.5, MIT), serveur MCP officiel
  (github.com/codacy/codacy-mcp-server) ; exige un token API personnel.
- **API** : token compte (My Account > Access Management > API Tokens) ou
  token dépôt (portée limitée à un dépôt, à préférer en CI). Les deux CLI
  partagent `~/.codacy/credentials`. En CI : variable `CODACY_API_TOKEN`.
  Ne jamais écrire un token dans un fichier de configuration versionné :
  il donne des droits propriétaire sur les projets.

## Workflows types (avec compte)

```bash
# Aligner l'analyse locale sur les règles cloud du dépôt
codacy-analysis login
codacy-analysis init --remote gh <org> <repo>   # gh|gl|bb
codacy-analysis analyze --install-dependencies

# Uploader un rapport SARIF (produit localement ou par un autre outil)
codacy-analysis analyze --output-format sarif --output results.sarif
codacy-analysis upload results.sarif --repository-token <token>
```

- Revue de PR : combiner les issues Codacy, findings sécurité, couverture
  et duplication du cloud avec la lecture du diff ; ne jamais ignorer un
  finding ni changer la configuration des outils sans montrer la
  proposition à l'utilisateur.
- Couverture : le dépôt doit d'abord être ajouté à Codacy ; générer le
  rapport dans la CI puis l'uploader (skill officielle `setup-coverage`).
- Audit dépendances multi-dépôts : Cloud CLI plutôt que scans locaux
  répétés.

## Sources officielles

- https://www.codacy.com/pricing
- https://docs.codacy.com/codacy-analysis-cli/ (auth, upload)
- https://docs.codacy.com/codacy-skills/ (skills officielles MIT :
  codacy-cloud-cli, codacy-code-review, configure-codacy-cloud,
  setup-coverage — cette skill-ci est une rédaction originale)
