---
name: graphrag-builder
description: Build and query a knowledge-graph RAG system for multi-hop and global-summary questions plain vector RAG cannot answer, using Microsoft GraphRAG, LightRAG, or nano-graphrag. Use when someone says GraphRAG, LightRAG, community summaries, global search, or multi-hop retrieval. Not for plain semantic chunk retrieval or reranking only.
---

# GraphRAG Builder

## When to use this skill / When NOT to use this skill

- Use when: Corpus-wide thematic questions needing whole-corpus reasoning, not top-k chunks.
- Use when: Multi-hop entity questions: how is A connected to C across documents.
- Use when: Vector RAG returns locally relevant chunks but fails synthesis.
- Use when: Both entity-precise local and theme-level global retrieval are needed.
- Not for: Plain semantic retrieval (use ai-rag-pipeline), better chunk ranking only (use chunking-retrieval-re-ranking-empirical-evaluation), or measuring an existing RAG only.

## Workflow

1. Confirm corpus size and cost ceiling first: graph indexing calls an LLM per chunk plus per community.
2. Pilot on a small sample with a mini/flash extraction model before indexing thousands of docs.
3. Pick engine: Microsoft GraphRAG for turnkey CLI, LightRAG for incremental Python inserts, nano-graphrag to read/modify the pipeline.
4. Index: extract entities/relationships, cluster communities (Leiden), pre-generate community summaries.
5. Route queries: global for themes, local for entity facts, hybrid/mix for connection questions, basic/naive as vector baseline.
6. Verify the index holds entities, relationships and community reports, not only chunk vectors.
7. A/B the same corpus-wide question against plain vector RAG; keep graph only if it wins on synthesis.

## Example

```
graphrag init --root ./ragtest  # scaffold settings/prompts
# add .txt corpus to ./ragtest/input/, set key in .env (never commit it)
graphrag index --root ./ragtest
graphrag query --root ./ragtest --method global --query 'What are the top themes?'
graphrag query --root ./ragtest --method local --query 'Who is X and what are key relationships?'
```

## Pitfalls

- Indexing cost explodes with corpus size; always pilot and cache.
- Too-large chunks give sparse generic entities and useless communities.
- Global search is wasteful for point lookups; route those to local/hybrid.
- LightRAG needs both initialize_storages() and initialize_pipeline_status() before insert/query.
- These libraries drift fast; pin versions and check installed README on API errors.

## Success criteria

- Global and local modes return materially different, appropriate answers.
- Answers cite community/report ids and spot-checked claims match source text.
- Graph index artifacts exist and are persisted.
- Graph beats vector baseline on synthesis/connection questions, or the graph is dropped.

## Notes

- Verify current tool versions and APIs against official docs before running commands; this domain moves fast.
- Never commit API keys or credentials; read them from environment or a secret store.
- Measure on representative data and report numbers with their method, not impressions.
- Source (text-only recovery, adapted): sebduffy-prog/SebDuffy skills/rag/graphrag-builder (updated 2026-07-09).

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
