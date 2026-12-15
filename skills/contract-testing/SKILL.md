---
name: contract-testing
description: "Implement consumer-driven contract tests with Pact: provider verification, Pact Broker, can-i-deploy gates, bi-directional contract testing and OpenAPI conformance. Use when services deploy independently and brittle end-to-end suites should shrink. Not a replacement for integration tests of business logic."
---

# Contract Testing
A provider renames a response field; both sides pass their own unit tests and production breaks.
Contract testing catches the mismatch in CI: consumers declare what they need, providers verify they
deliver, can-i-deploy blocks incompatible deploys.
## Principles
1. The consumer defines the contract: the subset of the response it actually uses, with matchers for
  types and formats instead of brittle exact values.
2. Contracts are pairwise: one pact per consumer-provider pair.
3. The broker is the source of truth: provider verification pulls pacts from the broker with
  consumer version selectors, not local files, because the broker knows which versions are live.
4. Contract tests replace shared integration environments, not integration tests for multi-step
  workflows.
## Discovery
- Architecture: microservices, monolith with separate consumers, or BFF? Contract testing pays when
  teams deploy independently.
- Transport: HTTP request/response, or async messages (Kafka, SNS/SQS) needing message pacts?
- Existing OpenAPI/AsyncAPI specs: candidates for bi-directional contract testing.
## Consumer side
1. Write a consumer test declaring request shape and expected response, using matchers (like,
  eachLike, integer, string, regex) for flexible fields.
2. Run it against the mock provider; the generated pact file is the contract.
3. Publish pacts to the broker with version = git SHA and branch.
## Provider side
1. Verify pacts against the real implementation, never mocks, with state handlers setting up each
  given(...) state.
2. Publish verification results back to the broker.
3. Use pending/WIP pacts so a new consumer expectation does not instantly break the provider
  pipeline.
## Deployment gate
- can-i-deploy checks consumer and provider versions against the target environment before every
  deploy; record deployments after release.
- Webhooks trigger provider verification when a pact changes.
## Drift and BDCT
- OpenAPI conformance checking detects implementation diverging from spec.
- Bi-directional contract testing publishes the provider OpenAPI contract plus verification results,
  and the consumer pact, letting the broker compare them.
## Anti-patterns
- Provider-authored specs no consumer needs: documentation, not a contract.
- Exact-value assertions on timestamps and ids; use matchers.
- Verifying from local pact files while the broker holds newer consumer versions.
## Success criteria
Consumer tests generate pacts, provider verification runs in CI from the broker, and can-i-deploy
gates every deploy.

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

Adapted (text-only recovery, scripts omitted) from petrkindlmann/qa-skills contract-testing
SKILL.md. Verify tool versions against current upstream docs before running commands.
