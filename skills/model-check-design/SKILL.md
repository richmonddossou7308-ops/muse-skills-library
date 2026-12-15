---
name: model-check-design
description: "Model-check a design for race and ordering bugs with TLA+/TLC. Use when steps can interleave, repeat, crash halfway or arrive out of order: retries, timeouts, idempotency, webhooks, queues, locks, sagas, caches, state machines, double submits, check-then-act. Not for single-function input verification (use bounded model checking)."
---

# Model-Check Design
Tests check orderings someone imagined; a model checker tries every ordering of the modelled steps
and stops at the first state breaking an invariant, with the exact trace.
## Workflow
1. Read the flow end to end. List steps touching shared state, who runs them concurrently, and what
  can happen between steps: crash, timeout, retry, duplicate or reordered delivery.
2. Write each invariant as one business sentence ("a customer is charged at most once per checkout")
  plus the code meant to keep it, with file:line.
3. Get approval, or mark invariants "not approved" and continue headless.
4. Model one action per atomic step: a single statement or transaction is one action; an await,
  network call or second statement between check and act makes two actions.
5. Anchor every variable and action to path:line@commit; mark program counters as model-only with a
  reason. Record the sync commit in the model header.
6. Use the smallest constants that can show failure first: 2 workers, 1 job, 1 retry.
7. Freeze invariants, constants, set sizes, actions and deadlock setting by hash after approval.
8. Run TLC through a fail-closed verdict: PASS, VIOLATION, DEADLOCK, EMPTY, COVERAGE_MISSING,
  TIME_LIMIT or ERROR. A 0-state "no error" is never a pass.
9. Rerun with each constant one larger; a pass only at the smallest size is a finding.
10. Prove each passing invariant can fail: remove its guard (status check, unique key, lock,
  transaction) in a copy and require a VIOLATION.
11. Replay every counterexample step by step against the code. A step forbidden by a database
  constraint, lock or framework guarantee is a model error: fix the model and rerun.
12. Every allowed step is a bug: state the concrete trigger, e.g. two workers polling within the
  same 50 ms.
13. Audit escape hatches: removed invariants, shrunk constants, added constraints, disabled deadlock
  checks, dropped actions, simulation instead of checking. Each needs a fresh judge and user
  approval.
## Report
One outcome per invariant: sync, updated (model error fixed), bug (replayed), or blocked. Include
trace in the code's own words, a sequence-test sketch forcing that order, mutant per PASS, sync
commit, and files added.
## Hard rules
- Production code is read-only; a fix is a recommendation, not an edit.
- Simulation, depth bounds and state constraints are never reported as verified.
- Never weaken silently; a confirmed bug is never modelled away.
- Model the code, not the design doc; report differences.
## Gotchas
- A finished flow can look like deadlock: add a Done action instead of disabling deadlock checking.
- One await between read and write is a race window; modelling both as one action hides the bug.
- A never-enabled action usually means a guard is too strict or Init is wrong.
- TLC stops at the first violated invariant; check others in separate configs.
- Keep models small: over about 10 variables or 10 minutes, split per flow.
## Success criteria
PASS requires states explored, empty queue, every action covered, mutants caught, and
counterexamples replayed or labelled model errors.

## Worked example
- Flow: payment retry after gateway timeout.
- Invariant: a checkout is charged at most once.
- Model: 2 attempts, 1 timeout, gateway may answer late.
- Violation trace: timeout, retry succeeds, late first charge lands.
- Replay: code has no idempotency key on the gateway call, bug confirmed.
- Report includes trace and a sequence-test sketch forcing the order.

## Source

Adapted (text-only recovery, scripts omitted) from dmoka/skills skills/model-check-design/SKILL.md
(MIT). Verify tool versions against current upstream docs before running commands.
