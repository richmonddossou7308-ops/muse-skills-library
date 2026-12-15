---
name: rag-systems
description: Build retrieval that works: chunking strategy, embeddings, hybrid dense+BM25 search, cross-encoder reranking and RAG-triad evals. Use when building RAG pipelines, chunking documents, or designing vector search. Not for GraphRAG community synthesis or a single vendor vector DB setup.
---

# RAG Systems (Production Retrieval)

## When to use this skill / When NOT to use this skill

- Use when: Production RAG where exact codes, SKUs or acronyms must match.
- Use when: Naive vector-only RAG hallucinates or misses keyword facts.
- Use when: Designing ingestion, hybrid retrieval and context assembly together.
- Use when: Writing a RAG architecture specification with eval targets.
- Not for: Multi-hop graph questions (use graphrag-builder); empirical chunking/rerank study design (use chunking-retrieval-re-ranking-empirical-evaluation).

## Workflow

1. Chunk on semantic boundaries: markdown headers, then recursive split with 15-20 percent overlap.
2. Consider parent-document retrieval: embed 128-token children, return ~1024-token parents to the LLM.
3. Run dense vector and sparse BM25 indexes in parallel; dense misses exact identifiers, BM25 misses paraphrase.
4. Fuse rankings with Reciprocal Rank Fusion, k=60.
5. Retrieve top-50 hybrid candidates, cross-encoder rerank (Cohere Rerank / bge-reranker-large) to top 3-5.
6. Place strongest passages first and last in context to fight lost-in-the-middle.
7. Evaluate the RAG triad: context relevance, groundedness/faithfulness, answer relevance on a golden set.
8. Ship a spec: ingestion, embedding model/dims, vector DB, sparse index, fusion, reranker, funnel sizes, eval scores.

## Example

```
score(d) = sum over systems m of 1 / (60 + rank_m(d))  # RRF
candidates = rrf(dense_top50, bm25_top50)[:50]
passages = reranker.rerank(query, candidates)[:5]  # only these enter the prompt
```

## Pitfalls

- Vector-only naivete: exact error codes and SKUs need BM25.
- Context stuffing 40 raw chunks degrades reasoning and cost.
- Shipping without groundedness measurement on a golden suite.
- Arbitrary fixed-length splits cut sentences and tables in half.

## Success criteria

- Hybrid retrieval demonstrably beats vector-only on golden queries including exact-term cases.
- Reranker funnel 50 to 3-5 documented with latency.
- Groundedness and context relevance tracked against explicit targets.
- Prompt cites sources and refuses when context is absent.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): poorvith-mp/skills-agents skills/rag-systems (reviewed 2026-09-06).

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
