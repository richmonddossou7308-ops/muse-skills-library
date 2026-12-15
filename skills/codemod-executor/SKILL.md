---
name: codemod-executor
description: "Execute automated AST-based code transformations for large-scale refactoring and migration: framework migrations, language upgrades, API deprecations, pattern standardisation. Dry-run preview, style preservation and rollback support included."
---

# Codemod Executor
Automated code transformations using AST tools, for changes too large or too structural for manual
editing or find-replace.
## Use cases
- Framework migration and major version upgrades.
- Language version upgrades and deprecated API replacement.
- Pattern standardisation across a codebase.
- Large-scale refactoring with repeatable structural edits.
## Tool selection
| Tool | Language |
|---|---|
| jscodeshift | JavaScript/TypeScript |
| ts-morph | TypeScript |
| ast-grep | multi-language |
| OpenRewrite | Java |
| Rector | PHP |
| Scalafix | Scala |
| Bowler / LibCST | Python |
| gofmt -r / gopls | Go |
## Workflow
1. Define the transformation precisely: input pattern, output pattern, and cases that must NOT
  transform.
2. Build a fixture set: representative files plus edge cases (strings containing the pattern,
  comments, partial matches, already-migrated code).
3. Write the codemod against the AST, preserving formatting and comments where the tool supports it.
4. Run on fixtures; diff must match expected output exactly, including untouched cases.
5. Dry-run on the full tree: report files changed, lines changed, and any parse failures before
  writing anything.
6. Apply in batches by module; run tests and type checks per batch; keep each batch a separate
  commit.
7. Review a sample of transformed files by hand, especially the largest diffs.
8. Keep rollback trivial: batches are revertible commits; never mix codemod output with manual edits
  in one commit.
## Output report
Files scanned, files transformed, transformations per pattern, parse failures, tests run per batch,
and remaining manual cases listed explicitly.
## Hard rules
- AST over regex for structural change; regex corrupts strings and comments.
- Idempotence: running the codemod twice produces no further diff; test it.
- No silent skips: unparseable files are reported, not ignored.
- Generated code and vendored directories are excluded by default.
## Success criteria
Fixtures pass, dry-run numbers match applied numbers, batches land green, and a second run is a
no-op.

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

Adapted (text-only recovery, scripts omitted) from a5c-ai/babysitter
library/specializations/code-migration-modernization/skills/codemod-executor/SKILL.md. Verify tool
versions against current upstream docs before running commands.
