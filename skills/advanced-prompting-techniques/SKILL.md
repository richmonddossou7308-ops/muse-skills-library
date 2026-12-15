---
name: advanced-prompting-techniques
description: Apply advanced prompting beyond basic instructions: Chain-of-Thought, Self-Consistency, Tree-of-Thoughts, constrained sampling, and modular prompt engineering. Use when basic prompts hit a quality ceiling, reasoning needs step-by-step thinking, or prompts are designed as composable modules. Not for guaranteed JSON schema enforcement alone.
---

# Advanced Prompting Techniques

## When to use this skill / When NOT to use this skill

- Use when: Basic prompts plateau on reasoning-heavy tasks.
- Use when: Repeated runs vary too much and need variance reduction.
- Use when: Designing prompts as reusable modules across an app.
- Use when: Choosing between CoT variants or escalating to ToT.
- Not for: Machine-shape JSON contracts (use structured-output-llm); Boonstra sampling presets specifically (use boonstra-google-prompt-engineering).

## Workflow

1. Compose prompts modularly: persona, instruction, context, format, audience, tone, data, examples; tune each independently.
2. Climb the in-context ladder only as far as needed: zero, one, two, few-shot, then CoT.
3. Multi-step reasoning: zero-shot CoT first, few-shot CoT if accuracy still insufficient.
4. High-stakes discrete answers: self-consistency, sample 3-5 at temperature above 0, majority vote.
5. Complex problems where wrong moves are costly: Tree-of-Thoughts with branch evaluation and pruning.
6. Structured output at scale: constrained sampling / JSON mode, not instruction alone.
7. Decompose one giant prompt into analysis, planning, execution and formatting calls.
8. Version and A/B test prompts against a fixed eval set like code.

## Example

```
Persona: senior incident responder. Instruction: triage this alert.
Context: topology + recent on-call notes. Process: restate observations,
cross-reference, consider causes, decide severity.
Format: JSON keys reasoning, severity P0-P3, root_cause, next_steps[<=3], confidence.
```

## Pitfalls

- CoT can hide plausible wrong reasoning; validate critical steps independently.
- Self-consistency cost is N times tokens; reserve for critical decisions.
- Few-shot examples with errors poison outputs; curate them.
- Prompt scaffolding rots as base models improve; re-test periodically.

## Success criteria

- Technique choice justified by task type and cost, not habit.
- Eval set shows improvement over the basic-prompt baseline.
- Output format markers make downstream parsing reliable.
- Prompt versioned with its eval result recorded.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): AlexYedi/alex-agents-skills skills/advanced-prompting-techniques.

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
