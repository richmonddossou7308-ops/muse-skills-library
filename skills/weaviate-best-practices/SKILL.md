---
name: weaviate-best-practices
description: Use when building, migrating, reviewing, or scaling any Weaviate app or service: Docker Compose, Weaviate Cloud, weaviate-client, vector_config, quantization/RQ/HFresh, bulk ingestion, async indexing, hybrid/filtered search, reranking, or RAG. Not for live-cluster administration or ad-hoc data queries.
---

# Weaviate Best Practices

## When to use this skill / When NOT to use this skill

- Use when: Creating or migrating Weaviate collections and schemas.
- Use when: Choosing HNSW vs Flat vs HFresh and RQ quantization.
- Use when: Bulk ingestion, async indexing readiness, hybrid/filtered search.
- Use when: Reviewing a Weaviate RAG service before scaling.
- Not for: Live cluster ops, RBAC/OIDC, backups and monitoring (consult Weaviate deployment docs); generic vector DB choice (use vector-database-expert).

## Workflow

1. Check server and SDK pins first; choose a compatible stable pair from the release matrix and pin both.
2. Make HTTP (8080) and gRPC (50051) reachable; do not add new GraphQL queries, use SDK over gRPC.
3. Configure vectors per collection with vector_config=Configure.Vectors.*; never legacy vectorizer_config.
4. Set AUTOSCHEMA_ENABLED=false; FIELD tokenization for whole-value filters; index_range_filters=True on range-filtered scalars.
5. Index choice: Flat small, HNSW fast in-RAM, HFresh when RAM constrained with SSD available.
6. Start larger HNSW on RQ-8; test RQ-4 on a separate index since bit width cannot change in place.
7. Filtered HNSW: ACORN default; benchmark PathSeer on heavy low-selectivity filters (1.40+).
8. Ingest with data.ingest for one-shot or batch.stream for incremental; always check failed_objects.
9. Derive UUIDv5 from a unique per-object key; pass pre-embedded vectors as a named dict.
10. Async indexing: wait for every shard replica READY with empty vector queue before querying.
11. Hybrid search for BM25+vector; rerank 20 candidates to ~6 passages for RAG rather than paging then reranking.

## Example

```
client.collections.create('Article',
  vector_config=Configure.Vectors.text2vec_ollama(name='body_vector',
    api_endpoint='http://ollama:11434', model='nomic-embed-text',
    source_properties=['body'],
    vector_index_config=Configure.VectorIndex.hnsw(
      quantizer=Configure.VectorIndex.Quantizer.rq(bits=8))),
  properties=[Property(name='body', data_type=DataType.TEXT),
    Property(name='created_at', data_type=DataType.DATE, index_range_filters=True)])
```

## Pitfalls

- Inference endpoint URLs must come from trusted deployment config, never end-user input.
- Missing async-indexing shard reports do not establish readiness.
- Reranking each page separately cannot compare candidates across pages.
- Cloud Free limits (1 collection, HFresh) differ from self-hosted defaults.

## Success criteria

- Schema explicit, autoschema off, range indexes set where filtered.
- Ingestion errors checked and zero unexplained failures.
- Hybrid+rerank query returns cited passages within latency budget.
- Versions pinned and connectivity verified on both HTTP and gRPC.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): weaviate/agent-skills (official), examples Weaviate 1.40.7 / weaviate-client 4.24.1.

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
