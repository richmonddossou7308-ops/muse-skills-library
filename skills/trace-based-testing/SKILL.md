---
name: trace-based-testing
description: Turn real production traces into a regression test suite so bugs you saw once never come back — the loop connecting observability to evaluation. Use when the user says "turn traces into tests", "capture this bug as a test", "build tests from production data", "my eval set is out of date", or after debugging a production incident. Not for building the initial eval dataset from scratch (use build-eval-dataset) or diagnosing the incident itself (use debug-agent-from-traces).
---

# Trace-based testing

Source: ContextJet-ai/awesome-llm-observability (skills/trace-based-testing, CC0-1.0), retrieved text-only 2026-12-11.

## When to use this skill

- After a production incident or a debugged bad trace.
- The eval set no longer reflects current production inputs.
- Low-score / thumbs-down / high-cost traces keep recurring without becoming tests.

## When NOT to use this skill

- No production traces exist yet — build the first set with `build-eval-dataset`.
- Diagnosing why a run failed — use `debug-agent-from-traces` first, then capture the case here.
- Replaying traces containing PII without redaction — redact first, always.

Observability records what really happened; evaluation checks whether it was good. Trace-based testing is the bridge: promote real production traces into repeatable test cases. Done consistently, your eval set stays representative on its own and every incident makes the app more robust.

## The loop

1. **A trace shows a problem** (a bad answer, a hallucination, a tool misfire, a slow/expensive run). You find it via alerts or debugging (`debug-agent-from-traces`).
2. **Capture the trace's input as a test case.** The input, the retrieved context, the expected-correct output (write the gold answer, or a rubric). Redact PII first.
3. **Add it to the eval set** (`build-eval-dataset`), tagged with the incident so you know why it exists.
4. **Fix the bug**, confirm the new case passes.
5. **CI runs it forever** so the bug cannot silently return.

## Make it systematic, not manual

- **Sample continuously**, not just on incidents. Periodically pull a stratified sample of production traces (by topic, difficulty, outcome) and fold them into the eval set so it tracks the real input distribution as it drifts.
- **Auto-flag candidates**: traces with low online-eval scores, thumbs-down feedback, errors, or high cost are prime candidates to promote to test cases.
- **Keep a "replay" path**: re-run a captured input through the current app and diff against the recorded/expected output. Most eval frameworks (promptfoo, DeepEval) support running a dataset of captured cases directly.

## What to capture per trace

Input, retrieved context / tool results, the model + prompt version at the time, the actual output, and the *expected* output (your judgment of what good looks like). The first four come from the trace; the last one is the human/label step.

## Verify

- A real production failure is now a test case that fails on the old code and passes on the fixed code.
- The eval set grows over time and reflects current production inputs.
- Feedback (thumbs-down) and low-score traces get triaged into candidate test cases regularly.

## Anti-patterns

- Fixing a production bug without capturing it as a test (you will debug it again).
- An eval set frozen at launch while production inputs drift away from it.
- Replaying raw traces with PII into a test suite or third-party judge (redact first).
- Capturing the input but not a clear expected output (then the "test" cannot pass or fail meaningfully).

## Grounding

This operationalizes the observability-to-eval feedback loop: online quality signals (LLM-as-a-judge, Zheng et al. 2023, arXiv:2306.05685) and human feedback surface weak traces; those become evaluation cases (see *Your AI Product Needs Evals*). Ties together `debug-agent-from-traces` and `build-eval-dataset`.

## Success criteria

- Each captured case fails before the fix, passes after, and runs in CI permanently, tagged with its incident.
- Stratified production sampling keeps the eval set representative as inputs drift.
- No PII in captured cases; every case has a clear expected output or rubric.

## Worked example

A booking agent double-charged a customer after a tool timeout and retry.

1. Find the trace: payment tool timed out, agent retried without an idempotency key, second charge succeeded.
2. Capture the input, tool results, model/prompt version, actual output, and the expected output (one charge, confirmation sent).
3. Redact payment PII; tag the case with the incident ID.
4. Add it to the regression set; confirm it fails on the current code.
5. Fix by adding idempotency keys on payment retries; confirm the case passes.
6. CI runs it forever; sample similar payment traces monthly to grow coverage around the failure class.

## Triage cadence

- Weekly: promote auto-flagged traces (low score, thumbs-down, error, high cost) into candidate cases.
- Monthly: stratified production sample folded in so the set tracks input drift.
- Per incident: the failing trace becomes a case before the fix ships.
