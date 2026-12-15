---
name: boonstra-google-prompt-engineering
description: Knowledge base from Prompt Engineering by Lee Boonstra (Google, Sept 2024). Use when applying Boonstra frameworks for temperature/top-K/top-P, zero/few-shot, system/role/contextual/step-back prompting, CoT, self-consistency, ToT, ReAct, APE, code prompting, or documentation best practices. Not for provider schema enforcement.
---

# Boonstra Google Prompt Engineering

## When to use this skill / When NOT to use this skill

- Use when: Tuning sampling: temperature, top-K, top-P presets.
- Use when: Choosing zero/one/few-shot and designing examples.
- Use when: System vs role vs contextual vs step-back prompting.
- Use when: ReAct tool loops, APE prompt search, or code prompting lifecycle.
- Not for: Guaranteed typed JSON (use structured-output-llm); general technique selection beyond Boonstra (use advanced-prompting-techniques).

## Workflow

1. Diagnose bad outputs as prompt plus sampling config, not prompt alone.
2. Presets: coherent-creative temp 0.2/top-P 0.95/top-K 30; very creative 0.9/0.99/40; single correct answer temp 0.
3. Max tokens is a hard stop, not a brevity control; also engineer the prompt for short answers.
4. Escalate zero to one to few-shot (3-5 diverse examples, edge cases, mixed class order for classification).
5. System prompt for purpose/format/safety, role for persona, contextual for dynamic background, step-back for generic answers.
6. CoT with answer after reasoning, extract final answer for pipelines, temp 0 for one correct answer.
7. Self-consistency: diverse chains at high temperature, majority vote; ToT for branching exploration.
8. ReAct for tools/search: Thought, Action, Observation, low temperature, tight token limits.
9. APE: generate prompt candidates, score on task metric, select, tweak, repeat; document the winner.
10. Document every attempt: name, goal, model, configs, prompt, output, pass/fail, feedback.

## Example

```
Classification few-shot: mix class order across ~6 examples, temp 0,
return only the label; measure accuracy before adding more examples.
Creative draft: temp 0.9, top-P 0.99, top-K 40, explicit length cap in prompt.
```

## Pitfalls

- Extremes cancel siblings: temp 0, top-K 1, top-P near 0 make other knobs inert.
- One bad few-shot example can derail the model.
- Majority vote is not true probability; self-consistency is costly.
- Sampling composition differs by platform; verify against the provider.

## Success criteria

- Sampling config recorded with the prompt and justified by task type.
- Examples diverse, ordered deliberately, and measured.
- Attempts documented and re-tested when the model updates.
- Prompts kept in separate files with automated evals.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): LukViper/vibePrompt, Boonstra whitepaper Sept 2024.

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
