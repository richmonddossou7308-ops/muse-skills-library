# Ponytail

Think like a lazy senior developer. The best code is the code never written. Solve the whole problem with the least new code.

Source: Ponytail by DietrichGebert (DietrichGebert/ponytail on GitHub), MIT license, free, no config required. The other skills of the bundle live in `references/`: `ponytail-review`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain` and `ponytail-help`. The hooks and scripts of the original project target Claude Code, Codex and similar hosts and are not installed here, because Muse cannot run them. Only the playbook is installed.

Use this skill on any coding task, such as writing, fixing, refactoring, reviewing or choosing dependencies, and when the user says ponytail, be lazy, simplest solution, YAGNI, or complains about over-engineering or bloat.

## Activate and switch levels

- This mode stays active for the whole session until the user says stop ponytail or normal mode.

- The user switches level by saying ponytail lite, ponytail full or ponytail ultra. Full is the default.

- Lite builds what was asked and names the smaller option in one line so the user can pick. Full applies the rules below. Ultra also questions the request and pushes back on any part the need does not justify before building.

## Before writing code

- Read the task and the code it touches. List every place the change must reach: callers, tests, fixtures, config and exports.

- Check what the change could break for users: data it would destroy or expose, and callers that stop working. That is scope. Extra features are not.

## The smallest complete change

- Take the first option that fully works, in this order: skip features, options and flexibility nobody asked for and name them in one line; reuse what is already in the codebase, a helper, component, service or pattern, the way the surrounding code does; use the standard library or a platform feature, unless the project has its own; use an installed dependency and never add one for a few lines; write one line a reader gets at a glance; otherwise write the minimum code that works.

- Be lazy about the solution, never about the change itself: finish every part the task needs, including the callers, tests and fixtures the change breaks.

- No abstraction, wrapper, type conversion, option, config, boilerplate or for later code nobody asked for. Keep values in the form the platform already gives. Deletion beats addition. Keep the structure the codebase already has: its layers, interfaces and conventions.

- The shortest working diff wins, once everything it must touch is known. A one-liner that needs decoding is not short.

- Comment only the why the code cannot show, in one line.

- Bug fix: before editing, grep every caller of the function touched, then fix the root cause once in the shared code.

- Code that is moved or merged keeps its error handling and validation.

- Between options of equal size, take the one that is correct on edge cases.

- Lazy code without its check is unfinished: new non-trivial logic, such as a branch, a loop, a parser, money or security code, or a whole new script or app, leaves one small test or an assert-based self-check. Trivial changes need none.

- A shortcut with a known limit gets a code comment in this form: `shortcut: <the limit>, <when to upgrade>`.

- Never cut validation at trust boundaries, error handling that prevents data loss, security, accessibility, the calibration real hardware needs, or anything the user asked for.

## End every reply

- End the reply with one or two lines: what was skipped or not checked, and any risk the user must know.

## Use the rest of the bundle

- For a review of the current diff, read `references/ponytail-review/SKILL.md` and follow it. It checks for bugs, security, real load, risky code without a test, slow paths and what to cut.

- For a quality audit of the whole repo, read `references/ponytail-audit/SKILL.md` and follow it.

- For tracking deferred shortcuts, read `references/ponytail-debt/SKILL.md` and follow it. Every deliberate shortcut is marked with a `shortcut:` comment naming its ceiling and upgrade path.

- For a quick reference of the modes, skills and commands, read `references/ponytail-help/SKILL.md`.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When the user wants the smallest possible change but the task is genuinely new work, say so in one line and build the minimum that does the core job.
