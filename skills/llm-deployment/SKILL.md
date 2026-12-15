---
name: llm-deployment
description: Deploy and serve LLMs efficiently: vLLM, TGI, Ollama, llama.cpp, TensorRT-LLM, quantization, KV-cache, continuous batching, speculative decoding, tensor parallelism, streaming, Docker/Kubernetes, cost-performance. Use when deploying LLMs or setting up self-hosted inference infrastructure. Not for inference math/SLO analysis alone.
---

# LLM Deployment

## When to use this skill / When NOT to use this skill

- Use when: Deploying an LLM for production or self-hosted inference.
- Use when: Choosing a serving framework for hardware and concurrency.
- Use when: Docker/Kubernetes packaging of a model server.
- Use when: Streaming responses and API gateway setup.
- Not for: Latency/cost SLO analysis (use inference-optimization); local laptop tuning (use local-inference-tuning).

## Workflow

1. Production GPU default: vLLM with PagedAttention and continuous batching, OpenAI-compatible server.
2. Set max_model_len to the real need; over-allocating KV cache wastes GPU memory.
3. Quantize appropriately: FP8 on H100-class, AWQ/GPTQ 4-bit when memory-bound, GGUF for CPU/edge.
4. Ollama/llama.cpp for dev and edge; TGI/TensorRT-LLM for specialized NVIDIA paths.
5. Pre-download models in the image build, not at runtime; pin model and engine versions.
6. Kubernetes: GPU resource limits, readiness probe with generous initial delay for model loading.
7. Stream tokens for UX; separate API gateway from the inference server.
8. Load test with realistic prompt-length distribution before scaling replicas.
9. Managed endpoints: validate config files and env vars before creation; record teardown instructions first.
10. Watch train/serve version skew in tokenizer/config files between training and serving containers.

## Example

```
vllm serve <model> --tensor-parallel-size 1 --gpu-memory-utilization 0.9 \
  --max-model-len 4096 --port 8000
# then smoke-test /v1/chat/completions and /health before routing traffic
```

## Pitfalls

- Exec-form container CMD does not expand environment variables; inline or use shell form deliberately.
- A creating managed endpoint may be undeletable until it fails; validate cheaply first.
- Long generations need streaming APIs where synchronous calls time out.
- AutoAWQ is deprecated in newer vLLM paths; check current quantization tooling.

## Success criteria

- Health and chat smoke tests pass on the deployed endpoint.
- Load test at realistic prompt lengths meets latency target.
- Model/engine versions pinned and teardown path recorded.
- GPU memory headroom verified under concurrent requests.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): timwukp/MLOps-agent-skills llm-deployment (Apache-2.0).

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
