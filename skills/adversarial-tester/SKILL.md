---
name: adversarial-tester
description: "Attack a PR or green test suite in a fresh agent to break it. Use before merge, on AI-written code with AI-written tests, or when asked to find what is wrong with a change. Proves findings with failing tests where possible, labels reasoned findings separately, gives a merge verdict, fixes nothing."
---

# Adversarial Tester
The author of a change shares blind spots with its tests. A fresh agent with its own context attacks
the change against acceptance criteria and repo instructions.
## Setup
1. Collect the brief: diff or PR, acceptance criteria, repo CLAUDE.md/AGENTS.md rules, test command,
  and areas the author claims are covered.
2. Confirm a green baseline by running relevant tests; red before starting means stop and report.
3. Skip trivial scopes: docs, copy, styling, config, type-only or pure renames have nothing to
  break; say so.
4. Hand the brief to a separate agent/subagent; do not share the author's reasoning or conclusions.
## Attack surface
- Boundaries: zero, one, maximum, empty, null, exact limit and one past it.
- Rounding and money: odd splits, half-cent cases, negative amounts, currency exponents.
- Ordering: duplicates, out-of-order events, retries, double submits, concurrent writers.
- State: illegal transitions, partial failure halfway, rollback and compensation paths.
- Inputs the criteria never decided: unicode, very long strings, malformed payloads, missing
  optional fields.
- Permissions: wrong owner, expired token, role downgrade mid-flow.
- Time: DST, leap dates, clock skew, timeout exactly at the deadline.
## Proving findings
1. For each suspected defect, write the smallest failing test against the public behaviour.
2. Run it: red on current code labels the finding PROVED, with the test kept as evidence.
3. What no test can show (design risk, missing criterion, unsafe default) is labelled REASONED with
  file:line and the argument; never present it as proved.
4. Check each finding against acceptance criteria: a behaviour the criteria explicitly require is
  not a defect, but flag criteria that contradict each other.
5. Deduplicate by root cause; one defect with five symptoms is one finding.
## Verdict
- BLOCK: at least one PROVED defect on a criterion or a data-loss/security path.
- MERGE WITH NOTES: only REASONED findings or proved defects outside the change's scope.
- MERGE: attacks ran, nothing broke; list what was attacked so silence is meaningful.
## Hard rules
- Fixes nothing; the author fixes, the tester only proves.
- No new test infrastructure: if there is no seam to test through, stop and flag it.
- Every kept test must be red on the defect and would go green on correct code.
- Report scope honestly: untested areas are named, not implied covered.
## Success criteria
Each finding is PROVED with a failing test or REASONED with file:line, mapped to a criterion, under
one explicit merge verdict.

## Worked example
- Change: discount rounding in checkout.
- Attack: 3 items splitting 10.00, negative quantity, coupon plus refund.
- Proved: split totals 9.99 instead of 10.00, failing test attached.
- Reasoned: no criterion decides rounding direction per line versus per order.
- Verdict: BLOCK until the proved defect is fixed or the criterion changes.
- Untested: tax jurisdictions outside the brief, named explicitly.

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

Adapted (text-only recovery, scripts omitted) from dmoka/skills skills/adversarial-tester/SKILL.md
(MIT). Verify tool versions against current upstream docs before running commands.
