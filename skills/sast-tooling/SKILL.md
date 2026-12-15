---
name: sast-tooling
description: "Run Static Application Security Testing on your own codebase: bandit (Python), semgrep (multi-language), eslint-security (JS/TS), CodeQL. Standardise on SARIF output, roll out advisory-first, suppress only with justification. Defensive audit of your own code only."
---

# SAST Tooling
Static analysis finds security defects without running code: disabled TLS verification, eval on user
input, hardcoded passwords, unsafe deserialisation, weak cryptography. It complements secret
scanning and dependency auditing; it does not replace them.
## Tool choice
| Tool | Languages | Notes |
|---|---|---|
| bandit | Python | fast, low-medium false positives, pre-commit friendly |
| semgrep | many | pattern-based, configurable rule packs, default for polyglot repos |
| eslint-security | JS/TS | runs inside existing ESLint setup |
| CodeQL | many | deep dataflow, slower, licence-gated for private repos |
Standardise output on SARIF 2.1.0 so findings feed one dashboard and one triage process.
## Rollout pattern (mandatory)
1. Advisory mode for 2-4 weeks: findings reported, nothing blocked.
2. Triage existing findings into fix, suppress with reason, or accept with owner and expiry.
3. Strict mode only after the baseline is clean; gating from day one teaches the team to bypass
  hooks.
4. Start with medium severity and medium confidence; low-confidence rules create alert fatigue.
## Triage
1. Trace source to sink before fixing: where does tainted data enter, what sanitisation exists, is
  the sink reachable?
2. Check cross-file helpers and configuration: sanitisation and protections often live outside the
  flagged file.
3. Classify true positive, false positive, or accepted risk, with the evidence line for each.
4. Fix true positives at the sink with parameterisation, encoding, or safe APIs; add a regression
  test where feasible.
5. Suppress per line only, with the justification written in the suppression comment; blanket
  ignores are forbidden.
## CI integration
- Run on pull requests with findings as annotations, not only a dashboard nobody opens.
- Baseline existing findings so only new findings gate merges.
- Track false-positive rate per rule; tune or drop noisy rules.
- Keep runtime budget explicit; deep scans nightly, fast scans per PR.
## Hard rules
- Defensive use on code you own or are authorised to audit.
- Never print secret values found by scans; report locations and rotate exposed credentials first.
- A green scan is necessary, never sufficient: state what SAST cannot see (runtime config,
  business-logic flaws, dependency risk).
## Success criteria
SARIF findings triaged with evidence, baseline clean before strict gating, suppressions justified
per line, and new-code findings blocking merges.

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

Adapted (text-only recovery, scripts omitted) from joogy06/agent-foundry
skills/sast-tooling/SKILL.md. Verify tool versions against current upstream docs before running
commands.
