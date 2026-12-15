---
name: llm-data-preparation
description: Prepare and curate training data for LLM fine-tuning and alignment: instruction datasets, quality assessment, synthetic generation, annotation workflows, DPO preference pairs, dedup/decontamination, Alpaca/ShareGPT/chat formatting, PII removal, licensing, versioning. Use when preparing fine-tuning or preference data. Not for synthetic-only generation strategy.
---

# LLM Data Preparation

## When to use this skill / When NOT to use this skill

- Use when: Creating instruction-following datasets.
- Use when: Setting up annotation with Label Studio, Argilla or Prodigy.
- Use when: Building chosen/rejected preference pairs for DPO/RLHF.
- Use when: Cleaning, deduplicating and formatting training data.
- Not for: Pure synthetic generation design (use synthetic-data-generation); the training run itself (use llm-fine-tuning / trl-fine-tuning).

## Workflow

1. Pipeline: raw sources, clean/PII removal, format, annotate, validate, deduplicate, split, version.
2. Quality over quantity: 1K excellent examples beat 100K mediocre ones.
3. Assess quality: length stats, duplicate ratio, LLM-judge sample scoring, category balance.
4. Deduplicate near-duplicates with MinHash LSH aggressively; they hurt generalization.
5. Preference pairs: chosen and rejected for the same prompt, differing in quality not topic.
6. Format exactly as training will consume: chat template via tokenizer.apply_chat_template, or Alpaca fields.
7. Include edge cases: refusals, I-don't-know, multi-step reasoning.
8. Remove PII, check source licensing, validate with human annotators on a sample.
9. Version datasets (DVC/HF Hub) so every model maps to its exact data.

## Example

```
messages = [{'role':'user','content':instruction},
            {'role':'assistant','content':response}]
text = tokenizer.apply_chat_template(messages, tokenize=False)
# dedupe first with MinHash LSH threshold ~0.8, then split train/val/test
```

## Pitfalls

- Format mismatch with the chat template teaches literal scaffolding garbage.
- Weaker-model rejected responses can teach style, not preference; review pairs.
- LLM judges need calibration against human labels.
- Unbalanced categories over-represent one topic and skew behavior.

## Success criteria

- Quality report: lengths, duplicates removed, judge scores, balance.
- PII and licensing checks documented.
- Train/val/test splits decontaminated and versioned.
- Sample human validation recorded before training.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): brapascal/MLOps-agent-skills llm-data-preparation (Apache-2.0).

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
