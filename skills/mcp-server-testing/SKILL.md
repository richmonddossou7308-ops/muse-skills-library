---
name: mcp-server-testing
description: Tests and evaluates MCP servers — Inspector, the official conformance suite, agent evals with verifiable answers, transcript-driven description iteration, tool-selection accuracy, CI regression gates, load tests. Use when the user asks to test, evaluate, verify, or measure an MCP server or its tool selection. Not for fixing server code (implementation), security hardening (mcp-server-security), auth flows, or generic unit testing of non-MCP code.
---

# mcp-server-testing

Source: Paldom/mcp-server-skills (skills/mcp-server-testing), retrieved text-only 2026-12-11. Note: upstream references/scripts not bundled here; the method below is self-contained.

## When to use this skill

- Verifying an MCP server works at protocol level and that an agent can actually use it.
- Measuring tool-selection accuracy or eval accuracy against a live server.
- Setting CI regression gates for tool handlers and descriptions.

## When NOT to use this skill

- Fixing the bugs testing finds (stdout pollution, lifecycle, schema code) — implementation work.
- Security checklists/scans — use `mcp-server-security`. Auth flow issues — OAuth triage.
- Generic unit testing of non-MCP code, or choosing LLMs.

An MCP server's quality metric is **agent task success**, not endpoint coverage. Unit tests catch code bugs; they say nothing about whether an agent with zero context can pick the right tool and finish a real task. This skill encodes the missing layers: protocol verification (Inspector + conformance) and agent evaluation (verifiable tasks + transcript-driven iteration) — the methodology agents skip, producing servers that "work" and fail in use.

## Workflow

### 1. Gate 0 — build and start

`tsc`/`py_compile` passes; the server starts; env validation fails loudly. Unit-test business logic as plain functions — if logic is only testable through the protocol, the layering is wrong.

### 2. Protocol verification with Inspector

```bash
npx @modelcontextprotocol/inspector node dist/index.js   # or any launch cmd
uv run mcp dev server.py                                  # python shortcut
```

Web UI (localhost:6274) + CLI mode for scripting. Exercise **every** primitive: each tool with valid input, at least one error path each (expect `isError` results with recovery text, not protocol errors or crashes), empty-result behavior (explanatory text, never nothing), oversized-input rejection. Works-in-Inspector-but-not-in-client points at stdout pollution, paths, or env. Keep Inspector current (CVE-2025-49596 affected versions before 0.14.1).

### 3. Conformance suite

```bash
npx @modelcontextprotocol/conformance server --url http://localhost:3000/mcp
npx @modelcontextprotocol/conformance list        # available scenarios
```

Official scenario-based checks of lifecycle/transport/feature behavior (`--spec-version` selects the revision). Triage every failure; a server that passes Inspector clicking but fails conformance has protocol bugs real clients will find.

### 4. Agent evals — the quality gate

1. Write **~10 evaluation questions** against real data: independent, **read-only**, complex (multi-hop, paraphrased so keyword search can't shortcut), each with ONE stable, verifiable answer and a declared format.
2. **Solve each yourself with the tools** before accepting it — unsolved questions are diagnostic, wrong answers are poison.
3. Lint the suite (counts, duplicates, stability heuristics, answer-leak check).
4. Run through an agent harness against the live server; score exact-match; record accuracy, tool calls, latency, tokens, and the agent's own feedback.
5. **Read the failing transcripts** — this is where descriptions get fixed. Propose description/schema edits, keep a held-out subset, re-run.

### 5. Tool-selection accuracy as a classification eval

When agents pick wrong tools: build prompt→expected-tool pairs, run selection-only evals offline (cheap, no execution), fix by rewriting overlapping descriptions — not by prompt-tuning the agent. Add description-overlap detection to CI so a future edit can't silently re-collide two tools.

### 6. Regression gates in CI

Every tool-handler or description change runs: build, conformance (or a scripted Inspector CLI pass), the eval suite (fail under threshold), schema snapshot diff (breaking-change alarm), plus stdio-hygiene and security checks. A failing eval blocks merge exactly like a failing unit test.

### 7. Load test remote servers

Drive realistic `tools/call` POSTs at the MCP endpoint (headers matter: `Content-Type: application/json`, `Accept: application/json, text/event-stream`) with a representative tool mix; thresholds fail the run (e.g. error rate <1%, p95 < 500ms); include one expensive tool and watch sessions/auth under concurrency.

## Output spec

A tested server: Inspector pass over every primitive incl. error/empty paths; conformance suite green (failures triaged in writing); an eval suite of ~10 verified questions with a baseline accuracy report (accuracy, tool calls, tokens) and at least one transcript-driven improvement cycle completed; CI running build + conformance + evals + schema diff; load-test thresholds for remote deployments.

## Gotchas

- **Self-evaluation is near random** — grade eval answers by exact match or a *different* session/model, never the agent that produced them.
- Compare against a **no-server baseline** once: if the agent scores the same without your server, the server is context tax (redesign, don't ship).
- Answers must be **stable**: no "current"/"latest"/live counts; fixed time windows; historical data. Dynamic answers make accuracy noise.
- Don't overfit: descriptions tuned on the full suite memorize it — hold out.
- Eval questions must not require writes; destructive-path testing belongs in guardrail regression against fixtures.
- Model upgrades shift selection behavior — re-run selection evals when the client's default model changes, not just when your code changes.

## Success criteria

- Inspector + conformance pass on every primitive, including error and empty paths.
- ~10 verified eval questions with a baseline accuracy/tool-call/token report and one transcript-driven fix cycle done.
- CI gates on build, conformance, evals, and schema diff; remote servers have load thresholds.

## Worked example

A weather MCP server exposes `get_forecast`, `get_alerts`, and `search_locations`.

1. Inspector: call each tool validly, then with a bad location, an empty query, and an oversized payload; expect `isError` with recovery text.
2. Conformance suite against the HTTP endpoint; triage any lifecycle/transport failures in writing.
3. Write 10 eval questions ("Which city had a flood alert on 2026-03-14?") with stable, verifiable answers; solve each yourself first.
4. Run the eval through an agent harness; if the agent picks `get_forecast` for alert questions, the descriptions overlap — rewrite them, hold out 3 questions, re-run.
5. Compare against the no-server baseline: if the agent answers as well without the server, the server adds context tax, not value.
6. Wire build + conformance + evals + schema diff into CI before merging description changes.

## Baseline report to publish with the server

- Eval accuracy with counts, median tool calls, tokens per task.
- Tool-selection accuracy on the prompt→tool set.
- Conformance result and Inspector error/empty-path coverage.
