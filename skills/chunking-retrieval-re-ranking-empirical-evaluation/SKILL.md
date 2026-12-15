---
name: chunking-retrieval-re-ranking-empirical-evaluation
description: Build and optimize two-stage RAG pipelines with bi-encoder retrieval, cross-encoder re-ranking, and empirically validated chunking. Use when asked to 'build a RAG pipeline', 'add re-ranking to retrieval', 'optimize chunking', or 'improve RAG faithfulness'. Not for GraphRAG multi-hop synthesis or vector DB operations alone.
---

# Two-Stage RAG: Chunking, Retrieval, Re-ranking

## When to use this skill / When NOT to use this skill

- Use when: Document QA over policy, legal, technical or medical corpora.
- Use when: Existing RAG has mediocre faithfulness/relevance and needs re-ranking.
- Use when: Choosing recursive vs semantic chunking for ingestion.
- Use when: Setting top-k, chunk size and overlap, or evaluating with RAGAS.
- Not for: Graph/community synthesis (use graphrag-builder) or choosing a vector database product (use vector-database-expert).

## Workflow

1. Analyze corpus structure: headings, tables, lists, length, homogeneity; hierarchical vs flat decides chunking.
2. Structured docs: recursive splitting, start 512 tokens, 50 overlap, paragraph then sentence separators.
3. Heterogeneous docs: semantic splitting on sentence-embedding similarity drops, cap 512 tokens.
4. Prepend section headers to each chunk; keep source, section and position metadata.
5. Embed with a bi-encoder (all-MiniLM-L6-v2 light, bge-large/e5-large higher quality); store in FAISS/Chroma/Qdrant/Pinecone.
6. Stage 1 retrieve top-10 by cosine for recall; stage 2 cross-encoder (ms-marco-MiniLM-L-6-v2) reranks to top-3.
7. Grounding prompt: answer only from context, cite sections, say insufficient information when absent.
8. Evaluate RAGAS faithfulness and relevance; target at least 0.75 each before shipping.
9. Iterate: low faithfulness means reranker passes junk; low relevance means chunking fragments facts.
10. For multi-step queries add parent/neighbour chunk retrieval from the same section.

## Example

```
candidates = vectorstore.similarity_search(query, k=10)  # wide recall
pairs = [(query, d.page_content) for d in candidates]
scores = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2').predict(pairs)
docs = [d for d,_ in sorted(zip(candidates,scores), key=lambda x:-x[1])[:3]]
```

## Pitfalls

- Bi-encoder top-3 only leaves large faithfulness gains unused.
- Chunks under 256 or over 1024 tokens fragment or dilute reasoning.
- Zero overlap loses facts spanning boundaries; use at least 10 percent.
- Uniform low cross-encoder scores signal out-of-domain reranker; fall back and consider domain tuning.
- Tables and multi-column layouts break both recursive and semantic splitting; parse structure first.

## Success criteria

- RAGAS faithfulness and relevance measured on a held-out QA set, not vibes.
- Before/after reranking comparison recorded.
- Citations point to retrieved sections; unsupported claims flagged.
- Chunking choice justified by an A/B on a corpus sample.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): ndpvt-web/arxiv-claude-skills (Maharjan & Yadav 2026 study cited).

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
