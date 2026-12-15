---
name: managing-databases
description: Guides database architecture decisions for PostgreSQL, DuckDB, Parquet, PGVector, and Neo4j. Use when designing schemas, choosing storage strategies, optimizing queries, tuning maintenance, configuring vector search, modeling graph data, or diagnosing performance issues across OLTP, OLAP, similarity search, and graph workloads.
---

# Database Management

Decision guidance for PostgreSQL, DuckDB, Parquet, and Neo4j in hybrid storage architectures.
Source: rileyhilliard/claude-essentials via MDSkill, text-only recovery 2026-12-11.

## When to use which database
| Workload | Use | Why |
|---|---|---|
| Transactional (CRUD, users, sessions) | PostgreSQL | ACID, row-level locking, indexes |
| Analytical (aggregations, scans) | DuckDB | Columnar, vectorized, parallel |
| Data storage/interchange | Parquet | Compressed, columnar, portable |
| Metadata + relationships | PostgreSQL | Foreign keys, constraints |
| Ad-hoc exploration | DuckDB | Fast on Parquet, no ETL needed |
| Time-series with point lookups | PostgreSQL + partitioning | Partition pruning + indexes |
| Time-series analytics | DuckDB on Parquet | Scan performance |
| Vector similarity search | PostgreSQL + PGVector | HNSW/IVFFlat indexes, hybrid search |
| RAG / semantic search | PostgreSQL + PGVector | Embeddings + metadata in same DB |
| Graph traversals / relationships | Neo4j | Native graph, index-free adjacency |
| Pattern matching / fraud detection | Neo4j | Multi-hop traversal, path finding |
| Knowledge graphs / ontologies | Neo4j | Flexible schema, relationship-first |

Hybrid pattern: PostgreSQL for transactional data and metadata; DuckDB + Parquet for analytical content, aggregations, time-series.

## PostgreSQL quick reference
Use for metadata, relationships, OLTP, anything needing ACID.
- Partition tables >100M rows or with retention requirements
- Index columns in WHERE/JOIN clauses, not everything
- Tune autovacuum for high-churn tables

## DuckDB quick reference
Use for analytics, aggregations, Parquet queries, data exploration.
- Prefer Parquet files over CSV (10-100x faster)
- Let DuckDB auto-parallelize; don't micro-optimize
- For remote data, increase threads beyond CPU count

## Parquet quick reference
Use for storing analytical data, data interchange, columnar compression.
- Target 128MB-1GB file sizes
- Partition by low-to-moderate cardinality columns (date, region)
- Sort by columns used in filters for better pruning

## PGVector quick reference
Use for similarity search, RAG applications, semantic search, recommendations.
- HNSW for low-latency, high-recall (default choice)
- IVFFlat for memory-constrained or batch-updated data
- Use iterative scan for filtered queries
- Consider hybrid search (vector + keyword) for 8-15% accuracy boost

## Neo4j quick reference
Use for graph traversals, relationship-heavy queries, pattern matching, knowledge graphs.
- Model around your queries, not your source data
- Promote properties to nodes when you need to traverse through shared values
- Use specific relationship types to avoid supernode bottlenecks
- Bound all variable-length paths (`[*1..5]`, never `[*]`)
- Use parameters in Cypher for execution plan caching

## Cross-database conventions
Naming: snake_case tables/columns (PostgreSQL, DuckDB, Parquet); camelCase properties and PascalCase labels (Neo4j); singular table names in PostgreSQL; plural directory names for Parquet collections.
Normalization: lookup tables normalized in PostgreSQL when they change frequently, denormalized in DuckDB/Parquet when static; joins at query time in PostgreSQL for complex relationships, pre-join for Parquet analytics.
Timestamps: store UTC always; PostgreSQL `TIMESTAMPTZ`; Parquet `TIMESTAMP` with `isAdjustedToUTC=true`; DuckDB reads both.

## Performance debugging checklist
PostgreSQL slow query: run `EXPLAIN (ANALYZE, BUFFERS)`; check sequential scans; verify indexes on filter/join columns; check `pg_stat_user_tables` for bloat; review `work_mem` for disk sorts.
DuckDB slow query: check CSV vs Parquet; verify no `SELECT *` on remote data; check thread count; look for unnecessary type conversions.
Parquet slow reads: verify predicate pushdown; check file sizes; confirm sorting by filter columns; watch high-cardinality partition keys.
PGVector slow search: verify index use with EXPLAIN; check `ef_search` (HNSW) or `probes` (IVFFlat); enable iterative scan for filtered queries; consider partial indexes for common filters.
Neo4j slow query: run `PROFILE`, read operators bottom-up; look for `AllNodesScan` or `NodeByLabelScan`; check CartesianProduct; verify parameters are used; check unbounded variable-length paths; monitor `page_cache.hit_ratio` (below 98% = more page cache).

## Success criteria
Each workload is matched to an engine with a stated reason, conventions are consistent across engines, and any performance claim is backed by the relevant engine's plan/profile output rather than intuition.
