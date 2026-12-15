---
name: test-automation-review
description: "Review test automation code for quality: page objects, test data management, assertion quality, flaky-test detection and maintainability. Use when reviewing test code, auditing test suites, or improving test architecture. Tests are code; they rot like code."
---

# Test Automation Review
Test suites fail teams twice: once when they miss bugs, again when nobody trusts or maintains them.
Review test code with the same rigour as production code.
## Review dimensions
1. Intent: does each test name state behaviour and outcome, readable without opening the body?
2. Assertions: specific and meaningful, or vague truthiness that passes on wrong values? One
  behaviour per test?
3. Data: isolated per test, factory/builder-created, cleaned up, no shared mutable state, no
  production data.
4. Structure: page objects or screen objects with action-oriented methods describing user intent,
  not click-by-click mechanics in tests.
5. Flakiness signals: fixed sleeps, order dependence, shared accounts, network calls to real
  services, time and randomness without control.
6. Speed: suite runtime, slowest tests named, unnecessary end-to-end tests that could be unit or
  integration tests.
7. Maintainability: duplication across tests, brittle selectors, deep mock setups restating
  implementation.
## Page object quality
- Methods describe intent: loginAsAdmin(), not fillField, clickButton, waitFor.
- Selectors centralised and stable: roles, labels and test ids over fragile CSS paths.
- Assertions live in tests, not hidden inside page objects, except navigation guarantees.
## Test data checklist
- Tests create their own data; factories with overrides for complex objects.
- Database state reset between runs; fixture files version-controlled.
- Data strategy matches level: inline for trivial, factories for repeated shapes, seeding for app
  dependencies.
## Flaky detection
Run suspect tests repeatedly and in shuffled order; inspect retry configuration hiding failures;
check waits based on time instead of conditions.
## Report
Findings by dimension with file:line, severity by trust impact, and a prioritised fix list: trust
killers first (flakes, false assertions), then speed, then style.
## Anti-patterns
- Tests that assert implementation details and break on every refactor.
- Copy-pasted setup blocks drifting apart.
- Commented-out tests with no issue link or deletion date.
## Success criteria
The suite's trust problems are named with evidence, fixes are prioritised, and re-review can measure
flake rate and runtime improvement.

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

Adapted (text-only recovery, scripts omitted) from testified-oss/agent-skills
skills/test-automation-review/SKILL.md. Verify tool versions against current upstream docs before
running commands.
