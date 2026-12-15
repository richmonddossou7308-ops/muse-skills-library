---
name: flaky-test-management
description: "Detect, quarantine, root-cause and re-enable flaky tests without the just-retry anti-pattern. Use when a test fails inconsistently or CI flake rate exceeds threshold. Gives every flake a finite lifespan: quarantine within 24h, maximum 30 days."
---

# Flaky Test Management
A flaky test is worse than a missing test: it teaches the team to ignore CI. Flakes get a finite
lifespan, not retries forever.
## Lifecycle
Detect, triage immediately, quarantine, root-cause, fix, re-enable, burn-in.
## Process
1. Detect: run the test enough times to confirm flakiness, not a transient real failure. Repeat
  counts, single-threaded runs, and rerun matrices expose order and timing dependence.
2. Triage immediately: file an issue titled "flaky: test name" with stack traces from multiple runs,
  frequency, and first observed date.
3. Quarantine within 24 hours using the platform mechanism: pytest skip/flaky marker, Jest
  test.skip, Rust ignore attribute, JUnit Disabled. The annotation links the tracking issue, always.
4. Quarantine is not deletion: the test still runs in a separate suite so flake rate stays
  trackable.
5. Root-cause by category: timing and async waits, shared state and order dependence, external
  services, clock and timezone, randomness without seed, resource exhaustion, genuine race in
  production code.
6. Fix the underlying cause, not the symptom. Retry is not a fix; it hides the flake and doubles CI
  time.
7. Re-enable: remove quarantine, close the issue with a link to the fix.
8. Burn-in: run the test 100+ times in CI on the fix branch before trusting it.
## Policies
- Quarantine maximum 30 days; after that the test is deleted with notice. Keeping it forever admits
  it will never be fixed.
- Flake budget: target under 1% flake rate across the suite; breaching it pauses feature merges
  until flakes are addressed.
- Quarantine without an issue link is forbidden; nobody will ever fix it.
- A flake in production-code race conditions is a product bug, not a test bug; route it accordingly.
## Anti-patterns
- Adding retries and calling it done.
- Increasing timeouts until the flake hides.
- Quarantining silently in a commit nobody reviews.
- Deleting the test and its coverage without replacing the protection.
## Output
Quarantine annotations with issue links, tracking issues with root cause, fix and burn-in evidence,
and a flake-rate trend.
## Success criteria
Every known flake is quarantined with an owner and deadline, root-caused, fixed at the cause, and
burn-in proven before re-enabling.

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

Adapted (text-only recovery, scripts omitted) from ryan-evans-git/ai-skills
skills/cicd/flaky-test-management/SKILL.md. Verify tool versions against current upstream docs
before running commands.
