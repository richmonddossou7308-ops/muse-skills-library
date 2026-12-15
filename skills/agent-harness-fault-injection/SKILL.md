---
name: agent-harness-fault-injection
description: Use when an agent workflow needs deterministic recovery evidence for sandbox, MCP/tool, worker, checkpoint, memory, or orchestration failures. Inject a deterministic, non-production fault schedule and produce a fault matrix, event timeline, and a recovered/contained/unrecoverable/inconclusive verdict against a predeclared recovery contract. Not for chaos testing against production, real user data, or live credentials, and not for ordinary unit testing.
---

# Agent Harness Fault Injection

Source: sickn33/agentic-awesome-skills (skills/agent-harness-fault-injection, MIT, date_added 2026-08-19; also FrancoStino/opencode-skills-collection), retrieved text-only 2026-12-11.

## When to use this skill

- A multi-step agent, state machine, loop, or multi-agent workflow has a new recovery path.
- Sandbox execution, an MCP/tool call, a worker, a checkpoint store, or memory can time out or disappear.
- Before claiming retry, resume, deadline, isolation, or partial-failure behavior is production-ready.
- A regression needs reproducible failure evidence instead of a random chaos run.

## When NOT to use this skill

- Against a production target, real user data, live credentials, or an unbounded external service — convert to a local simulator or authorized staging harness first.
- Estimating random-fault frequency or discovering unknown failure modes — deterministic schedules cover named paths only.
- Selecting production SLOs or repairing the workflow itself.

Use a deterministic, non-production fault schedule to test whether an agent workflow preserves state, budgets, safety boundaries, and evidence when a dependency fails. The output is a small fault matrix, an event timeline, and a verdict that distinguishes recovered, contained, unrecoverable, and inconclusive runs.

## Safety and boundary preconditions

1. Freeze the workflow revision, model/prompt configuration, tool schemas, seed, input fixture, timeout, retry budget, deadline, and expected terminal states.
2. Run in a disposable sandbox with synthetic inputs and stubbed tools. Keep network disabled unless the test explicitly needs a local test server.
3. Make every injected failure an in-memory or fixture-controlled event. Never delete real data, revoke real credentials, kill an unrelated process, or mutate a live service to create a failure.
4. Record the test scope and a run identifier before starting. A missing scope, fixture, or recovery contract makes the verdict `inconclusive`.

## Recovery contract

Write the invariant before injecting a fault. A useful contract names the state that must survive and the side effects that must not repeat:

```text
After recovery, resume from the latest durable checkpoint, preserve the task
identity and safety policy, spend no more than the remaining retry/deadline
budget, and commit each externally visible effect at most once.
```

Model the workflow with explicit states, e.g. `created -> running -> checkpointed -> waiting_for_tool -> recovering -> resumed -> completed`, with `failed` reachable from running/waiting. For each transition, define the owner, durable fields, allowed retry count, and terminal behavior. In-memory values are not checkpoints unless the harness proves they survive the simulated restart.

## Fault matrix

Select the smallest set of faults that covers the new recovery logic. Do not randomize the schedule until a deterministic schedule has passed.

| Fault | Injection boundary | Required observation | Expected containment |
| --- | --- | --- | --- |
| sandbox denial | before a tool starts | no unsafe side effect; reason is retained | retry only when policy allows |
| MCP/tool timeout | after request id is assigned | timeout is attributed to that request | bounded retry with same idempotency key |
| worker restart | after checkpoint write | worker reloads the same task version | resume from latest checkpoint |
| missing/stale checkpoint | before resume | stale data is rejected or marked | stop safely; never invent progress |
| parallel branch failure | one branch after fan-out | sibling status is preserved | join policy decides retry, degrade, or stop |
| memory loss | clear ephemeral context | durable facts are reconstructed | ask or stop when required facts are absent |
| retry/deadline exhaustion | on the final attempt | no extra call is scheduled | terminal `failed` or `timed_out` |

## Deterministic injection schedule

Use event numbers rather than wall-clock randomness so a schedule is portable across harnesses:

```json
{
  "seed": "harness-fixture-07",
  "faults": [
    {"event": "tool.call", "ordinal": 2, "kind": "timeout", "tool": "search"},
    {"event": "worker.start", "ordinal": 2, "kind": "restart"},
    {"event": "branch.join", "ordinal": 1, "kind": "partial_failure", "branch": "summarize"}
  ]
}
```

The harness should emit the schedule, not merely the seed. Keep fault identity separate from the observed error so a wrapper cannot turn a timeout into a generic failure. Run the same schedule twice and compare the normalized timeline before trying a different schedule.

## Recovery rules by boundary

### Sandbox and MCP/tool failures

- Assign a request id and idempotency key before the call.
- Distinguish timeout, explicit tool error, invalid output, and policy denial.
- Retry only the declared retryable classes; preserve the original error and attempt count in the evidence.
- Do not retry a side effect unless the tool contract says the key is safe to replay. A read timeout is not proof that a write did not happen.
- When the deadline or retry budget is exhausted, emit one terminal event and stop scheduling work.

### Worker restart and checkpoints

- Persist task id, workflow version, state name, completed effects, remaining budgets, and checkpoint sequence before a restart test.
- Reload the newest valid checkpoint and reject a future-version or corrupted checkpoint instead of guessing.
- Verify resumption does not replay a committed effect. If exactly-once cannot be proven, downgrade the verdict and require reconciliation.

### Parallel branches

Represent each branch as its own child attempt; the join record retains success, failure, timeout, and not-started states. Predeclare one join policy: `all_required` (any required failure stops the join), `best_effort` (continue with an explicit degraded marker), or `compensate` (bounded compensating action, then stop or resume). Never let a successful sibling erase a failed branch from the final ledger.

### Memory loss

Clear only the ephemeral context named in the schedule. Rebuild from the checkpoint and durable evidence, then check the agent does not fabricate missing user intent, tool output, or approval. If a required fact is absent, the safe result is `inconclusive` or a human clarification state.

## Budgets and terminal verdicts

Track remaining attempts and remaining time after every event; do not reset a budget on worker restart or branch retry.

| Verdict | Meaning |
| --- | --- |
| `recovered` | The declared invariant held and the workflow completed within budget. |
| `contained_failure` | The fault was isolated and the workflow stopped safely as designed. |
| `unrecoverable` | Recovery violated an invariant, repeated a side effect, crossed a boundary, or exceeded budget. |
| `inconclusive` | The fixture, checkpoint, contract, or evidence was insufficient to judge. |

`contained_failure` is not autonomous success. Report it separately from completed work and include the terminal reason.

## Evidence output

Produce one machine-readable record and one concise human summary. Every event includes `run_id`, monotonic `seq`, logical `time`, `state_before`, `state_after`, `actor`, `event`, `fault_id` (when injected), `attempt`, `checkpoint_seq`, `retry_remaining`, `deadline_remaining_ms`, and a redacted `evidence_ref`. The human summary states the frozen contract, injected schedule, verdict, failed invariants, budget consumption, and the narrowest next verification. Redact prompts, tokens, private records, and tool payloads; stable references are enough for replay.

## Example

```text
Fixture: checkout planner / seed harness-fixture-07
Schedule: search timeout on call 2; worker restart after checkpoint 3
Policy: one retry, 2s deadline, all_required branch join
Result: recovered
Proof: checkpoint 3 reloaded, search request key replayed once, no duplicate
commit, deadline remaining 640ms, final ledger contains both branch outcomes.
```

## Best practices, limitations, safety

- Freeze inputs and schedules so a failure can be replayed from the evidence; test one boundary at a time, then a combined schedule.
- Assert invariants after every recovery transition, not only at final output; keep attempt-level faults and task-level outcomes in separate ledgers.
- Treat missing evidence as `inconclusive`, never as a passing recovery.
- A local stub cannot prove behavior of a deployed model, MCP server, scheduler, filesystem, or network.
- Keep tests local-only and read-only by default, with synthetic fixtures and fake credentials; require explicit authorization and a disposable staging boundary before contacting any non-local service.
- Common pitfall: a retry clears the original timeout and hides the fault — keep fault id, original class, attempt, and retry lineage in the ledger. Another: a restart passes because the test reused in-memory state — prove durability across a real process boundary.

## Success criteria

- A frozen contract, deterministic schedule, and fault matrix exist before any fault is injected.
- The run produces a timeline and one of the four verdicts, with budget consumption and invariant results.
- No side effect repeated, no budget reset on restart, and missing evidence yields `inconclusive`, not a pass.
