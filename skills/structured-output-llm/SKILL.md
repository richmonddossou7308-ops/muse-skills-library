---
name: structured-output-llm
description: Get machine-parseable JSON out of an LLM reliably: provider-enforced grammar over 'respond in JSON' prompts, one typed Pydantic/Zod contract validated every call, constrained decoding for open weights, shallow schemas with enums, and repair-retry for refusals/truncation. Use when a program consumes model output. Not for writing the instruction prose itself.
---

# Structured Output from LLMs

## When to use this skill / When NOT to use this skill

- Use when: Extraction or classification a program must JSON.parse.
- Use when: Model returns fences, prose or trailing commas and parsing breaks.
- Use when: Function arguments malformed or with hallucinated keys.
- Use when: Open-weights model will not reliably emit valid JSON.
- Use when: Streaming partial JSON or mid-object truncation handling.
- Not for: Prompt wording/few-shot design (use advanced-prompting-techniques); defining agent tools/MCP; scoring extraction correctness (use an eval harness).

## Workflow

1. Prefer provider-enforced schema: OpenAI json_schema strict, Anthropic forced tool, Gemini responseSchema.
2. Treat json_object mode as weak fallback: valid JSON syntax, not your schema.
3. Define the contract once as Pydantic/Zod; generate schema from it and validate every response through it.
4. Keep schemas shallow: required fields, additionalProperties false, enums for categories, nullable for optional.
5. Put reasoning/evidence field before answer/label so generation thinks before committing.
6. Open weights: constrained decoding via vLLM guided_json, Outlines, llguidance/xgrammar, llama.cpp GBNF, Ollama format.
7. Repair ladder: salvage fences/balanced braces, then re-prompt with exact validator error, cap 2-3 attempts.
8. Branch refusals and truncation separately; never repair a truncated object into silently dropped fields.
9. Streaming: buffer then parse, or use a partial-JSON parser; concatenate tool argument deltas first.

## Example

```
class Ticket(BaseModel):
    reasoning: str
    label: Literal['refund','dispute','question']
    confidence: float
# OpenAI parse with response_format=Ticket; validate parsed instance;
# branch on message.refusal and finish_reason == 'length' before any repair.
```

## Pitfalls

- Over-tight grammar can force junk into required fields; strict on structure, permissive on values.
- Strict mode rejects some keywords (pattern, format, min/max); enforce those in the validator.
- Deep nesting raises latency and provider caps; flatten or wrap items in one array.
- A valid-schema output can still be adversarial content; injection defense is separate.

## Success criteria

- 100+ representative calls deserialize into the typed model with zero parse errors.
- Enum closure verified; adversarial inputs cannot add keys or commentary.
- Refusal and truncation hit dedicated branches in tests.
- Repair rate is a watched metric, not the load-bearing path.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): Sir-chawakorn/sanook-cli skills/structured-output-llm.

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
