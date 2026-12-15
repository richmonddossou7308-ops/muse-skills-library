---
name: fitness-functions
description: "Architecture fitness functions as automated quality-attribute guardrails: taxonomy, implementation patterns, catalog template, evolutionary governance. Use when defining architectural guardrails, automating NFR validation, or building architecture health dashboards. Not for ordinary unit-test strategy."
---

# Architecture Fitness Functions
Fitness functions are automated, objective measures of how well architecture meets its quality
attributes: unit tests for structure. Without them, architecture degrades silently; with them,
degradation is detected automatically.
## Taxonomy
Classify every function on four dimensions:
| Dimension | Options | Example |
|---|---|---|
| Trigger | triggered in CI / continuous in production | lint on PR / SLO burn-rate alert |
| Scope | atomic / holistic | complexity gate / production-readiness score |
| Target | static (code, config) / dynamic (runtime) | dependency graph / latency percentiles |
| Cadence | per-commit, per-deploy, periodic | secret scan / weekly chaos suite |
## By quality attribute (ISO 25010)
- Performance: p95 latency under SLO (continuous), benchmark regression over 10% (per-deploy),
  bundle-size budget (per-commit).
- Reliability: SLO burn rate within error budget, chaos pass rate, circuit-breaker coverage on
  external calls, graceful-degradation paths tested.
- Security: dependency vulnerabilities critical = 0, secret detection = 0 findings, container CVE
  scan, baseline dynamic scan of your own staging.
- Maintainability: cyclomatic complexity ceiling, coupling bounds, API breaking-change detection,
  dependency freshness.
- Compatibility: contract-test pass rate, schema/API backward compatibility, migration
  reversibility.
- Portability: multi-platform builds, no cloud SDK in the domain layer.
## Implementation
1. Static functions run in CI: architecture linting (dependency-cruiser, ArchUnit, import-linter)
  enforcing layer boundaries and dependency direction, no circular feature imports, routes never
  calling repositories directly.
2. Coupling metrics: instability I = Ce/(Ca+Ce); stable packages should be abstract, unstable ones
  concrete. Fail CI on Stable Abstractions violations.
3. Complexity gates fail the build above a configured threshold.
4. Dynamic functions wire to observability: error-budget exhaustion halts feature deploys; p95
  regression over 10% sustained 15 minutes alerts.
5. Holistic score: weighted composite (security, coverage, SLO, freshness, docs, performance) with a
  release-blocking floor.
## Catalog template
Each function records: id, quality attribute, trigger/scope/target/cadence, metric, threshold,
implementation, owner, NFR reference, action on failure (block, alert, warn), exception process with
maximum duration.
## Governance
1. Every ADR creates fitness functions enforcing its decision automatically.
2. Green functions ratchet tighter over time; never loosen without an ADR stating reason,
  compensating control and review date.
3. Start with 3-5 high-impact functions (complexity, secrets, SLO), make results visible, promote
  warnings to blocking within one quarter.
4. Teams propose functions via ADR; review the catalog quarterly and retire the obsolete.
## Anti-patterns
- Manual evaluation dressed as a fitness function; it will be skipped under pressure.
- Thirty functions on day one; thresholds set once and never adjusted; warning-only forever.
- Dashboards red for weeks with no action; testing that a tool ran instead of the architectural
  property.
## Success criteria
Each function is automated, catalogued with owner and threshold, wired to block or alert, and
trended on a visible dashboard.

## Source

Adapted (text-only recovery, scripts omitted) from MattCCC/claude-skills
.claude/skills/fitness-functions/SKILL.md. Verify tool versions against current upstream docs before
running commands.
