---
name: synthetic-data-generation
description: Generate synthetic data for fine-tuning, eval-set bootstrapping, RAG corpus augmentation, and rare-case coverage: Self-Instruct, Evol-Instruct, persona-based generation, distillation, filtering/dedup/decontamination, provenance and dataset cards. Use when real labeled data is scarce. Not when sufficient real labeled data exists.
---

# Synthetic Data Generation

## When to use this skill / When NOT to use this skill

- Use when: Bootstrapping eval sets with no real labeled data.
- Use when: Augmenting under-represented intents or slices for fine-tuning.
- Use when: Adversarial test cases and rare-case coverage.
- Use when: QA pairs over a private RAG corpus; privacy-safe dev substitutes.
- Not for: Final regulated benchmark numbers (human-labeled holdouts); training-data annotation operations end-to-end (use llm-data-preparation).

## Workflow

1. Define target distribution and slices: intents, difficulty, language, register, persona.
2. Pick technique: Self-Instruct from seeds, Evol-Instruct to harden, persona-based for diversity, RAG-grounded QA for evals.
3. Generate at 2-5x over-sample rate, then filter cheap to expensive.
4. Filters: schema valid, length sane, language correct, toxicity, PII, near-dedupe, factuality with citations.
5. Diversity filter via embedding clustering and slice balancing; watch mode collapse.
6. Decontaminate: 13-gram overlap and embedding near-duplicates against held-out eval; never seed from eval.
7. Human-review a 5-10 percent sample.
8. Check provider terms and source licenses before training on outputs.
9. Ship a dataset card: purpose, generator, prompts, seeds, filters with retention, slices, decontamination, limits, version.

## Example

```
pipeline = define_slices -> seed -> generate(3x) -> schema/toxicity/PII filter
  -> MinHash dedupe -> embedding-cluster balance -> decontaminate vs eval
  -> human review 5-10% -> dataset card + version
```

## Pitfalls

- Generator mode collapse produces narrow patterns; use temperature, personas, rejection sampling.
- Synthetic PII of real individuals must never be generated.
- Distillation may violate provider terms for competing models; check first.
- A model that has seen its eval measures nothing; document decontamination.

## Success criteria

- Dataset card complete with provenance and retention rates per filter.
- Slice distribution matches target within stated tolerance.
- Decontamination evidence recorded against the eval set.
- Human sample review pass rate reported.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): jnPiyush/AgentX synthetic-data-generation (2026-04-30).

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
