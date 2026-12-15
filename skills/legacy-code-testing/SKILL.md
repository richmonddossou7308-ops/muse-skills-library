---
name: legacy-code-testing
description: "Add tests to legacy code that has none, safely: characterization tests pinning current behaviour including bugs, seam identification for breaking untestable dependencies, and risk-ranked coverage strategy. Use for untested or inherited codebases about to change."
---

# Legacy Code Testing
Untested code you must change is a trap: refactoring needs tests, testing needs refactoring.
Characterization testing breaks the cycle by pinning what code currently does.
## Golden rule
Before refactoring, tests assert current behaviour, even buggy behaviour. A characterization test
that asserts desired behaviour on untested code just fails and teaches nothing.
## Process
1. Scope and rank: target code about to change plus its blast radius (callers, shared state). Rank
  by change likelihood times consequence of breaking. Never attempt whole-codebase coverage.
2. Find seams: places behaviour can be observed and dependencies substituted without editing logic
  under test. No seam: apply the minimal enabling refactor (extract method, parameterise
  constructor, wrap static call), mechanical and eyeball-sized.
3. Write characterization tests: happy path first, then boundaries (empty, null, maximum,
  malformed), then weird branches the code visibly handles.
4. Unknown expected output: run the code and capture it; assert against the observed result. Cannot
  execute: assert against the value the code's structure implies and mark it unverified.
5. Prefer fakes over mocks: end behaviour matters, deep mock setups restate implementation.
6. Get the suite green and running in CI before refactoring.
7. Refactor under the net in small steps, keeping the suite green; intentional behaviour changes
  update characterization tests in the same commit with reasons.
## Seams table
| Obstacle | Seam technique |
|---|---|
| Static calls | wrap in an injectable interface |
| Global state | pass explicitly or snapshot/restore in tests |
| Clock/random | inject a provider, seed in tests |
| Database/network | fake at the repository/client boundary |
| God class | characterize at public entry points first |
## Risk-ranked coverage
Coverage is bought module by module, just in time. Branch coverage of the change area beats line
coverage of the repo. Code about to be deleted gets boundary tests only.
## Report
Modules netted with test counts, seams created, suspicious behaviours pinned as questions, coverage
of the change area, remaining unnetted risk.
## Success criteria
The change area is pinned by green characterization tests in CI, and refactoring can proceed in
small verified steps.

## Worked example
- Target: report generator inherited without tests.
- Rank: aggregation logic first, formatting last.
- Seam: wrap the static database call behind an interface.
- Characterization: golden files for monthly, quarterly and empty reports.
- Suspicious: February leap-year totals off by one day, pinned as question.
- Refactor under the net, suite green in CI at each step.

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

Adapted (text-only recovery, scripts omitted) from timwukp/agent-skills-best-practice
skills/skills/legacy-code-testing/SKILL.md. Verify tool versions against current upstream docs
before running commands.
