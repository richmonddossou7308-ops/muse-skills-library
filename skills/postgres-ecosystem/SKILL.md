---
name: postgres-ecosystem
description: Activate this skill for PostgreSQL, Supabase, Neon databases, complex SQL queries, migrations, or Row Level Security (RLS). Use when designing schemas, tuning queries, writing safe migrations, or enforcing multi-tenant isolation.
---

# PostgreSQL & Modern Cloud Database Ecosystem

> Scope: PostgreSQL core principles, Supabase architecture & RLS security, Neon branching & serverless workflows, query optimization, indexing strategies, and zero-downtime database migrations.
> Source: omspradippatil/Claude-Skills (MIT), text-only recovery 2026-12-11.

## When to Activate
- Designing relational database schemas and constraints
- Implementing or auditing Row Level Security (RLS) policies
- Supabase integrations (Auth, Storage, Edge Functions, Realtime)
- Neon database branching for CI/CD and pull request environments
- Writing safe, reversible SQL migrations
- Optimizing slow queries with `EXPLAIN (ANALYZE, BUFFERS)`
- Establishing indexing strategies (B-Tree, GIN, BRIN, Partial, Expression)
- Connection pooling and scaling (PgBouncer, Supavisor)

## 1. Schema Design Principles
### Strict Constraints & Integrity
- Always use `NOT NULL` unless a column is genuinely optional.
- Explicitly define foreign key constraints with sensible `ON DELETE` behavior (`CASCADE`, `RESTRICT`, or `SET NULL`).
- Use UUIDv7 or `BIGINT GENERATED ALWAYS AS IDENTITY` for primary keys. UUIDv7 provides time-sortable random keys that reduce B-tree index fragmentation.
- Use native types: `timestamptz` for all timestamps, `text` over arbitrary `varchar(255)`, `jsonb` over `json`.
- Enforce business invariants using `CHECK` constraints (e.g., `CHECK (price >= 0)`, `CHECK (end_date >= start_date)`).

### Normalization vs Pragmatic Denormalization
- Default to 3NF (Third Normal Form) for transactional integrity.
- Use `jsonb` only for semi-structured data, dynamic user attributes, or audit logs.
- When querying inside `jsonb`, create GIN indexes (`CREATE INDEX ON table USING gin (data jsonb_path_ops);`) or expression indexes on specific keys.

## 2. Row Level Security (RLS) & Multi-Tenant Isolation
### Universal RLS Rules
1. Always enable RLS explicitly: `ALTER TABLE organizations ENABLE ROW LEVEL SECURITY;` and `FORCE ROW LEVEL SECURITY` where supported.
2. Deny by default: enabling RLS without policies denies all operations except for superusers.
3. Separate policies per action: do not use `FOR ALL` for combined read/write logic. Write distinct policies for `SELECT`, `INSERT`, `UPDATE`, and `DELETE`.

### Supabase RLS Patterns
```sql
CREATE POLICY "Users can view members of their organization"
ON org_members FOR SELECT TO authenticated
USING (org_id IN (SELECT om.org_id FROM org_members om WHERE om.user_id = auth.uid()));

CREATE POLICY "Users can update their own profile"
ON profiles FOR UPDATE TO authenticated
USING (id = auth.uid()) WITH CHECK (id = auth.uid());
```

### Critical RLS Traps to Avoid
- Never expose `service_role` or postgres admin keys in client bundles. Only public `anon` keys belong in the client.
- Recursive policies: if policy on table A queries table A, it causes infinite recursion. Use helper security-definer functions or JWT metadata claims.
- Index RLS filter columns (`user_id`, `org_id`, `tenant_id`), otherwise every row lookup triggers a sequential scan.

## 3. Safe, Zero-Downtime Migrations
- Never perform destructive schema changes in a single deployment.
- Always write reversible migrations with a verified rollback script.
- Add columns with default values without lock in modern Postgres (11+ is instant).
- Create indexes concurrently: `CREATE INDEX CONCURRENTLY idx_orders_customer ON orders (customer_id);`
- Never add a `NOT NULL` constraint to an existing column without a `CHECK ... NOT VALID` followed by `VALIDATE CONSTRAINT`.

### Expand and Contract Migration Lifecycle
1. Expand: add the new column alongside the old; dual-write in application code.
2. Backfill in small batched transactions to prevent replication lag and lockouts.
3. Switch application reads to the new column.
4. Contract: drop the old column after a safe monitoring period.

## 4. Query Optimization & Indexing
Always examine execution plans using `EXPLAIN (ANALYZE, BUFFERS, VERBOSE, COSTS)`. Look for Seq Scan on large tables, Rows Removed by Filter, and Buffers shared read.
- B-Tree: default for equality, range, and BETWEEN queries. Composite index column order: equality columns first, then range/sorting columns.
- Partial index for filtering sub-states, e.g. `CREATE INDEX idx_unprocessed_jobs ON jobs (priority DESC, created_at ASC) WHERE status = 'pending';`
- GIN index for arrays, full-text search (`tsvector`), and `jsonb`.

## 5. Cloud Platforms: Supabase & Neon Workflows
### Neon Database Branching
- Use Neon branches in CI to provision an instant copy-on-write clone per Pull Request.
- Run migrations against the PR branch, run integration/E2E tests, terminate the branch on merge/closure.
- Never run manual experimental queries against production compute; use a point-in-time branch.

### Supabase Edge & Storage
- Validate uploads with explicit Storage bucket security policies.
- Edge Functions verify authorization headers and validate JWTs before business logic.
- Run scheduled maintenance (`VACUUM ANALYZE`) on heavily churned tables to control bloat.

## Success criteria
Schema uses native types and constraints, RLS is deny-by-default with per-action policies and indexed filter columns, migrations are reversible and lock-safe, and slow queries are diagnosed with EXPLAIN before any index is added.
