---
name: characterization-tests
description: "Pin down existing behaviour of untested or legacy code with characterization (golden-master/approval) tests before changing it. Use when refactoring, upgrading or modifying code with no tests, or capturing current behaviour as an oracle even where it looks wrong. Distinct from TDD, which specifies new behaviour test-first."
---

# Characterization Tests
A characterization test records what code currently does, not what it should do, so an accidental
behaviour change during refactor fails loudly. Correctness comes later, deliberately, one change at
a time.
## Workflow
1. Find the change point and a seam: the highest place behaviour can be observed without reaching
  inside (function, module, HTTP endpoint, CLI invocation).
2. Make the smallest safe dependency-breaking change if no seam exists: extract method, parameterise
  constructor, wrap a static call. Mechanical, behaviour-preserving, eyeball-sized.
3. Capture the oracle: call the code, assert something deliberately wrong, let the failure message
  reveal actual output, then paste the observed value as expected.
4. For wide output (rendered page, object graph, generated file), capture a golden master file and
  diff future runs against it; store approved output as a checked-in fixture.
5. Record present behaviour faithfully, even behaviour that looks like a bug; log suspicious
  behaviour as questions for the owner.
6. Pin the corners: branches about to be touched, boundaries (empty, null, maximum, malformed), and
  weird branches the code visibly handles.
7. Scrub nondeterminism before approving: timestamps, generated ids, ordering, absolute paths,
  floating-point noise.
8. Measure branch coverage of the area about to change; coverage elsewhere is not the goal.
9. Run the suite through the project's own toolchain so red and green mean the same thing every run.
10. Change behaviour deliberately under the net: refactor in small steps keeping tests green;
  intentional behaviour changes update golden files in the same commit with the reason stated.
## Golden-master hygiene
- Input grids beat hand-picked cases: combinations of inputs across the seam.
- Review golden diffs like code diffs; never bulk-approve to make CI green.
- Keep fixtures small and readable; a 10,000-line golden file nobody reads protects nothing.
## Hard rules
- Tests assert current behaviour before refactoring, including bugs.
- Prefer fakes over deep mocks; end behaviour is what matters.
- If code will be deleted or rewritten wholesale, characterize at the system boundary only.
## Success criteria
The refactor area is pinned by green characterization tests, suspicious behaviour is listed as
questions, and golden diffs are reviewable.

## Worked example
- Target: pricing function with nested discounts, no tests.
- Seam: public calculate(price, customer, coupon) entry point.
- Oracle captured across an input grid of tiers, coupons and quantities.
- Scrubbers: none needed, pure function; timestamps absent.
- Suspicious: loyalty discount applies twice for one tier, pinned and questioned.
- Refactor proceeds; golden grid catches two accidental changes.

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

Adapted (text-only recovery, scripts omitted) from MAHDTech/agent-skills
skills/engineering/characterization-tests/SKILL.md. Verify tool versions against current upstream
docs before running commands.
