---
name: test-data-management
description: "Strategic test data generation and privacy compliance: synthetic data, factories and builders, anonymisation, isolation and volume generation. Use when creating test data, handling PII, ensuring GDPR/CCPA compliance, or scaling realistic test scenarios. Never use production PII directly."
---

# Test Data Management
Reliable tests need data that is isolated, realistic enough, and safe. Production PII in tests is a
breach waiting for a laptop theft.
## Hard rules
1. Never use production PII directly.
2. Generate synthetic data with faker libraries, seeded for reproducibility.
3. Anonymise production-derived data if it must be used: masking, hashing, tokenisation.
4. Isolate test data: each test creates its own and cleans up; no shared mutable state.
5. Scale deliberately: minimal for unit, realistic for integration, volume for performance.
## Strategies
| Type | When | Size |
|---|---|---|
| Minimal | unit tests | 1-10 records |
| Realistic | integration | 100-1000 records |
| Volume | performance | 10k+ records, batch-generated |
## Factories and builders
- Factory functions create valid domain objects with sensible defaults and per-test overrides; named
  variants cover common states (admin, customer, expired).
- Builders suit complex objects with many optional fields and conditional logic; under five fields,
  a factory with overrides is simpler.
- Factories generate data only: no API calls, no UI interaction, no assertions inside.
- Ensure uniqueness for parallel runs: unique prefixes, random suffixes, per-worker namespaces.
- Map models to API payloads in one place when seeding through APIs.
## Privacy techniques
- Synthetic generation is preferred: realistic shapes, invented values.
- Masking keeps format for display tests; hashing pseudonymises irreversibly; tokenisation is
  reversible only with the key, kept out of test environments.
- Check generated data against schema constraints so factories cannot drift from production shapes.
## Seeding and cleanup
- API seeding for entities the app depends on; database seeding for volume.
- Reset state between runs deterministically; version-control fixture files.
- No dependency on external systems or production snapshots in CI.
## Anti-patterns
- Hardcoded shared users that tests mutate and break each other with.
- Faker without seed in snapshot tests: failures nobody can replay.
- Copying a production dump "just for realism".
## Success criteria
Tests create isolated synthetic data through factories/builders, no PII is present, seeds make
failures replayable, and volume generation meets its target rate.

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

Adapted (text-only recovery, scripts omitted) from kappaIT/agentic-qe
.claude/skills/test-data-management/SKILL.md. Verify tool versions against current upstream docs
before running commands.
