---
name: measure-agent-task-success
description: Measure whether an AI agent actually completed its task end to end, not just whether individual LLM calls looked fine. Use when the user asks "is my agent working", "measure agent success rate", "evaluate my agent", "how good is my agent", "agent completion rate", or is evaluating a multi-step/tool-using agent; score the outcome of the whole task plus the path it took. Not for scoring open-ended text quality (use llm-as-judge) or reporting results with denominators (use agent-evaluation-reporting).
---

# Measure agent task success

Source: ContextJet-ai/awesome-llm-observability (skills/measure-agent-task-success, CC0-1.0), retrieved text-only 2026-12-11.

## When to use this skill

- Evaluating a multi-step, tool-using agent end to end.
- The user wants an agent success/completion rate, not per-call quality scores.
- Deciding whether an agent change actually improved task completion.

## When NOT to use this skill

- Scoring open-ended response quality — use `llm-as-judge`.
- Building the task dataset — use `build-eval-dataset`.
- Summarizing runs for stakeholders — use `agent-evaluation-reporting`.

A chatbot is judged per response; an *agent* is judged on whether it finished the job. An agent can produce great-looking individual steps and still fail the task (wrong final state, gave up, looped, took a destructive action). Measure at the task level.

## Score the outcome first, then the path

**Outcome (did it succeed?)** — the primary metric:

- **Task success rate:** did the agent reach the correct end state? Define "success" concretely per task type (the ticket was resolved, the code passed tests, the correct record was updated, the right answer with the right action taken).
- Prefer a **checkable** success signal where possible (tests pass, DB in expected state, API returned expected result) over a judged one. For open-ended tasks, use an LLM-as-judge against a rubric, calibrated.

**Path (how well did it get there?)** — the diagnostic metrics:

- **Steps / tool calls to completion** (efficiency; blowups mean loops or confusion).
- **Tool-call success rate** (did tools get called with valid args and succeed?).
- **Cost + latency per task** (rolled up across all the agent's calls).
- **Recovery:** did it recover from a tool error, or fail/loop?

## Build the eval

1. **A task dataset**, not a prompt dataset: each item is a full task with a defined success condition (see `build-eval-dataset`). Pull real tasks from production traces.
2. **Run the agent end to end** in a sandbox; score outcome (checkable or judged) + path metrics.
3. **Read failures via the trace** (`trace-multi-agent-system`, `debug-agent-from-traces`): find the step where it diverged. Success rate tells you *how often*; the trace tells you *why*.
4. **Gate in CI** on success rate, and monitor it online on real tasks.

## Verify

- You can state a single number: task success rate on your task set.
- Failures are attributable to a step via the trace, not a mystery.
- Path metrics (steps, cost, tool success) are tracked, so a "successful but wildly inefficient" agent is visible.

## Anti-patterns

- Judging only the final text output, never the actual end state (the agent "said" it booked the flight but did not).
- Per-LLM-call quality as your only metric (each step fine, task still failed).
- No cap/measure on steps (a looping agent looks "busy," not broken).
- Judging success by vibes instead of a checkable condition where one exists.

## Grounding

Agentic evaluation emphasizes end-to-end task success and trajectory, as in agent benchmarks like SWE-bench (arXiv:2310.06770), WebArena (arXiv:2307.13854), and AgentBench (arXiv:2308.03688) — all score whether the task was completed, not just intermediate output.

## Success criteria

- A single task success rate on a versioned task set, with checkable end-state verification wherever possible.
- Path metrics (steps, tool-call success, cost, latency, recovery) reported beside the success rate.
- Every failure attributable to a trace step; CI gates on the success rate.

## Worked example

A support agent must resolve tickets end to end (read ticket, query order system, issue refund or escalate, reply).

1. Define success per task: correct end state in the ticket system (resolved with the right action), not a polite reply alone.
2. Build 40 tasks from real tickets with known correct outcomes; include 5 that must escalate, not refund.
3. Run the agent in a sandbox against a copy of the order system; score end state automatically where checkable.
4. Report: success rate, median steps, tool-call success rate, cost per resolved ticket, recovery rate after tool errors.
5. Read the failures' traces: separate "wrong decision" from "tool failed and agent looped" from "gave up early".
6. Gate releases on success rate not dropping, and alert online if live completion rate drifts down.

## Reporting template

- Task set version and size; success definition per task type.
- Success rate with counts (e.g. 31/40), plus path metrics beside it.
- Failure breakdown by divergence step, with one trace link per category.
