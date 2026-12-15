---
name: detecting-typosquatting-packages-in-npm-pypi
description: "Defend your own project's dependency tree against typosquatting and dependency confusion in npm and PyPI: watchlist from your manifests, generate typo variants, check registry existence, score lookalikes, emit a blocklist. Defensive only; manual review before any action, no bulk takedowns."
---

# Detecting Typosquatting Packages (Defensive)
Typosquatting registers a name resembling a popular package, betting on a mistyped install.
Dependency confusion shadows a private internal name on a public registry. This skill is the
defender's hunt starting from your own manifests.
## Workflow
1. Build the watchlist from the project's own package.json, lockfile and requirements; include
  internal/private package names.
2. Normalise names: PEP 503 rules for PyPI, scope handling for npm.
3. Generate plausible typo variants per dependency: omission, transposition, substitution,
  insertion, separator changes, combosquatting (prefix/suffix additions).
4. Query PyPI JSON and npm registry APIs to find which variants actually exist; respect registry
  rate limits.
5. Score each existing lookalike on signals:
   - Name similarity: Levenshtein distance 1-2 is high suspicion.
   - Publish recency: created recently beside an old namesake.
   - Download disparity versus the legitimate package.
   - Author mismatch, single version, no repository link, starjacking claims.
6. Threshold into HIGH, MEDIUM, LOW with the signals listed per package; similarity alone is not
  proof.
7. Emit a blocklist for the artifact proxy or CI deny-list, plus an allowlist of verified legitimate
  names.
8. Manually review every HIGH finding before action: check maintainer history, release contents, and
  whether your tree already resolved the lookalike.
## Hardening that follows
- Scoped internal packages with explicit registry config per scope.
- Lockfile-pinned installs with hash verification in CI.
- Reserve internal names on public registries where policy allows.
- Pre-install name checks against the allowlist for new dependencies.
## Hard rules
- Defensive only, on your own dependency tree; no publishing lookalike packages, no automated
  takedown campaigns.
- Private registries only with authorisation.
- Report evidence per finding; never accuse a maintainer on name similarity alone.
## Success criteria
Watchlist covered, existing lookalikes scored with signals, blocklist emitted for CI/proxy, and HIGH
findings manually reviewed with outcomes recorded.

## Worked example
- Watchlist: 84 npm dependencies plus 3 internal scoped packages.
- Variants generated: about 4,000 names; 11 exist in the registry.
- HIGH: one lookalike at distance 1, published 12 days ago, 40 downloads.
- Action: blocklisted in CI, manual review confirms no legitimate maintainer.
- Internal names: one unclaimed publicly, reserved per policy.
- Report lists signals per finding, not just names.

## Limits and handoffs
- State explicitly what this pass did not cover, so silence is never read as assurance.
- Hand off findings outside this skill's scope to the owning skill or team with evidence attached.
- Re-run after material changes to code, configuration or scope; stale results expire.
- Keep artefacts (reports, fixtures, baselines) versioned beside the code they describe.
- Record decisions and accepted risks with an owner and a review date.
- Prefer the smallest next step that reduces the largest named risk first.
- Escalate when evidence contradicts the plan instead of forcing the original approach.
- Close the loop by updating documentation that this work proved wrong or incomplete.

## Source

Adapted (text-only recovery, scripts omitted) from nyvlemyt/MultiAgentOS
packages/skills/library/detecting-typosquatting-packages-in-npm-pypi/SKILL.md. Verify tool versions
against current upstream docs before running commands.
