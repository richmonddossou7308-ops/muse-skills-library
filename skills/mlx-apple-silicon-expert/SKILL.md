---
name: mlx-apple-silicon-expert
description: Run, quantize, fine-tune (LoRA/QLoRA) and serve LLMs and VLMs natively on Apple Silicon with MLX and mlx-lm/mlx-vlm. Use when deploying, running or configuring local LLM inference or local fine-tuning on a Mac. Not for GGUF cross-platform serving or NVIDIA training.
---

# MLX Apple Silicon Expert

## When to use this skill / When NOT to use this skill

- Use when: Native Metal local inference on M-series Macs.
- Use when: Local LoRA/QLoRA fine-tuning without a cloud GPU.
- Use when: Converting Hugging Face models to MLX 4-bit/8-bit.
- Use when: Serving an OpenAI-compatible endpoint or VLM via mlx-vlm.
- Not for: Cross-platform GGUF (use llama-cpp); GUI wrapper experience; NVIDIA fine-tuning (use unsloth/axolotl).

## Workflow

1. Apple Silicon only: MLX targets Metal; x86 Macs and Linux are unsupported.
2. Prefer 4-bit mlx-community models for memory-to-quality ratio; track unified memory as one shared pool.
3. Generate via mlx_lm.generate CLI or Python load/generate for scripts.
4. Convert with mlx_lm.convert and quantization flags; group size 64 is a sound default.
5. Fine-tune with mlx_lm.lora; a quantized base model automatically means QLoRA.
6. Data format: train.jsonl/valid.jsonl with prompt/completion or text fields.
7. Serve with mlx_lm.server for an OpenAI-compatible daemon; mlx_vlm for vision models.
8. Size by Mac: 8GB 3B 4-bit, 16GB 7B 4-bit, 32GB 13B comfortable, 64GB+ 30B/70B short context.
9. Resume training with the resume-adapter flag, not the adapter-path flag.
10. Fuse adapters back for export only after evaluating the adapter separately.

## Example

```
mlx_lm.generate --model mlx-community/Qwen2.5-7B-Instruct-4bit --prompt 'Hello'
mlx_lm.convert --hf-path <hf-model> --mlx-path ./model-mlx-4bit -q -q-bits 4
mlx_lm.lora --model <base> --train --data ./data --iters 600 --batch-size 2
```

## Pitfalls

- Unified memory exhaustion: OS, apps, model, KV and activations share one pool.
- Training all layers burns memory; start with half the layer count.
- GGUF files are not loaded by MLX; formats differ.
- Numerics differ slightly from HF reference; verify benchmarks with same prompt and seed.

## Success criteria

- Model fits with headroom at the required context length.
- Generation or server smoke test passes on the target Mac.
- Fine-tune evaluated against base on held-out prompts before fusing.
- Memory use measured, not assumed from parameter count.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): anubhavg-icpl/vibe mlx-apple-silicon-expert (CC-BY-NC-SA-4.0).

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
