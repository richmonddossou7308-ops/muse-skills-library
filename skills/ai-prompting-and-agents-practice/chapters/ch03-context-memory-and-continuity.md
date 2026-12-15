# Chapter 3: Context, Memory and Continuity

## Purpose
An agent or assistant has no memory between sessions and a finite working context inside one. This chapter covers how to keep the right information in front of the model, where to store what must last, and how to organise files so inputs do not mix with deliverables or one client's data with another's. Evidence labels: **primary-source**, **platform-statement**, **practitioner**, **general**.

## 3.1 Context is a finite resource
- **Principle**: Keep the smallest set of high-signal information in context and move bulky work out of the main context.
- **How it works**: Everything loaded (instructions, tool definitions, files, earlier turns) competes for the same window and costs money on every turn. Long intermediate results are better kept in files or inside delegated subtasks, with only a summary brought back.
- **Moves**: Load only what the task needs. Clear context between unrelated tasks. Delegate scanning of many items to a subtask and ask for a condensed summary; one report cites summaries of around one to two thousand tokens as typical, an orientation figure that depends on the task. Switch off connectors you are not using, because loaded tool definitions still take space (ch07).
- **Evidence**: primary-source (context-engineering guidance); platform-statement (cost practices).
- **Trade-off**: Leaner context is cheaper and sharper but can omit something the task needed.
- **Does not hold when**: The task depends on one large document read whole; then load it and keep everything else out.

## 3.2 No memory between sessions: continuity lives in files
- **Principle**: Each session starts empty, so continuity comes from files the agent reads and updates, not from memory.
- **How it works**: Two kinds of file with different jobs. Stable rules go in the always-loaded instruction file (ch04). Work in progress goes in a separate **state file** that the agent updates at each step and reads at the start of a new session. Some platforms keep automatic notes, but how much of them is loaded varies; check the current documentation.
- **Moves**: For long-running work, keep a state file: goal, decisions, status, next step. A conversational project feature may hold files for reading but not write back to them, so a master document that must stay current should live in a file you control, which the agent reads at session start and you update deliberately. Keep the root index of a folder structure short and routing-only: it says where each area lives, while status and details sit in the linked files, so one change does not force a rewrite of the index.
- **Evidence**: platform-statement (no cross-session memory by default); general (state file, index); practitioner (index and master-file opinion, one user's report; re-check against the current product).
- **Trade-off**: Discipline of updating files against the convenience of "it will remember".
- **Does not hold when**: Another memory mechanism is explicitly available and tested; verify it actually carries state before relying on it.

## 3.3 When a conversation drifts, restart with a summary
- **Principle**: In a long conversation the model tends to lose the thread; a short restart summary in a fresh conversation recovers the work more reliably than continuing.
- **Moves**: Write the goal, the important decisions and what has already failed; open a new conversation and paste the summary first. This also discards dead ends that would otherwise stay in context.
- **Evidence**: practitioner (one method, effect not measured).
- **Trade-off**: A few minutes writing the summary against a long conversation that keeps getting worse.
- **Does not hold when**: The conversation is short and on track.

## 3.4 One context set per client, raw data kept apart from outputs
- **Principle**: Keep one set of context files per client and never mix several brands or clients in one document or working context.
- **How it works**: Each client gets its own folder or project with palette, tone, product descriptions, references and channel formats. Inside a project, separate the folders by role so the agent does not mix inputs with deliverables: a context folder (profile of the brand or client), a folder for raw research with collection dates, one for analyses and one for final outputs.
- **Moves**: Give stable background once, through a project or workspace, rather than re-explaining it in every chat. Date raw material. Treat the folder structure as a proposal and adapt it.
- **Evidence**: general (data separation and structure, proposals not standards).
- **Trade-off**: Setup effort against fewer leaks and fewer wrong-brand outputs.
- **Does not hold when**: A one-off task for one person with no sensitive data.

## 3.5 Make the input specific to the real situation
- **Principle**: Output improves when the input is anchored to the real audience, market and competitors rather than to generic rules.
- **Moves**: Gather real customer statements and real competitor offers as input; write the context of reusable instructions from the actual market and audience, and check outputs against that context.
- **Evidence**: practitioner (one user's account, consistent with the general principle that specific context improves results; not measured).
- **Trade-off**: Collecting real material takes time that generic prompts skip.
- **Does not hold when**: The task is genuinely generic (a formatting job).

## 3.6 The one-page context document and the project workspace
- **Principle**: Keep stable background in one reusable place the tool can load, instead of re-explaining it in every chat. Material not stored there does not carry over to other chats.
- **How it works**: A project or workspace holds its own knowledge area and persistent instructions that apply to each chat in it, which standardises recurring work. A one-page document holds what the model cannot know: who you are or who the client is, the offer, the target customer, main competitors, tone with approved examples, goals, constraints, forbidden terms, a glossary that separates terms such as lead and customer, and sources with dates. Outdated facts mislead the agent, so the files need upkeep.
- **Moves**: One document or project per client or type of work, with style instructions, a fixed output template, three to five good examples and a list of things not to do. Update it whenever the client changes something. Keep only aggregated descriptions of end customers, never personal data (ch11, section 11.8; Italy/EU data-protection rules, snapshot 2026-12-04: verify the current text). Upload only material you may share with the tool. For an agent project, write short separate brand files (positioning, audience, tone, examples of good and poor texts, colours, fonts, what not to say), tell the instruction file to read them before writing any text, and let the agent ask one question at a time when something is missing, then summarise the answers into the files. Reference the files instead of pasting everything, and check what your plan includes.
- **Evidence**: platform-statement (projects, knowledge areas); general (the one-page contents).
- **Sources disagree**: one platform page says projects are available on all plans and, in another passage, only on paid ones, and says edits to instructions apply to existing chats in one place and only to future ones in another. Verify in the app; plan terms and limits are dated.
- **Trade-off**: Upkeep of the files against repeated explanations and cross-client leaks.
- **Does not hold when**: A one-off task.

## 3.7 Context rot and conversation state in workers
- **Principle**: Context has diminishing returns: as the window fills, a model recalls what is in it less reliably, so the smallest high-signal set works best. State that must survive across requests lives in a shared store, not in one worker.
- **How it works**: The degradation ("context rot") is described in one platform's engineering guidance and the point where it appears depends on the model. In a queued or multi-worker setup, memory kept inside one worker may not be seen by the next request (ch12, section 12.7).
- **Moves**: Include what the task needs rather than pasting everything "to be safe". Run the same prompt on more than one model before relying on it. Treat memory the agent writes as untrusted input (ch08).
- **Evidence**: platform-statement.
- **Trade-off**: Leaner context omits something occasionally.
- **Does not hold when**: One large document must be read whole (3.1).

## Practical checklist
1. What must the model know that it cannot see? Supply it.
2. What does it not need? Leave it out or move it to a file.
3. Where does continuity live: instruction file, state file, master file?
4. One folder per client; raw, analysis and final outputs separated.
5. Restart with a summary when a conversation drifts.

## Common mistakes
- Assuming an earlier session is remembered.
- One shared working context for several clients.
- A root index that holds the state itself and needs rewriting at every change.
- Loading every file "just in case".

## When NOT to apply
- Single short questions; context management is overhead there.
