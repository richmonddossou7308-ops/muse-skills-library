---
name: pr-tour
description: "Review one PR as a guided tour in a sane reading order. Use when asked to review, walk through, explain or understand a PR or diff, what to read first, or what to worry about. Points attention with checkable claims first; never gives a merge verdict. Not for stacked PR management."
---

# PR Tour
A diff sorted by filename is not a reading order. A tour starts from author intent, separates
explained from unexplained files, and puts each test next to its code.
## Workflow
1. Read the PR description, linked issue and commit messages; restate the author's intent in one or
  two sentences.
2. List checkable claims the author makes ("no behaviour change", "only the parser changed",
  "covered by tests") before opinions.
3. Classify every changed file: explained by the intent, or not explained. Unexplained files are
  where review attention goes first.
4. Compute facts with scripts where possible: files changed, lines per area, test files touched,
  generated/lockfile/rename noise.
5. Order files for reading: entry points and public contracts first, then core logic, then each test
  beside the code it tests, then wiring, then noise collapsed last.
6. For each stop on the tour give: why read this, what to check, and a line-checked pointer
  (file:line) verified against the actual diff.
7. Flag risk concentrations: auth, money, migrations, concurrency, error handling, deleted tests,
  weakened assertions.
8. Note what is absent: missing tests for new branches, missing migration rollback, docs not
  updated, feature flag not wired.
9. Render one self-contained HTML page plus JSON agents can read, when tooling allows; otherwise a
  structured markdown tour.
## Output shape
- Intent and claims, each claim marked verified, contradicted, or unchecked, with evidence.
- Where to look and why: the three highest-attention stops first.
- The tour itself in reading order, noise collapsed into one line.
- Open questions for the author, phrased as questions, not accusations.
## Hard rules
- Points attention, never gives a merge verdict; the reviewer decides.
- Every pointer is line-checked; a tour that sends readers to wrong lines destroys trust.
- Script-computed facts are labelled as facts; judgements are labelled as judgements.
- Renames, formatting and generated files never masquerade as logic changes.
## Gotchas
- A huge PR with a tiny intent usually hides a second change; name it.
- Tests changed to match new behaviour deserve the same scrutiny as code.
- Deleted code can be the riskiest change; tour deletions explicitly.
## Success criteria
A reviewer can read in tour order, verify each claim, and knows exactly which files the intent does
not explain.

## Worked example
- Intent: cache product pages for five minutes.
- Claim checked: "no behaviour change" contradicted by a TTL header change.
- Unexplained file: a billing helper touched without mention in the description.
- First stop: cache key construction, where tenant id is missing.
- Test beside code: invalidation test read immediately after the cache module.
- Noise collapsed: lockfile and generated client, one line.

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

Adapted (text-only recovery, scripts omitted) from dmoka/skills skills/pr-tour/SKILL.md (MIT).
Verify tool versions against current upstream docs before running commands.
