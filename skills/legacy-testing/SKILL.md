---
name: legacy-testing
description: "Test legacy code safely: assess first, then propose a plan. Use when a codebase or module has few or no tests and must change: adding tests to untested code, a safety net before refactor, or taking over code you did not write. Waits for one approval, then runs approved steps."
---

# Legacy Testing
Untested code you must change is a trap: you cannot refactor safely without tests, and cannot test
cleanly without refactoring. Assess first, propose, then build the net in the right order.
## Assessment
1. Identify stack, test runner, and how tests are run in CI; run whatever exists once.
2. Map dependencies: databases, network, clock, filesystem, globals, statics.
3. Rank modules by decisions held and change likelihood: branchy business rules first, trivial
  getters last.
4. Find code no test touches that the planned change will touch; that intersection is the target,
  not whole-codebase coverage.
## Plan proposal
Propose only the steps this repo needs, each with a reason and cost:
- Make it testable: minimal seams, dependency injection, wrap statics, extract pure functions.
- Characterize: pin current behaviour, including bugs, at the highest practical seam.
- Approval tests: golden-master wide outputs with scrubbers for timestamps, ids and ordering.
- Property tests: crash-hunting at entry points and business rules for all inputs.
- Measure: mutation testing to check the net would catch real bugs, not just execute lines.
- Refactor last: only under a green net, in small steps.
Wait for one approval, then run every approved step without stopping for each sub-step.
## Execution rules
1. Characterization asserts current behaviour even when it looks wrong; record suspicious behaviour
  as questions, never silently fix it in a test.
2. Prefer fakes over deep mocks; characterization cares about end behaviour.
3. Enabling refactors are mechanical and behaviour-preserving, small enough to eyeball.
4. Keep the suite green at every step; a red net means stop and diagnose before more change.
5. Buy coverage module by module, just in time for the change at hand.
## Report
- Assessment summary: stack, seams found, riskiest untested areas.
- Steps approved and run, tests added per step, mutation score if measured.
- Suspicious behaviours pinned, as explicit questions for the owner.
- What remains unnetted and why.
## Hard rules
- No refactor before the net is green in CI.
- No whole-codebase coverage campaigns; scope follows the planned change.
- Bugs found become pinned tests and questions, not drive-by fixes.
## Success criteria
The change area has a green characterization/approval net, measured strength where feasible, and a
named list of remaining risks.

## Worked example
- Module: invoicing with no tests, change planned next sprint.
- Assessment: pure calculation core, database at the edges, clock global.
- Plan: inject clock, characterize totals, approval-test PDF text output.
- Measure: mutation score on the calculation core only.
- Refactor: extract tax rules under the green net, one rule per commit.
- Remaining risk: email sending path unnetted, out of change scope.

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

Adapted (text-only recovery, scripts omitted) from dmoka/skills skills/legacy-testing/SKILL.md
(MIT). Verify tool versions against current upstream docs before running commands.
