---
name: debug-agent-from-traces
description: Diagnose WHY an LLM agent or chain produced a wrong, empty, slow, or expensive result by walking its observability span tree systematically instead of guessing. Use when the user says "my agent gave the wrong answer", "the chain returned nothing", "why is this so slow/expensive", "debug this trace/run", or when a trace tree is available. Not for adding tracing to a multi-agent system (use trace-multi-agent-system) or generic code debugging without a trace (use systematic-debugging).
---

# Debug an agent from its trace

Source: ContextJet-ai/awesome-llm-observability (skills/debug-agent-from-traces, CC0-1.0), retrieved text-only 2026-12-11.

## When to use this skill

- An agent/chain gave a wrong, empty, truncated, slow, or expensive result and a trace exists.
- Hallucinated facts where retrieval may be the real culprit.
- A silent failure: output missing, no error surfaced.

## When NOT to use this skill

- No trace exists yet — instrument first (`trace-multi-agent-system`, `agent-observability`).
- Measuring overall success rate across many runs — use `measure-agent-task-success`.
- Ordinary code bugs with a stack trace — use systematic debugging.

A trace is a tree of spans (parent request → LLM/tool/retrieval children). Most agent failures are visible in it if you read it in the right order. Don't guess from the final output — walk the tree.

## Triage by symptom

| Symptom | Look here first |
| --- | --- |
| **Wrong answer** | The LLM span *just before* the bad output: was the prompt/context correct? Then the retrieval span that fed it. |
| **Empty / truncated output** | `finish_reason` (length? content_filter?), `max_tokens`, and any span that raised an exception then got swallowed. |
| **Hallucinated facts** | Retrieval spans — were the right docs retrieved (check scores/IDs)? If not, it's a retrieval bug, not an LLM bug. |
| **Too slow** | Span durations — find the critical path. Usually one slow retrieval, a serial loop that should be parallel, or a huge context. |
| **Too expensive** | Token counts per LLM span — find the span with the largest `input_tokens` (usually bloated context or a retry storm). |
| **Silent failure** | A span with an error/exception that was caught and returned empty. A missing subtree = a step that never ran. |

## The systematic walk

1. **Start at the root**, confirm the user input is what you expect.
2. **Follow to the first LLM call.** Read the *actual* rendered prompt + context (not the template). Most "model is dumb" bugs are actually "we fed it the wrong context".
3. **Check each tool/retrieval span** in order: inputs correct? output sane? error?
4. **Find the divergence point** — the first span where reality differs from intent. Fix *there*, not at the output.
5. **Check token + latency** on every LLM span to catch cost/perf issues even when the answer is right.

## Common root causes (in order of frequency)

- **Wrong/empty retrieved context** → the LLM was set up to fail. (Retrieval bug.)
- **Prompt/template rendering bug** → a variable didn't interpolate; context is blank or duplicated.
- **Swallowed exception** → a `try/except` that logs and returns empty, dropping context or output silently. Grep for these.
- **Retry storm** → the same call repeated N times (rate limit / transient error) inflating cost + latency.
- **Context bloat** → the whole history re-sent each turn; `input_tokens` grows every step.

## Turn the fix into a regression test

Once you find the divergence, capture that input as an **eval case** (see `build-eval-dataset`) so the bug can't come back. Debugging a trace and *not* adding a test means you'll debug it again next month.

## Anti-patterns

- Re-prompting the model when the real bug is upstream retrieval/rendering.
- Reading only the final output and inferring the cause.
- Fixing the symptom without adding a regression test.

## Success criteria

- The divergence point is named as a specific span, with its inputs/outputs as evidence.
- The fix lands at that span's cause (retrieval, rendering, exception handling, retries, context), not at the final output.
- The failing input is added to the eval/regression set and passes after the fix.

## Worked example

A RAG agent answers with confident, wrong prices.

1. Triage says hallucinated facts → start at retrieval spans, not the LLM span.
2. Retrieval returned the 2024 price list (check doc IDs and scores); the 2026 list exists but ranks lower.
3. The LLM span faithfully used the retrieved context — the model is not the bug.
4. Root cause: stale index / missing recency filter in retrieval.
5. Fix retrieval, re-run the same input, confirm the trace now retrieves the current list and the answer changes.
6. Capture this input as a regression eval case tagged with the incident.

## What to record in the bug report

- Trace ID and the divergence span (name, inputs, outputs).
- Symptom class from the triage table and the root-cause category.
- The fix location (retrieval, rendering, exception handling, retry, context) and the regression case added.
