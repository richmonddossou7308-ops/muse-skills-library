---
name: embedding-models
description: Embedding model selection across OpenAI, Voyage, Cohere, BGE, E5, Jina, Nomic and mixedbread: MTEB benchmarks, dimensions, cost, latency, multilingual support, instruction-tuning, query-vs-document modes. Use when asked which embedding model, MTEB, dimensions or embedding cost. Not for vector database choice.
---

# Embedding Models Selection

## When to use this skill / When NOT to use this skill

- Use when: Choosing an embedding model for RAG or semantic search.
- Use when: Comparing MTEB scores, dimensions, cost per million tokens.
- Use when: Multilingual, code, long-context or self-hosted requirements.
- Use when: Query/document asymmetry, prefixes and input_type setup.
- Not for: Vector store product choice (use vector-database-expert); fine-tuning an embedding model (use train-sentence-transformers).

## Workflow

1. Decide by constraints first: language, budget, quality priority, self-hosting/data residency.
2. English budget default: text-embedding-3-small or nomic-embed-text-v1.5.
3. Multilingual: BGE-M3, multilingual-e5-large, or Cohere embed-multilingual-v3.
4. Quality-first: voyage-3-large or Cohere embed-v3, ideally with a reranker.
5. Self-host: BGE-M3 (dense+sparse+ColBERT), E5-large, Nomic, mxbai-embed-large.
6. Verify MTEB numbers on the leaderboard and filter by your subtask; numbers drift.
7. Respect query/document modes: Voyage/Cohere input_type, E5 query:/passage:, Nomic search_query:/search_document:.
8. Check max tokens against chunk size; silent truncation hurts recall.
9. Model index and query cost: one-time doc tokens plus monthly query tokens.
10. Pin model+version in config and vector metadata; plan full re-index on change.

## Example

```
doc_vecs = vo.embed(docs, model='voyage-3', input_type='document').embeddings
qry_vec = vo.embed([query], model='voyage-3', input_type='query').embeddings[0]
# E5 instead needs 'passage: ' / 'query: ' prefixes; wrong mode costs recall.
```

## Pitfalls

- Picking by name recognition instead of MTEB retrieval subtask.
- Mixing models between index and query, or partial re-index.
- Locking into 3072 dims with no Matryoshka truncation plan.
- Benchmarking once and never re-testing on a private eval set.

## Success criteria

- Shortlist justified by language, dims, context, cost and hosting.
- Private eval set scored before committing or swapping.
- Query/document mode verified in code.
- Re-index and fallback plan documented.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): claude-dev-suite embedding-models.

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
