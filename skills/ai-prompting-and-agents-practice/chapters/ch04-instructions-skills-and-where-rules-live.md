# Chapter 4: Standing Instructions, Skills and Where Rules Live

## Purpose
An agent setup has four jobs to place: what it must always know, what methods it repeats, who does bulky work, and what it can reach. This chapter covers standing instructions, reusable skills, templates and hooks: how long they should be, how they load, how to write the description that triggers a skill, and how to test whether a skill actually helps. Evidence labels: **platform-statement**, **primary-source**, **practitioner**, **general**. File names, size limits and loading rules are platform specifics; re-check the current documentation.

## 4.1 The four components and what each is for
- **Principle**: An agent setup is made of context, skills, subagents and connectors, each with one job. Context holds what the agent must always know. Skills hold repeatable methods. Subagents handle bulky work. Connectors give access to external data.
- **How it works**: A general agent becomes a task-specific one through a project instruction file read at session start, reusable skills, subagents and connections. A connector gives access to data or a tool; a skill teaches a method. If the data cannot be reached, add a connector; if it is reachable but worked on the wrong way, add a skill. Some plugins bundle both.
- **Moves**: Decide by the failure you see. Teach the skill what you repeat in every chat (a client's tone, the structure of a report).
- **Evidence**: platform-statement (component names and behaviour are platform specifics).
- **Trade-off**: More components give more control and more constant context (4.4).
- **Does not hold when**: The task is a single chat; no setup needed.

## 4.2 Standing instructions: short, stable, only what cannot be inferred
- **Principle**: Standing instructions are read in every session and cost attention each time, so keep them short and limit them to what the agent cannot work out by reading the project.
- **How it works**: Long instruction files consume context and reduce how closely they are followed. Rules that cover only part of the work belong in on-demand files that load when that part is used. Persistent instructions can exist at several levels (workspace, project, personal); when they conflict the more personal level usually prevails. In long conversations a builder follows persistent instructions less consistently, so the always-loaded rules should be few, clear and direct. Two contradictory instructions may be resolved arbitrarily, so remove contradictions rather than leave the agent to choose.
- **Moves**: For a chat, standing instructions should be few, concrete and checkable: role, language, cite sources and do not invent figures, output format; avoid long lists of style rules. For an agent project, write facts it cannot discover from files (rules, constraints, processes, decisions) because it cannot see what is not in the project. Start simple and add a rule when the same mistake repeats; do not copy whole style guides in. One platform recommends keeping the always-loaded file to a few hundred lines at most; treat that as a platform specific.
- **Evidence**: platform-statement; general (placement tests).
- **Trade-off**: Brevity improves adherence but omits detail; detail belongs in files loaded on demand.
- **Does not hold when**: The platform loads instructions differently than described; check how it loads.

## 4.3 Where a rule lives: instructions, skill or hook
- **Principle**: Choose where a rule lives by how strictly it must hold.
- **How it works**: A rule that applies to almost every task goes in standing instructions. A procedure for one task type goes in a skill. A rule that allows no exception goes in an automatic hook or a setting, because a model may decide not to follow an instruction. If an agent ignores an instruction, the always-loaded file may be too long to be followed reliably, or the rule needs enforcement rather than emphasis.
- **Moves**: For each rule ask: almost every task? Only one task type? Must it always hold? Shorten the always-loaded file first; enforce must-never-skip rules with a hook. Adding emphatic words does not restore a lost rule.
- **Evidence**: platform-statement.
- **Trade-off**: Enforcement is rigid and sometimes blocks legitimate exceptions.
- **Does not hold when**: The rule is a preference, not a constraint; leave it as an instruction.

## 4.4 Skills: loaded in stages, triggered by the description
- **Principle**: A reusable skill is a set of instructions loaded when its description matches the task, so the description decides whether it is used at all.
- **How it works**: The name and description stay loaded in every session; the body loads when the skill is invoked; supporting files load only when called. Many skills can be installed without bloating context, but each one adds a constant slice of context, so a large set of skills and connectors adds constant load. How many skills is too many is unknown from the source cards; keep few and remove unused ones.
- **Moves**: Create a skill when the same instructions, checklist or multi-step procedure is pasted repeatedly. Write the description to say what the skill does and when to use it, in the third person, with the main use case first and the phrases users would actually say; avoid vague labels. Make each description clearly different from the others. Keep the main file lean (platform guidance suggests a few hundred lines at most) and move palettes, examples, style guides and reference material into supporting files. Build a writing or analysis skill from a fixed set of sections, not one long prompt. A repeated prompt belongs in a reusable file. Costly workflows (batch generation, spend) can be set to run only when invoked by hand, so the agent cannot start them itself.
- **Evidence**: platform-statement (staged loading, description as trigger); practitioner (anchor a skill to the real audience and competitive set rather than generic rules; one user's account).
- **Trade-off**: A precise description loads the skill at the right time but a wide one loads it too often.
- **Does not hold when**: The skill system of the platform in use works differently; check current documentation.

## 4.5 Test a skill before trusting it
- **Principle**: Compare an agent's output with and without a skill, on real past requests, before deciding that the skill helps.
- **Moves**: Run the same real tasks in both conditions and score the results against a checklist. Keep the skill only if the comparison shows a gain. Judge a delegated routine after a trial week by time saved, errors and corrections, not by impression, and move rules that always apply into the instruction file.
- **Evidence**: general.
- **Trade-off**: Testing takes an afternoon; an untested skill can add cost and noise.
- **Does not hold when**: There are no past requests to compare; collect a few first.

## 4.6 Templates, plugins and third-party skills are other people's instructions
- **Principle**: Every line of a downloaded template shapes the agent's behaviour, and plugins and third-party skills can run code with your privileges.
- **How it works**: A template may carry outdated tools, contradictory rules or missing data rules. A plugin or skill package can carry scripts, hooks and server configuration; permission prompts cover tool calls, not every process a plugin starts, and automatic updates can change files later.
- **Moves**: Before use, read the role and boundaries, the data rules (missing data must be declared, not invented) and any outdated or contradictory lines; shorten and adapt rather than add rules. Before installing a package, read its hook definitions, server configuration and bundled scripts, and check its source. Install only from sources you trust; recheck after updates.
- **Evidence**: platform-statement (security guidance and auditing instructions).
- **Risk**: Installing instruction packages from unknown sources. Safe alternative: install only from sources you trust and review what they execute.
- **Does not hold when**: You wrote the package yourself and review its changes.

## 4.7 Levels, scoped files and private preferences
- **Principle**: Persistent instructions exist at several levels and should be placed by who they concern; the always-loaded part stays small and direct.
- **How it works**: Workspace, project and personal levels exist in some products, and when they conflict the more personal level usually prevails. In long conversations a builder follows persistent instructions less consistently, so the always-loaded rules should be few and written as short points, with reusable procedures in on-demand skills. Rules for part of a project can attach to the folders they concern.
- **Moves**: App-specific facts (purpose, data model, architecture, security needs) at project level; shared conventions (naming, preferred libraries, tone, what to avoid) at workspace level; personal preferences at personal level. A short set of stable lines for a chat: professional role, language and tone, preferred formats, what to avoid; review it every few months and move task-specific rules out so they do not distort unrelated work. Split topics into separate files, import shared files rather than copying them, review for contradictions after each change, and keep private preferences, keys or client data out of versioned files: use a local excluded file and environment variables.
- **Evidence**: platform-statement (level names and priorities are product-specific); general.
- **Sources disagree**: recommended sizes differ between documents and tools: an always-loaded file "well under about 200 lines" (one tool), a rule file "under about 500 lines" (another), and "a few hundred lines at most" in 4.2. Treat all as dated guidelines, and shorten first when the agent ignores a rule.
- **Risk**: Putting private preferences, keys or client data into versioned instruction files. Safe alternative: a local excluded file and environment variables.
- **Trade-off**: More files and levels to keep consistent against a smaller always-on load.
- **Does not hold when**: A single-person, single-project setup where one short file is enough.

## 4.8 Skills: triggers, exclusions, manual start and location
- **Principle**: A skill's description is the trigger; a skill that causes real effects starts only by hand; and a skill built for writing is assembled from fixed sections, not one long prompt.
- **How it works**: The description is what the tool matches against the request, so the skill's core procedure stays in the main file and detail sits in separate files referenced by name. Loaded content stays in context and costs on every turn. A skill kept only in a personal folder may be unavailable to scheduled cloud runs, which see only the account or the repository (ch10).
- **Moves**: Write one or two concrete sentences in the third person with specific keywords; also state what the skill does not do and the requests that should not trigger it (a tip from one practitioner). Mark skills with real effects (a deployment, a send, a publication, a spend) so the model cannot start them on its own, keep the trigger with the user and require an approval step before any external effect. Build a writing skill from: audience and goal of each piece; structure (opening, development with a concrete example, closing invitation); style rules (short sentences, no jargon, maximum length); three to five of your best pieces as examples of rhythm to imitate, not to copy; a list of tics to avoid (generic openings, lists of three everywhere, repeated long dashes); and a final checklist (every figure verifiable, no client names, one thing only you could say). Platform guidance suggests keeping the main skill file under about 500 lines (dated; re-check). Skills in a project hold repeated methods; a repeated prompt becomes a reusable file.
- **Evidence**: platform-statement (description as trigger, staged loading, manual-start flag whose name depends on the tool); practitioner (exclusions, the writing-skill sections).
- **Risk**: A skill that can publish or send on its own acts on a wrong guess. Safe alternative: manual start and approval before any external effect.
- **Trade-off**: Narrow triggers miss some requests; wide ones fire too often.
- **Does not hold when**: The platform's skill system loads differently; check the current documentation.

## Practical checklist
1. Four jobs placed: always-known, methods, bulky work, access.
2. Instruction file short; per-task rules in on-demand files; no contradictions.
3. Must-always-hold rules enforced by a hook or setting.
4. Skill description says what and when, in the words users say.
5. Skill tested against real past requests, with and without.
6. Third-party templates and packages read before use.

## Common mistakes
- A very long always-loaded file that the agent follows loosely.
- A skill description like "helps with writing".
- Treating emphasis as enforcement.
- Installing a package without reading what it runs.

## When NOT to apply
- A one-off task; a pasted prompt is enough.
- Rules that change daily; keep them in the conversation or a state file (ch03).
