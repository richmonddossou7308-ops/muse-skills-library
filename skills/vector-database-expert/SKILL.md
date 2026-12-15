---
name: vector-database-expert
description: Vector databases and dense ANN: Milvus, Weaviate, Qdrant, pgvector, Pinecone and peers; HNSW/IVF-PQ/DiskANN, filtered ANN, quantization, hybrid BM25+RRF, embedding versioning, recall/QPS benchmarking. Use when picking a vector DB, auditing index parameters, or debugging poor RAG retrieval. Not for one vendor's app best practices.
---

# Vector Database Expert (ANN)

## When to use this skill / When NOT to use this skill

- Use when: Picking a vector database or deciding pgvector vs dedicated.
- Use when: Designing HNSW/IVF parameters and filtered search.
- Use when: Recall collapse under metadata filters.
- Use when: Benchmarking recall vs latency vs memory honestly.
- Not for: Weaviate application specifics (use weaviate-best-practices); embedding model choice (use embedding-models).

## Workflow

1. First check existing infra: Postgres means pgvector, Elastic/OpenSearch native, Redis RediSearch; zero new infra wins.
2. HNSW default when RAM fits; DiskANN/SPANN for disk/billion scale; IVF-PQ when memory budget dominates.
3. Tune HNSW: M 16-64, efConstruction 100-400, efSearch 40-500 as the recall-latency knob.
4. Benchmark filtered recall, not just unfiltered: post-filter, pre-filter and filtered-HNSW behave very differently.
5. Quantize deliberately: int8 scalar 4x, PQ 8-32x, binary 32x with float re-rank of top-N.
6. Hybrid BM25+vector with RRF is the production default; pure vector is a prototype.
7. Attach metadata (source, section, page, chunk id, embedding model version) to every vector.
8. Reindex fully on embedding model change; never mix model versions in one index.
9. Benchmark at fixed recall: report recall@K, QPS, build time, memory per million vectors.

## Example

```
BM25 top-50 and vector top-50 -> RRF fusion -> rerank -> top-10
HNSW start: M=16, efConstruction=128; raise efSearch before rebuilding
to trade latency for recall. Measure filtered recall at target selectivity.
```

## Pitfalls

- Cosine without normalization misranks; check the model card.
- Dedicated vector DB when pgvector suffices is infra bloat.
- HNSW build can OOM on ingest; budget RAM for graph plus vectors.
- Vendor fastest claims are meaningless without a recall target.

## Success criteria

- Choice justified against existing infra and scale, with exit plan.
- Recall@K at stated QPS and filter selectivity measured vs exact kNN.
- Index parameters and quantization recorded with memory budget.
- Embedding versioning and reindex plan in metadata.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): AceHack/Zeta vector-database-expert (updated 2026-06-03).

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
