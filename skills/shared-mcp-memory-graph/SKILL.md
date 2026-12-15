---
name: shared-mcp-memory-graph
description: Cross-agent shared memory architecture using the official MCP knowledge-graph server (@modelcontextprotocol/server-memory) so two or more agents read and write ONE graph. Use when wiring agent X and agent Y to the same memory/knowledge graph, transferring durable facts between agents, or debugging a memory graph that fragments per-agent or fails to parse. Covers the JSONL format, the MEMORY_FILE_PATH fragmentation gotcha, corruption repair, seeding, and end-to-end verification. Not for designing memory policy/consolidation (use agent-memory-consolidation) or a single agent's private memory store.
---

# Shared MCP Knowledge Graph (cross-agent)

Source: kmoon0001/hermes-skills (skills/shared-mcp-memory-graph, MIT, v1.3.1), retrieved text-only 2026-12-11; personal paths generalized.

## When to use this skill

- "Let agent X and agent Y share the same knowledge / memory graph."
- Agent-to-agent knowledge transfer (IDs, architecture decisions, failure modes, conventions).
- A shared graph that silently fragments (each agent sees its own) or fails to parse.

## When NOT to use this skill

- Deciding what to remember or how consolidation corrupts memory — use `agent-memory-consolidation`.
- Choosing a memory storage architecture in general — use `agent-memory-systems`.
- One agent's private, single-tool memory — no sharing machinery needed.

Make two or more AI agents share ONE knowledge graph so each reads what the other writes. The canonical server is `@modelcontextprotocol/server-memory` (the official MCP "memory" / knowledge-graph server).

## Critical format gotcha (verified 2026-07-12, server v2026.7.4)

**This server reads/writes JSONL (`memory.jsonl`), NOT the legacy `memory.json` array.** Its loader reads the file, splits on newlines, and `JSON.parse`s **each line**. A single JSON object fails with `Expected property name or '}' at position 1`.

- Store the graph as **one JSON object per line**: `{"type":"entity","name":...,"entityType":...,"observations":[...]}` then `{"type":"relation","from":...,"to":...,"relationType":...}` per line.
- File extension MUST be `.jsonl`. A `.json` file is silently misread even if valid.
- Convert a seeded `memory.json` array to JSONL: one line per `entities[]` entry (as `type:"entity"`) and one per `relations[]` entry (as `type:"relation"`).

## Critical corruption gotcha — two JSON objects on one line

**Symptom:** `read_graph` fails with `"Unexpected non-whitespace character after JSON at position N"`, and every tool that reads the file fails, though the file looks valid at a glance.

**Cause:** two complete JSON objects written to the SAME line without a newline separator. The loader reads them as one line; `JSON.parse` consumes the first object and chokes on the rest. This happens when a writer appends objects without inserting `\n` between them (e.g. `writelines()` with missing newlines).

**Detection:** scan each non-empty line counting top-level objects with a brace-depth counter; any line with more than one complete object is corrupted.

**Pitfall:** naive `}{` string splitting corrupts files where `}{` appears inside JSON string values. Always use a brace-count parser that respects string boundaries and escapes.

**Fix:** split concatenated objects with a string-aware state machine (track brace depth, in-string, escape), rewrite the file with exactly one object per line, then verify every line parses with `json.loads`.

**Prevention — atomic write pattern:** any code modifying the graph uses a read-modify-write cycle guaranteeing one object per line; when appending, ensure the last line ends with `\n` first. Safest is rewriting the whole file with each line `\n`-terminated. This corruption silently blocks ALL graph tools until repaired, so prevention matters more than repair.

## Critical fragmentation gotcha

If `MEMORY_FILE_PATH` is NOT set, the server falls back to a local default inside the npx cache dir — NOT a shared location. Two agents with `env: {}` each get their OWN isolated graph. The shared graph only exists if BOTH agents point `MEMORY_FILE_PATH` at the **same absolute path**.

1. Pick ONE absolute path for `memory.jsonl`.
2. Set `MEMORY_FILE_PATH` in BOTH agents' MCP configs to that exact path.
3. Create and seed the file.
4. Restart the agents — MCP servers load at startup, no hot-reload.

Generic config shape (adapt key names to each client):

```yaml
mcp_servers:
  shared_memory:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-memory"]
    env:
      MEMORY_FILE_PATH: "/absolute/path/to/memory.jsonl"
    timeout: 120
```

## Verify the wiring end-to-end (do not skip)

Don't assume it works from config alone. Prove the server reads AND writes the shared file:

1. Spawn the server with `MEMORY_FILE_PATH` set.
2. Send JSON-RPC: `initialize` → `notifications/initialized` → `tools/list` (expect 9 tools) → `tools/call read_graph` → `tools/call create_relations` with a test relation.
3. Confirm the test relation appears in the `.jsonl` file on disk, then remove it to keep the graph clean.
4. Repeat from the second agent and confirm it sees the same graph.

Note: the server emits a non-JSON logging line mixed into stdout — a frame parser must split on complete `{}` objects (brace-depth counter), not on newlines only.

## Seed content pattern

Seed entity types that pay off across sessions: agents (IDs, model), integrations (gateway URL, auth recipe), failure patterns, conventions (source-of-truth rules), tools (version, path), repositories, configurations — then `relations` linking them (e.g. `<Agent> evaluated_via <Integration>`, `<Agent> exhibits_failure <FailurePattern>`).

## Knowledge syndication workflow

After any major task where durable facts were discovered, proactively syndicate — if the user has to prompt you to save context, you missed the trigger:

1. **Audit** candidates: session resolutions, architecture decisions, failure modes, conventions.
2. **Cross-reference** existing entities to avoid duplicates.
3. **Construct entities + relations** with the right entityType.
4. **Write atomically** — full file rewrite when adding 3+ entities; appends only for 1–2 entries.
5. **Verify** every line parses as valid JSON.

Do NOT syndicate environment-specific failures, transient errors, or session-specific narratives — they waste graph capacity and misdirect other agents.

## Point each tool at the bridge

Wiring the server makes the graph technically shared, but each tool only reads its OWN guidance files. Add a one-line "shared memory bridge" pointer (path + "write cross-tool facts there once") to every guidance/steering file the tools read (`AGENTS.md`, `CLAUDE.md`, steering files), then grep each file to confirm the pointer is present. With 3+ writing agents, add a gatekeeper convention (single writer or locked merge) to prevent silent overwrites.

## Success criteria

- Both agents list the same 9 memory tools and read the identical graph; a test relation written by one is visible to the other and on disk.
- `memory.jsonl` has exactly one JSON object per line and every line parses.
- `MEMORY_FILE_PATH` is the same absolute path in every agent's config; no agent falls back to its npx cache.
- Each tool's guidance files contain the shared-bridge pointer.
