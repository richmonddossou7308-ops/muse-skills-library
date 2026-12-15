---
name: quantization-format-expert
description: Pick between GGUF K/IQ quants, AWQ, GPTQ, bitsandbytes NF4, EXL2, MLX 4-bit and NVFP4 by hardware and serving stack. Use when creating, converting or publishing quantized model files, choosing AWQ vs GPTQ for vLLM, or shipping sub-4-bit edge models. Not for training-time QLoRA recipes.
---

# Quantization Format Expert

## When to use this skill / When NOT to use this skill

- Use when: Choosing a quantization format for a release matrix.
- Use when: Debugging quality regressions after quantization.
- Use when: AWQ vs GPTQ vs GGUF for a given engine.
- Use when: Sub-4-bit shipping for memory-constrained edge devices.
- Not for: QLoRA training setup (use lora-qlora-recipes); exported-checkpoint promotion gates (use quantized-export).

## Workflow

1. Match format to engine first: GGUF for llama.cpp/Ollama, AWQ/GPTQ-Marlin for vLLM, MLX for Apple Silicon, NF4 for QLoRA training.
2. Laptop CPU/Apple non-MLX default: GGUF Q4_K_M; better quality Q5_K_M; near-lossless Q8_0.
3. Sub-4-bit GGUF: IQ quants with an imatrix calibration file, accepting slower AVX2 inference.
4. NVIDIA serving throughput: AWQ-Marlin or GPTQ-Marlin; GPTQ desc_act=False to keep Marlin kernels.
5. Hopper/Blackwell: NVFP4/FP8, noting NVFP4 LoRA adapter limits.
6. EXL2 only when ExLlamaV2 is the runtime; best quality per bit, zero portability.
7. Calibrate AWQ/GPTQ on a balanced set matching traffic languages and domains.
8. Always convert from original fp16/bf16 source; never re-quantize a quantized file.
9. Measure perplexity and task eval after quantization; quant is never free.

## Example

```
./llama-quantize model-f16.gguf model-q4_K_M.gguf Q4_K_M
vllm serve ./model-awq --quantization awq_marlin
mlx_lm.convert --hf-path <model> --mlx-path ./model-mlx-4bit -q --q-bits 4
```

## Pitfalls

- Quantizing below Q5 without imatrix loses measurable perplexity.
- Narrow English-only calibration shifts multilingual quality.
- bitsandbytes serving throughput trails AWQ/GPTQ; it is the training path.
- MLX on Intel Mac or Linux is unusable; M-series only.

## Success criteria

- Format matches target engine and hardware, verified by a load test.
- Quality delta measured on an eval set vs fp16 baseline.
- Calibration data and source checkpoint recorded.
- File size and memory headroom fit the device with KV cache.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): anubhavg-icpl/vibe quantization-format-expert (CC-BY-NC-SA-4.0).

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
