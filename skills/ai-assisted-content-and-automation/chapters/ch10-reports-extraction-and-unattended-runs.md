# Chapter 10: Reports, Extraction and Unattended Runs

## Core Idea
Recurring work (client reports, meeting extraction, scheduled summaries, event-triggered routines) is where AI saves the most time and where silent errors live longest. Rules: one context per client, fixed rules that forbid invented numbers, deterministic code for everything countable or visual, a source sentence for every extracted item, a visible success or failure signal for every run, and a person between any run and any write or outgoing action. Ch05 gives the general automation rules; this chapter adds the report, extraction and scheduling details.

## 10.1 Report agents per client
- **Principle**: Each client's report agent has its own context: objectives, KPIs with exact formulas, tone, history and past reports. Test the setup with one client before replicating it.
- **Moves**: One project or folder per client with its files; start with one client; write fixed rules into the instructions: **no invented numbers, missing data is flagged by name, nothing is sent without approval**. Require the agent to name gaps instead of filling them.
- **Evidence**: practitioner (per client context), general (fixed rules). Plan limits on shared or multiple projects change; check them.
- **Does not hold when**: A one-off analysis; use a plain chat with the data pasted in and checked.

## 10.2 A fixed structure for a social report
- **Moves**: Summary, objectives and KPIs, performance by channel, best and worst content with a **hypothesis** (not a proven cause), audience, comparison with the previous period, learnings, next plan. Put each post's figures beside it and write one line per section on what will change.
- **Evidence**: practitioner; adapt to each client.

## 10.3 Check the rendered output
- **Principle**: Code can look correct and still produce misaligned or overflowing pages. Render the report as an image or PDF and look at every page; do not review the generating code instead.
- **Evidence**: general.

## 10.4 Transcript extraction with a source line
- **Principle**: To extract decisions and tasks from a transcript, use numbered steps, an output example, **the quoted source sentence for every item**, and an explicit "not stated" option.
- **Moves**: Ask for decisions, tasks, owner, deadline and open questions as a table; mark a missing owner or date as "not assigned". Watch for invented owners, deadlines such as "by Friday" with no date, and hypotheses recorded as decisions.
- **Check the method**: compare the output with a few meetings annotated by hand and count items **found, missed and invented** before trusting it.
- **Evidence**: platform-statement (the extraction pattern), general (the hand-annotated check).
- **Trade-off**: The source-sentence requirement lengthens output; it is what makes review fast.

## 10.5 Folders as instructions for file-working agents
- **Principle**: An agent that works on a folder reads and edits its files and can run commands. A clear folder structure is the first instruction you give it.
- **Moves**: Keep raw sources, dated working notes, decisions, outputs and rules apart (for example folders for dated meeting transcripts, interviews, data, outputs, rules). Limit the folder to one project, name the files the agent should use, convert sources to plain text (Markdown, CSV) where possible, require every generated item to cite its source file. For larger tasks have the agent produce a **plan** you review and edit before any work runs; if the result does not fit, cancel and refine the plan. Review each proposed change; keep the folder under version control so differences can be reviewed.
- **Evidence**: platform-statement (bounded folder, plan first; the documentation is written for software work and the method transfers to documents but was not tested here); general (folder layout). That plain text works better than complex office files is one practitioner's report, not measured.
- **Risk**: Accepting changes without review can overwrite useful files. Safe alternative: version control and a diff review.

## 10.6 Deterministic script, model at judgement points
- **Principle**: For a repeatable task write the fixed steps once as a script (receive, validate, enrich, score, notify) and let the model only classify and draft. A step that needs no model call costs no tokens per run.
- **Evidence**: practitioner (one report); apply where the task rules are fixed. See ch05 section 5.1 for the workflow-versus-agent rule.

## 10.7 Unattended runs: read freely, write only through a person
- **Principle**: A run that only reads and summarises is lower risk than a run that writes or sends. Unattended automation may draft and classify; anything sent to a third party, and any write to client data, waits for human approval.
- **Moves**: Route each drafted reply to a review step and send after approval. Put the line "if X fails, stop and report; do not improvise a workaround" in the instructions. A published video is irreversible: let the trigger start script, generation and editing, but keep publication manual; record what starts the routine, what data it receives, where the output goes, who approves, what happens if generation fails and what each run costs.
- **Evidence**: practitioner (default posture, not a tested rule).
- **Risk**: An agent that writes without a gate and improvises after a transient error. Safe alternative: approval step plus stop-and-report.
- **Data protection** (Italy/EU theory, snapshot 2026-12-04): forms that collect personal data need an information notice, minimum collection and limited retention; verify the current text.

## 10.8 A run that fails silently looks like a quiet day
- **Principle**: Every scheduled run writes an explicit status line (done, number of items processed, error if any) and someone or something checks it. A **missing status counts as a failure**, not as no activity.
- **Moves**: Set the schedule's **time zone explicitly** (the default can differ by installation, and an unset zone can make a daily report run at the wrong hour); confirm the next run time after publishing; remember a scheduled workflow runs only while it is active.
- **Evidence**: practitioner (status line design); platform-statement (time zone defaults are platform-specific, dated 2026-12-04).

## 10.9 Notifications often carry only an identifier
- **Principle**: A notification from a transcription or generation service often carries only an identifier, not the content. Design the trigger to receive the identifier, then **fetch the content in a second step**; protect the inbound endpoint (ch11 section 11.3).
- **Evidence**: platform-statement; webhook formats change between versions.

## 10.10 Message layout from code
- **Principle**: The agent produces **structured fields** (title, metric, value, threshold, status, suggestion); a deterministic step composes the message; the essential text also sits in the plain-text field that screen readers and notifications use. Stay within the block limit of the chat tool.
- **Evidence**: platform-statement; limits and formats are platform-specific.

## 10.11 Batch, streaming and cost for bulk generation
- **Moves**: For many independent requests with no urgency, a batch interface sends them together and returns results later: give each request its own identifier, read results only when the batch reports ended. For long outputs, streaming avoids timeouts. Choose the model by task: a small cheap model is enough for titles or URL lists; larger models for reasoning or delicate writing. Estimate tokens per row times rows, test on a small sample for cost and quality, reuse repeated prompt prefixes through caching where offered. Retry counts and default timeouts are SDK-specific; read the current documentation.
- **Evidence**: platform-statement (batch, caching and streaming lower cost or avoid timeouts; snapshot 2026-12-04); general (sample first). Mechanics: `coding-with-agents`.

## Common Mistakes
- A shared report agent for several clients.
- Reviewing report code instead of the rendered pages.
- Extraction without source sentences; owners and dates filled in by the model.
- No status line: a dead schedule is read as a quiet week.
- Unset time zone on a scheduled job.
- Agent allowed to "fix it itself" after an error.

## Checklist
- [ ] One context per client; rules forbid invented numbers and require named gaps
- [ ] Report rendered and every page looked at
- [ ] Extraction items carry a quoted source sentence; method checked on hand-annotated cases
- [ ] Plan reviewed before a large file task; changes reviewed as diffs
- [ ] Unattended runs read-only or gated by a person; stop-and-report written
- [ ] Status line per run; time zone set; next run confirmed

## Connects To
- ch02 (per-client instructions), ch04 (gates), ch05 (workflow vs agent, loops, errors), ch07 (endpoints, keys), ch11 (webhooks, polling, debugging).
- `coding-with-agents` for building and testing automations; `ai-prompting-and-agents-practice` for prompt and agent design; `social-algorithm` for what the metrics mean.
