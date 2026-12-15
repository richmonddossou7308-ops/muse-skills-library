---
name: local-inference-tuning
description: Select and tune a local LLM inference engine for the user's hardware: MLX, llama.cpp, Ollama or vLLM choice, model-fit estimation, cache/storage policy, batching and KV-cache flags, smoke benchmarks, OpenAI-compatible local endpoint. Use when setting up or auditing local/private model serving. Not for production GPU fleet serving.
---

# Local Inference Tuning

## When to use this skill / When NOT to use this skill

- Use when: Setting up or auditing local/private model serving.
- Use when: Choosing MLX vs llama.cpp vs Ollama vs vLLM for a machine.
- Use when: Estimating whether a model fits RAM/VRAM with KV cache.
- Use when: Exposing an OpenAI-compatible local endpoint safely.
- Not for: Apple-Silicon MLX deep work (use mlx-apple-silicon-expert); tok/s hill-climbing experiments (use inference-optimisation).

## Workflow

1. Audit hardware first: OS/arch, CPU/SoC/GPU, RAM, accelerators, free disk, thermal class, existing engines and models.
2. Engine by hardware/format: MLX on Apple Silicon, llama.cpp for GGUF, Ollama for simplicity, vLLM for NVIDIA servers.
3. Estimate fit before downloading: params, quantization, disk size, working set, KV growth with context and concurrency.
4. Keep unified-memory reserve on laptops; 16GB fanless machines prefer 3B-4B 4-bit daily models.
5. State storage/cache location before downloading; set cache env vars per project, not global shell profile.
6. Produce a tuning profile: engine, model alias, bind/port, concurrency, batch sizes, context cap, KV dtype, prefix cache.
7. Bind loopback 127.0.0.1 by default; never expose 0.0.0.0 without auth review.
8. Smoke bench in order: health, model list, single prompt, /v1/models, short chat completion, cache and memory checks.
9. Report selected and rejected engines with reasons, benchmark result, endpoint, risks and explicit non-actions.

## Example

```
# llama.cpp on Apple Silicon: Metal on, n_gpu_layers=-1 if it fits,
# n_ctx no larger than needed, moderate n_batch, mmap on, mlock off.
# Verify: GET /v1/models then one short /v1/chat/completions on 127.0.0.1.
```

## Pitfalls

- Do not remove models, download large weights or change global config without explicit approval.
- Long-context serving on 16GB fanless laptops causes memory pressure; lower concurrency first.
- Heavier stack is not better if a lower-overhead engine already meets the goal.
- Cache env vars hardcoded by an engine may need a narrow documented symlink.

## Success criteria

- Endpoint answers on loopback with the intended model id.
- Memory pressure checked under a representative prompt.
- Storage location and cache policy documented.
- Rejected engines and remaining risks stated plainly.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): markoblogo/abvx-agent-skills local-inference-tuning (MIT, 2026).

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
