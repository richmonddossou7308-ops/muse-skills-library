---
name: trace-multi-agent-system
description: Add observability to a multi-agent or agentic system (multiple agents, sub-agents, tool loops, handoffs) with a nested span tree showing who did what. Use when the user says "trace my agents", "my agent crew is a black box", "which agent failed", "debug my LangGraph/CrewAI/AutoGen/agent workflow", or "the agents loop forever". Not for debugging a single agent run from an existing trace (use debug-agent-from-traces) or first-time LLM tracing setup (use instrument-llm-observability patterns / agent-observability).
---

# Trace a multi-agent system

Source: ContextJet-ai/awesome-llm-observability (skills/trace-multi-agent-system, CC0-1.0), retrieved text-only 2026-12-11.

## When to use this skill

- A multi-agent system (crew, graph, sub-agents, handoffs) is a black box.
- An agent loops forever, silently does nothing, or blows the budget.
- You need per-agent cost, latency, and failure attribution across a run.

## When NOT to use this skill

- Diagnosing one wrong/empty/slow result from a trace that already exists — use `debug-agent-from-traces`.
- Measuring whether the agent completed the task — use `measure-agent-task-success`.
- A single LLM call with no agents or tools — plain LLM tracing suffices.

Multi-agent systems fail in ways single calls do not: an agent hands off bad state, a tool loop never terminates, a sub-agent silently fails and the orchestrator carries on. You cannot debug that from the final output. You need the full tree of who called whom.

## Get the structure right

Model the run as a nested span tree:

- **One root span** per user request or task.
- **One span per agent turn** (which agent, its role, its input state).
- **Child spans** for each tool call, retrieval, and LLM call inside that turn.
- **Handoff spans / events** when one agent passes control or state to another (record what was passed).

Most agent frameworks emit this if you turn on their tracing (LangGraph, CrewAI, AutoGen, OpenAI Agents SDK, LlamaIndex) or add OpenTelemetry instrumentation (OpenLLMetry, OpenInference auto-instrument several agent frameworks). Prefer the framework's built-in tracing, then fill gaps with manual spans.

## What to capture per agent

- **Identity + role** (`agent.name`, `agent.role`) so spans are attributable.
- **Input state and output** at each handoff (the #1 source of multi-agent bugs is corrupted or lost state between agents).
- **Tool calls** with args + results + errors.
- **Loop/iteration count** so runaway loops are visible.
- **Tokens + latency + cost per agent** (rolled up to the whole run) so you can see which agent is the expensive/slow one.

## Debug the common failures

| Symptom | Look at |
| --- | --- |
| Wrong final result | Walk the tree to the first agent whose output diverges from intent. Fix there. |
| Infinite / long loops | Iteration counts + repeated identical tool spans. Add a max-iterations guard. |
| One agent "did nothing" | A missing or errored subtree. A swallowed exception in a sub-agent. |
| Blows the budget | Per-agent token rollup. Usually one agent re-sending full context each turn. |
| Non-deterministic flakiness | Compare two traces of the same input side by side. |

## Verify

- Run one task and confirm the trace shows every agent turn, every tool call, and every handoff, nested correctly.
- Confirm per-agent cost + latency roll up to a run total.
- Break a sub-agent on purpose and confirm the failure is visible in the tree (not swallowed).

## Anti-patterns

- Logging only the orchestrator, so sub-agent behavior is invisible.
- No handoff/state capture, so you cannot tell where state got corrupted.
- No iteration count, so a runaway loop just looks like "it is slow and expensive."
- Treating a multi-agent bug as a prompt bug when it is really a state-passing bug between agents.

## Success criteria

- One trace per task shows the full nested tree: root, agent turns, tool/retrieval/LLM children, handoffs with passed state.
- Per-agent tokens, latency, and cost roll up to the run total.
- A deliberately broken sub-agent produces a visible errored subtree, not a silent gap.

## Worked example

A research crew (planner → searcher → writer) returns a report with invented citations.

1. Open the root span for that request; confirm the planner's input state matches the user ask.
2. Inspect the handoff span planner→searcher: were the sub-questions passed intact?
3. Inspect searcher tool spans: did retrieval return real documents, or empty results that were swallowed?
4. Inspect the handoff searcher→writer: if sources were dropped here, the writer had to invent citations — a state-passing bug, not a prompt bug.
5. Fix the handoff payload, re-run the same task, and confirm the writer span now receives the source list.
6. Check the per-agent rollup: if the searcher re-sends full history each turn, its token share will dominate the run total.

## Checklist before calling it traced

- Root, agent-turn, tool, and handoff spans all present and correctly nested.
- Iteration counts visible on every looping agent, with a max-iterations guard set.
- A forced sub-agent failure shows as an errored subtree in the trace.
