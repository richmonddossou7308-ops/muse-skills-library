---
name: pr-triage
description: "Triage open PRs by how much reviewer attention each needs. Use when asked which PR to review first, what needs attention in the queue, or about review backlog/priority. Judges from what the change does, not size or title; each judgement points at the driving line."
---

# PR Triage
Review queues fail when order follows age or size. Triage ranks by attention needed: risk, blast
radius, and how much judgement the change demands.
## Workflow
1. List every open PR in scope: one repo by default, or a configured list of repos for one combined
  queue.
2. For each PR read the diff summary, changed areas, tests touched, and author claims; do not rank
  from titles.
3. Classify attention: critical, high, medium, low.
   - Critical: auth, money movement, data deletion, migrations without rollback, security
boundaries, public API breaks.
   - High: concurrency, caching invalidation, error-handling changes, dependency major upgrades,
weakened or deleted tests.
   - Medium: feature logic with tests, refactors with characterization coverage.
   - Low: docs, copy, formatting, generated files, dependency patches with green CI.
4. Every classification points at the line or file that drives it; no vibes-based ranking.
5. Factor waiting time and blocking relationships: a medium PR blocking three others outranks a high
  PR blocking none; say when this changes order.
6. Note CI state separately from attention: red CI needs author action, not reviewer attention,
  unless the failure itself is the question.
7. Link each PR to a full reading tour when available.
8. Render one self-contained HTML queue plus JSON for agents, or structured markdown.
## Output shape
- Queue most-attention-first: PR, level, one-line reason, driving file:line, age, CI state,
  blocked/blocking notes.
- A short "needs author, not reviewer" section for red-CI or draft PRs.
- Stale PRs flagged with last activity; recommend close-or-revive questions, never auto-close.
## Hard rules
- Judgement comes from the change, never author seniority or PR size alone.
- Each level is justified by a pointer a reviewer can open.
- Triage orders attention; it does not approve, request changes, or merge.
## Gotchas
- Small diffs in auth or billing outrank huge mechanical renames.
- A PR touching tests only can still be critical if it weakens assertions.
- Draft PRs are excluded from the queue but listed, so work is not invisible.
## Success criteria
The reviewer starts at the top and trusts the order; every rank can be defended from the diff in one
line.

## Worked example
- PR A: 12 lines changing session expiry. Critical, driving line in auth middleware.
- PR B: 900 lines renaming a component everywhere. Low, mechanical, tests green.
- PR C: migration adding a column, no rollback. High until rollback is added.
- PR D: docs typo fix. Low, batch with other docs.
- Order: A, C, B, D, with reasons a reviewer can verify in one click.
- Red-CI PRs listed separately as needing author action.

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

Adapted (text-only recovery, scripts omitted) from dmoka/skills skills/pr-triage/SKILL.md (MIT).
Verify tool versions against current upstream docs before running commands.
