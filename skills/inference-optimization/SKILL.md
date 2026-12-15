---
name: inference-optimization
description: LLM inference optimization: TTFT/TPOT/goodput, prefill-decode split, continuous batching, PagedAttention, prefix caching, speculative decoding, compression, engine choice among vLLM/SGLang/TensorRT-LLM/TGI. Use when latency or cost SLOs breach, sizing GPUs, or evaluating managed providers. Not for single-machine local hill-climbing.
---

# LLM Inference Optimization (Production)

## When to use this skill / When NOT to use this skill

- Use when: TTFT or TPOT breaching an SLO, or writing one.
- Use when: GPU utilization looks fine but cost per million tokens is high.
- Use when: Choosing vLLM vs SGLang vs TensorRT-LLM vs TGI vs llama.cpp.
- Use when: Sizing GPUs for a known QPS and context-length distribution.
- Use when: Long context where KV cache eats HBM.
- Not for: Local single-machine tok/s hill-climb (use inference-optimisation); deployment packaging/Kubernetes (use llm-deployment).

## Workflow

1. Separate phases: prefill is compute-bound, decode is HBM-bandwidth-bound; they want different optimizations.
2. Track TTFT, TPOT, goodput, MFU/MBU, KV-cache hit rate, cost per million output tokens, at p50/p95/p99.
3. Batching is the biggest throughput win: it moves decode from bandwidth-bound toward compute-bound.
4. Never serve latency paths with weight offloading to CPU DRAM; use tensor parallelism only on fast interconnect.
5. Quantize in order: FP8 on H100, INT8 weight-only, INT4 AWQ/GPTQ when memory-bound; benchmark on your eval.
6. Speculative decoding when acceptance is high and MBU unsaturated: draft 5-20x smaller, K=4-7.
7. Enable continuous batching, PagedAttention and prefix caching for shared system prompts.
8. Consider prefill/decode disaggregation only at scale with NVLink/InfiniBand KV transfer.
9. Compare self-host vs managed on cost per million tokens at equal goodput, not headline price.

## Example

```
mbu = params * bytes_per_param * tokens_per_sec / peak_hbm_bandwidth
cost_per_1m = machine_cost_per_hour / 3600 / output_tok_s * 1e6
# report both with p95 TTFT/TPOT and goodput, never mean latency alone
```

## Pitfalls

- nvidia-smi GPU percent is meaningless; MFU/MBU are the real metrics.
- Speculative decoding gives nothing when MBU already saturated.
- Bad AWQ/GPTQ calibration can be worse than INT8.
- PCIe is not fast enough for tensor parallelism on large models.

## Success criteria

- Baseline and optimized numbers at same model, context and SLO.
- Goodput, not just throughput, improves or cost falls.
- Quality eval unchanged within tolerance after compression.
- Engine choice justified by workload, not fashion.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): hung-phan/ml-skills inference-optimization.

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
