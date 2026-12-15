# Claude Mem

Take notes during work and resume the next day where the work stopped, using Muse memory plus a written handoff.

Source: claude-mem by thedotmack (thedotmack/claude-mem on GitHub), Apache License 2.0. The original is a Claude Code plugin: hooks capture every session into a local SQLite database and MCP tools search it. That plugin cannot run in Muse, so it is not installed here. No hooks, no worker, no local server, no cloud sync. Only the method is installed, adapted to the tools Muse already has.

Use this skill when the user says handoff, resume where we left off, what did we do last time, did we already solve this, or wants to step away and continue later. Also use it at the end of a long task so the next session can pick it up.

## Resume from previous work

- Muse already keeps durable memory. Search it first with `muse.memory_search`, using two or three phrasings close to the user's words, and read the matching notes with `muse.memory_get`.

- Never fetch full details without filtering first. Search returns short index rows, so pick the relevant ones and read only those in full.

- When the answer needs the exact bytes of an earlier tool result, such as the exact diff or the exact command output, re-read the file or re-run the command instead of trusting a summary.

- If memory has nothing on the topic, say so plainly and start fresh instead of inventing a previous session.

## Take notes worth resuming from

- During work, record decisions, corrections and resolved failures in memory through the parent agent's report, and keep them factual, concise and tied to evidence.

- Do not save secrets, keys, tokens, passwords or whole transcripts.

## Write a handoff at the end of a long task

- When a session is getting long, the same broken solution keeps being retried, or the user wants to step away, write a `HANDOFF.md` in the project root. Follow `references/handoff-SKILL.md` for the full method.

- The handoff holds: the goal as one paragraph describing the end state, the current state with what works and what is broken including error messages verbatim, every file in play with one line on why it matters, what has been tried and why each attempt failed, the current best theory, ordered next steps a fresh session can start immediately, key constraints and things explicitly ruled out, and memory pointers with the search queries worth re-running.

- Write the handoff for a fresh Muse session, not for the user. The user knows what happened. The fresh session does not.

- Be ruthlessly specific. Vague next steps are useless. Name file paths, function names and commands.

- After writing it, tell the user the file exists and that the next session should start by reading `HANDOFF.md` and the memory search results, then continuing from the next steps.

- A handoff is a scratch file. Delete it once the new session has picked it up, or add it to `.gitignore`.

## What is not installed

- The Claude Code hooks, the bun worker, the SQLite observation store, the MCP search tools and the cmem.ai cloud sync are not installed and cannot run in Muse. Do not claim they are available and do not try to start them.

- The cloud sync skill needs a paid cmem.ai account and a token that must never be pasted into chat. It is not installed here.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- For a short task, a one-paragraph summary in the final report is enough. Write a full HANDOFF.md only when the work is long, stuck or paused for later.
