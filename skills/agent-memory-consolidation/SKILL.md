---
name: agent-memory-consolidation
description: Detect and prevent consolidation loop drift — the failure mode where iterative LLM rewrites of agent memory degrade quality below the no-memory baseline. Covers three failure modes (misgrouping, interference, overfitting) and the episodic-first architecture pattern. Use when designing agentic memory with update/consolidation loops, auditing why a memory-equipped agent performs worse than expected, or configuring compaction/summarization for long-running agents. Not for choosing memory storage architecture (use agent-memory-systems) or one-shot/stateless agents with nothing to consolidate.
---

# Agent Memory Consolidation

Source: Specbound/sdd-harness (skills/agent-memory-consolidation), retrieved text-only 2026-12-11.

## When to use this skill

- Designing agentic memory systems with update/consolidation loops.
- Reviewing why a memory-equipped agent performs worse than expected.
- Auditing existing memory pipelines for consolidation drift.
- Configuring compaction or summarization behavior for long-running agents.

## When NOT to use this skill

- Choosing storage architecture (vector DBs, knowledge graphs, temporal stores) — use `agent-memory-systems`.
- Deciding what content to write in the first place — that is memory discipline, not consolidation.
- One-shot or stateless agents — there is nothing to consolidate.

When an LLM agent rewrites its own experience into textual lessons through repeated consolidation passes, performance degrades non-monotonically: improving initially, then falling *below* the no-memory baseline. This is the consolidation loop problem.

## The three failure modes

### 1. Misgrouping

Consolidation pools unrelated episodes together, creating composite lessons that mix incompatible strategies from different problem families. The resulting "lesson" misleads on any specific problem it contains.

**Signal:** a lesson that covers "both X and Y situations" where X and Y require opposite approaches.

### 2. Interference

Abstraction strips away applicability conditions, producing overgeneralized rules that mislead on related but distinct tasks. A lesson valid in 3 of 5 cases becomes destructive in the 2 where it doesn't apply.

**Signal:** lessons stated as universals without qualifying conditions ("always", "never", "in all cases").

### 3. Overfitting

Narrow input distributions cause memories to encode surface features rather than underlying strategies. The memory works for seen variants but fails on novel-but-close inputs.

**Signal:** lessons referencing specific identifiers, file names, or surface patterns from past tasks rather than the underlying principle.

## Root cause: generative loop drift

Each consolidation pass:

1. Reads current memory + new trajectory.
2. Generates updated memory (an LLM sample).
3. Writes that sample back as ground truth.

Stacking iterations creates a chain: step k is conditioned on k−1, which was conditioned on k−2. Specific facts drop out preferentially because they're highest-surprise tokens. Over many passes, content drifts toward the model's prior — generic, confident-sounding, disconnected from the actual episodes that produced it.

## The episodic-first architecture

Empirical finding: **reading only raw episodes matches or beats full auto-consolidation**. Abstract-only memory never beats the no-memory baseline at any checkpoint.

### Principles

1. **Raw episodes are primary evidence, not compression material.** Keep trajectory entries intact; abstraction is optional.
2. **Gate abstraction — don't mandate it.** The agent decides when to generalize; the system does not do it automatically on every update.
3. **Decouple the two stores:**
   - *Episodic buffer* — fast writes, raw trajectories, no LLM rewrite.
   - *Schema store* — slow, selective, agent-gated abstraction.
4. **Always benchmark episodic-only first.** Measure episodic-only performance as baseline before adding any abstraction. If abstraction doesn't beat it, don't ship it.
5. **Stress-test under scaling.** Evaluate at 8, 32, 64, 128+ examples. Consolidation drift compounds — what looks fine at small scale often collapses at scale.

## Audit checklist

- Does each consolidation pass do a full regeneration, or merge into existing structure? (Full regen = high risk.)
- Are lessons qualified with applicability conditions, or stated as universals? (Universals = interference risk.)
- Do any lessons mix multiple distinct problem types? (Mixed = misgrouping risk.)
- Are surface features (file names, entity names) in lessons instead of abstract principles? (Surface = overfitting risk.)
- Has the episodic-only baseline been measured and beaten by the abstraction layer?
- Has the system been tested at 8x and 16x the initial evaluation scale?

## Consolidation timing patterns

### Pattern A: idle-gate + two-phase merge (Codex)

1. **Per-session extract** (6hr idle gate): after a session has been idle for 6 hours, extract against a strict schema and write to a local state DB. Do NOT write to the final memory store yet.
2. **Global merge** (under lock): a consolidation sub-agent reads the state DB, merges patches, drops stale entries, and writes the diff to the main store.

Key properties: the lock prevents two consolidations racing and diverging; the idle gate avoids premature abstraction of incomplete trajectories; bounded (256 rollouts max, 30-day age pruning, rate-limit aware). Use for long-running personal memory where sessions run in batches with natural gaps. Shortcoming: back-to-back sessions that never hit the idle gate never consolidate.

### Pattern B: utilization-gauge trigger (Hermes)

Consolidation fires when storage hits a threshold, not on a schedule: memory files carry a utilization gauge and consolidation triggers at **80% capacity**, before overflow. The system prompt holds a frozen snapshot until the next session (prefix-cache preservation); writes land on disk but the active session keeps the old snapshot. Use for bounded memory stores where overflow is the primary failure mode.

**Combined implication:** idle-gate protects against premature abstraction; utilization-gauge protects against overflow. A robust system combines both — idle-gate for temporal correctness, utilization-gauge as a hard ceiling fallback.

## Success criteria

- Episodic-only baseline measured, and the abstraction layer demonstrably beats it before shipping.
- No lesson is a bare universal: every consolidated lesson carries applicability conditions and provenance to raw episodes.
- Consolidation merges into existing structure under lock; it never fully regenerates memory from a sample.
- Drift checked at 8x–16x initial scale, not only at demo scale.
