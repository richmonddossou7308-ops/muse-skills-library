---
name: inference-optimisation
description: Hill-climb serving speed of a local LLM on any hardware and quantization: decode/prefill tok/s, speculative decoding, KV cache, TTFT and startup under a memory cap with full-context stability. Computes the ceiling first, runs noise-controlled A/B experiments, keeps a ledger. Use when asked to tune or benchmark a local model server. Not for production fleet serving design.
---

# Inference Optimisation (Local Hill-Climb)

## When to use this skill / When NOT to use this skill

- Use when: Finding maximum tok/s for a local model server on one machine.
- Use when: Tuning speculative decoding and KV cache within a memory cap.
- Use when: Comparing decode vs prefill performance with controls.
- Use when: Publishing a measured, reproducible launch recipe.
- Not for: Production multi-user serving SLOs (use inference-optimization); choosing a local engine from scratch (use local-inference-tuning).

## Workflow

1. Write targets and constraints first: metrics, memory cap, required stable context, allowed quality trades.
2. Inventory machine and measure real bandwidth, matmul throughput and clocks under load; do not trust spec sheets.
3. Compute ceilings: decode bytes per token over bandwidth; prefill FLOPs over practical peak; KV bytes per token.
4. Keep PLAN.md, THEORY.md, ledger.jsonl, per-run configs and best-config.json from the start.
5. One change per experiment, derived from current best, each with its own config file.
6. Control noise (plus/minus 5-10 percent): at least 6 decode samples, median, control-candidate-control sandwich.
7. Accept only if candidate beats both neighbouring controls and regresses nothing over ~3 percent.
8. Lever order: persistent caches, decode graphs, speculative decoding, concurrency/KV sizing, prefill chunking, kernels.
9. Stability gates: long-context needle at 50 and 100 percent context, concurrent soak, greedy equivalence if lossless claimed.
10. Never force-kill a server mid-batch; abort, drain, stop with timeout.

## Example

```
baseline -> ceiling -> one lever -> A/B with controls -> accept/reject in PLAN.md
decode ceiling tok/s = measured_bandwidth / bytes_read_per_token
report progress as percent of practical ceiling, with harness named
```

## Pitfalls

- A suspiciously fast result is usually broken or looping output; verify outputs.
- Higher draft acceptance does not guarantee higher tok/s if draft cost dominates.
- Unified-memory allocations hide from normal counters; measure driver residency.
- Gate numbers and hill-climb numbers from different harnesses are not comparable.

## Success criteria

- Best config passes full-context needle and soak gates under the memory cap.
- Ledger shows controls around every accepted change.
- Baseline, now and ceiling table reported with measurement method.
- Published recipe pinned by model revision, engine digest and kernel commit.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): sybil-solutions/inference-optimisation-skill (MIT, Nov 2026).

## Inputs to collect before starting

- The exact task, corpus or model involved, and who consumes the output.
- Current baseline and how it was measured, with dates and sample sizes.
- Hardware, memory, latency, cost and privacy constraints that bound choices.
- Data sources, licenses, and any fields that must never leave the machine.
- The eval set or golden examples that will judge success, kept held out.
- Existing stack versions actually installed, not versions assumed from docs.

## Deliverable

- A short decision note naming the chosen approach and rejected alternatives.
- The concrete configuration, commands or prompt text, ready to run or paste.
- Measured results against the baseline, with the measurement method stated.
- Known limits, failure modes observed, and the next experiment worth running.
- Version pins for every model, library and dataset used in the result.

## Verification procedure

1. Re-run the smallest end-to-end example from a clean state.
2. Check outputs by hand on at least five representative cases.
3. Probe one edge case: empty input, oversized input, or out-of-domain query.
4. Confirm no credential, private data or unlicensed content leaked into artifacts.
5. Record pass or fail against each success criterion above before declaring done.
