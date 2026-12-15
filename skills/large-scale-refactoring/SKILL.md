---
name: large-scale-refactoring
description: "Restructure code across many files without breaking it: blast-radius mapping, mechanical codemods over manual edits, expand/contract parallel change, landing in green slices. Use for repo-wide renames, module splits/merges, and cross-cutting abstractions."
---

# Large-Scale Refactoring
Big refactors fail because the transition is unsafe, not because the new design is wrong. Change
shape across many files while keeping the tree green at every step; optimise for reversibility and
reviewability, not speed.
## 0. Decide whether to start
State the payoff, the cost, and the deadline pressure. If behaviour must change at the same time,
separate behaviour change from shape change into different slices.
## 1. Map the blast radius
Quantify scope first: call sites, modules, public contracts, persisted formats, external consumers.
Scope drives strategy: under a dozen sites, manual edits; hundreds, codemods and parallel change.
## 2. Prefer mechanical over manual
- Pure renames/moves: IDE or language-server refactorings update imports atomically.
- Repeatable structural edits: write a codemod (ts-morph, jscodeshift, ast-grep, OpenRewrite,
  Rector) instead of sed; AST tools do not corrupt strings, comments or partial matches.
- Test the codemod on a sample, dry-run the full tree, review the diffstat before applying.
## 3. Expand / contract (parallel change)
The safe way to change a widely used contract without a flag day:
1. Expand: introduce the new shape beside the old; both work.
2. Migrate: move call sites in batches by module; each batch independently reviewable and
  revertible; tree green throughout.
3. Contract: when search shows zero remaining callers, delete the old shape.
## 4. Land in slices
- One concern per commit/PR; refactor slices labelled as such.
- Keep each slice green in CI before stacking the next.
- Avoid mixing formatting churn with logic moves; it destroys reviewability and blame.
## 5. Verify behaviour is unchanged
- Characterization or approval tests around touched behaviour before moving it.
- Full relevant test suite per slice; type checker and linters clean.
- For data-shape changes, verify old persisted data still loads.
## Anti-patterns
- The 400-file mega-PR nobody can review.
- Regex find-replace across strings and comments.
- Deleting the old shape while callers remain, hoping CI catches it.
- Refactoring and feature work interleaved in one slice.
## Success criteria
Every slice lands green and revertible, behaviour is pinned by tests, and the old shape is deleted
only at zero callers.

## Worked example
- Goal: replace callback APIs with promises across 300 call sites.
- Blast radius mapped: 41 modules, 6 public contracts, 2 external consumers.
- Expand: promise versions added beside callbacks.
- Migrate: codemod per module batch, tests green per batch.
- Contract: callbacks deleted when search shows zero callers.
- Each batch is a revertible commit labelled refactor.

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

Adapted (text-only recovery, scripts omitted) from Bow-T/bow-skills
plugins/bow-core/skills/large-scale-refactoring/SKILL.md. Verify tool versions against current
upstream docs before running commands.
