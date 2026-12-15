---
name: duckdb
description: Queries, inspects, transforms, and converts local structured data files (JSON, JSONL, NDJSON, CSV, TSV, Parquet, SQLite) with DuckDB SQL. Use when querying local JSON, CSV, or SQLite files, inspecting schemas and row counts, joining across formats, converting to Parquet, or filtering stdin pipelines. Prefer it over ad hoc Python or jq. Don't use for remote cloud data warehouses (BigQuery, Snowflake, Spanner).
---

# DuckDB CLI Analytics

Fast analytical SQL engine for querying and converting local data files (JSON, JSONL, CSV, TSV, Parquet, SQLite), code diffs, and Markdown files from the shell, without database servers or external imports.
Source: gspencergoog/skills (Apache-2.0), text-only recovery 2026-12-11. Installation instructions from the source are intentionally omitted: check whether `duckdb` is already available before proposing any install.

## Critical Flags
- Always pass `-batch -dark-mode` together in subshells. `-dark-mode` prevents the 5-second OSC terminal-background probe on a TTY; `-batch` disables interactive prompts, progress bars, and paging.
- Pass `-no-stdin` to exit after CLI options when spawned from child-process runners whose stdin pipe stays open (omit when streaming from `/dev/stdin`).
- Agent Mode on v2.0+ (`-agent`, `AI_AGENT=1`): compact Markdown tables with inline types, row/byte caps, JSON errors. Because caps remain active even under `-batch` and redirection, use `-csv` or `-json` for untruncated exports. Omit `-box` on exploratory queries; passing `-box` disables agent auto-detection.
- Output flags: `-json`/`-jsonlines` for structured JSON/NDJSON; `-csv` for uncapped rows with headers; `-markdown` for GFM pipe tables; `-box`/`-no-agent` for human-oriented boxed tables.
- `-manual <function>` (v2.0+) prints offline function signatures and examples: `duckdb -batch -dark-mode -manual regexp_extract`.
- `-format` formats SQL to stdout. `-bail` stops on the first error.

```bash
duckdb -batch -dark-mode -agent -c "SELECT 42 AS answer;"
duckdb -batch -no-stdin -dark-mode -json -c "SELECT 42 AS answer;"
duckdb -batch -dark-mode -manual regexp_extract
```

## Core Gotchas & Invariants
1. Without `-dark-mode`, the OSC color probe still runs on a TTY. Always pass `-batch -dark-mode`.
2. DuckDB uses ANSI SQL 1-based array indexing: `arr[1]` is the first element; `arr[0]` errors.
3. JSONL with varying keys: DuckDB defaults to a shared schema and may drop extra keys. Pass `union_by_name = true` in `read_json`/`read_json_auto`.
4. Malformed JSON lines abort the query; pass `ignore_errors = true` to skip broken lines.
5. `.gz`/`.zst` files are read automatically without manual decompression.
6. Scanning thousands of JSONL files: an explicit `columns={...}` map skips schema inference and speeds scans ~3x. Type nested objects as `STRUCT(...)[]`, or extract strings with `->>`.
7. Both DuckDB and SQLite use `.db` extensions. Run `file path/to/database.db` first; attaching a DuckDB file as SQLITE fails with `file is not a database`.
8. DuckDB v2.0+ writes storage version 69, which v1.5.x cannot open. Pass `-storage-version v1.5.0` for older readers.

## Quick Format & Streaming Patterns
### JSON / JSONL
```sql
SELECT * FROM read_json('logs/*.jsonl', union_by_name=true, ignore_errors=true) LIMIT 10;
SELECT id, user.email, tags[1] AS primary_tag, unnest(tags) AS tag FROM 'users.jsonl';
```
### CSV, TSV & Parquet
```sql
SELECT * FROM 'export.csv.gz' LIMIT 10;
SELECT * FROM 'metrics/*.parquet' WHERE value > 100 LIMIT 10;
SELECT * FROM parquet_schema('metrics/part-00.parquet');
```
### Local databases
```bash
file path/to/database.db
duckdb -batch -dark-mode path/to/database.db -c "SHOW TABLES;"
duckdb -batch -dark-mode -c "ATTACH 'path/to/database.db' AS db (TYPE SQLITE, READ_ONLY); SELECT * FROM db.my_table LIMIT 10;"
```

## Success criteria
Queries run non-interactively with `-batch -dark-mode`, output format matches the consumer (JSON/CSV for programs, agent/markdown for reading), schema surprises (union_by_name, ignore_errors, .db format) are checked explicitly, and exports are not silently truncated by agent-mode caps.

## Conversion patterns
```sql
COPY (SELECT * FROM 'input.csv') TO 'output.parquet' (FORMAT PARQUET);
COPY (SELECT * FROM 'logs/*.jsonl') TO 'logs.parquet' (FORMAT PARQUET);
SELECT count(*) FROM 'data.parquet';
DESCRIBE SELECT * FROM 'data.parquet';
```
Prefer Parquet for repeated analytical scans; keep CSV/JSON only as interchange formats.
- Joining across formats: read each side with its reader function, join on typed keys, and cast explicitly when JSON numbers arrive as strings.
- Inspect before aggregating: DESCRIBE the source, count rows, sample with LIMIT, then write the full query.
- For stdin pipelines, read `/dev/stdin` once into a temp table if the query needs multiple passes.
