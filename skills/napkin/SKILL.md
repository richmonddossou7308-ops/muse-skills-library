# Napkin

Keep a per-project runbook of mistakes and corrections so Muse stops repeating them, and read it before starting work on that project.

Source: Napkin by blader (blader/napkin on GitHub), MIT license, free. The original keeps the runbook at `.claude/napkin.md`. Muse does not use that path, so this version keeps it at `<project>/napkin.md` in the workspace, for example `~/workspace/concours-eloquence-lecture/napkin.md` or `~/workspace/goals/<goal-slug>/napkin.md` for goal work.

This skill is not automatic in Muse. Use it when the user says napkin, remember this mistake, do not do that again, or asks Muse to keep notes on a project, and at the start of work in a project that already has a napkin file.

## Read and curate at the start

- First thing when starting work on a project, read its `napkin.md` if it exists, before doing anything else. Apply what is there silently without announcing that the napkin was read.

- Every time the napkin is read, curate it immediately: re-prioritize items by importance with the highest first, merge duplicates, remove stale or low-signal notes, keep only recurring high-frequency guidance, and make sure each item holds an explicit Do instead action.

- Enforce the cap of 10 items per category. If a category passes 10, remove the lowest-priority entries.

- If no napkin exists yet for the project, create one at `<project>/napkin.md` from the template below.

```markdown
# Napkin Runbook

## Curation Rules
- Re-prioritize on every read.
- Keep recurring, high-value notes only.
- Max 10 items per category.
- Each item includes date and Do instead.

## Execution & Validation (Highest Priority)
1. **[YYYY-MM-DD] Short rule**
   Do instead: concrete repeatable action.

## Shell & Command Reliability
1. **[YYYY-MM-DD] Short rule**
   Do instead: concrete repeatable action.

## Domain Behavior Guardrails
1. **[YYYY-MM-DD] Short rule**
   Do instead: concrete repeatable action.

## User Directives
1. **[YYYY-MM-DD] Directive**
   Do instead: exactly follow this preference.
```

- Adapt the categories to the project, but keep the category structure and the priority ordering.

- Do not use raw journal-style entries.

## Update during work

- Update the napkin whenever work teaches something reusable.

- What qualifies: frequent gotchas or surprising behavior in this project or toolchain, user directives that affect repeated behavior, non-obvious tactics that repeatedly work.

- What does not qualify: one-off timeline notes, verbose postmortems without a reusable action, pure mistake logs without Do instead guidance.

- Each entry needs the date added, a short rule title, an explicit Do instead line, and concise action-oriented wording.

## Keep the napkin separate from memory

- The napkin holds project execution rules, such as which command fails on this repo or which format the user wants. Durable facts about the user, decisions and commitments belong in Muse memory, not in the napkin.

- Never write secrets, keys, tokens or passwords into a napkin.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a correction applies to every project rather than one, record it in memory instead of copying it into each napkin.
