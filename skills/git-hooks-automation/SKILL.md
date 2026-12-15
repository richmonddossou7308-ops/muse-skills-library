---
name: git-hooks-automation
description: "Set up Git hooks with Husky, lint-staged, the pre-commit framework and commitlint: automate formatting, linting, type-checking and commit-message enforcement before code reaches CI. Use when asked for pre-commit hooks or local quality gates. Hooks are fast feedback; CI remains the authoritative gate."
---

# Git Hooks Automation
Automate quality enforcement at the Git level so issues are caught in seconds locally instead of
minutes in CI.
## Hook types
| Hook | Fires | Common use |
|---|---|---|
| pre-commit | before commit created | lint, format, type-check staged files |
| prepare-commit-msg | before editor | commit templates |
| commit-msg | after message written | enforce message format |
| pre-push | before push | unit tests, branch policy |
Native hooks in .git/hooks are not version-controlled; use a framework so the team shares them.
## Husky + lint-staged (Node)
1. Install husky and lint-staged as dev dependencies; initialise Husky, which creates .husky/ and a
  prepare script so hooks install after every install.
2. Point pre-commit at lint-staged so only staged files are processed; linting the whole codebase
  per commit is too slow.
3. Configure lint-staged per file type: formatter, linter with fix, related tests.
4. Add commitlint with the conventional config; wire commit-msg to validate the message file.
5. Add pre-push running fast unit tests only.
## pre-commit framework (Python/polyglot)
Define hooks in YAML with pinned revisions; each hook runs in an isolated environment. Include
formatters, linters, secret scanning of staged changes, and large-file checks.
## Speed budgets
- pre-commit under 10 seconds, commit-msg under 1 second, pre-push under 60 seconds.
- Type-check whole project in pre-commit only if it completes in about 10 seconds; otherwise move it
  to CI.
- Anything slower gets bypassed with --no-verify, and then protects nothing.
## Rules
- Exit codes control pass/fail; standard CLIs already do this correctly.
- Hooks must be executable and committed; audit the prepare script so new clones get them.
- Monorepos: install once at root, configure lint-staged per package.
- CI parity: CI runs the same checks authoritatively; hooks are a fast local loop, never the only
  gate.
- Document the bypass and when it is acceptable; track bypass frequency as a smell.
## Audit checklist
Prepare script present, hook files executable, staged-only processing, commit message types
documented, secret scan on staged diff, budgets measured on a typical commit.
## Success criteria
A fresh clone gets working hooks after install, typical commits pass in seconds, and CI enforces the
same rules without relying on local hooks.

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

Adapted (text-only recovery, scripts omitted) from newmindsgroup/ai-agent-skills-library
dist/skills/git-hooks-automation/SKILL.md. Verify tool versions against current upstream docs before
running commands.
