---
name: warehouse-performance-and-cost-optimization
description: Guides agents through warehouse performance and cost decisions. Use when optimizing BigQuery, Snowflake, Redshift, Athena, Synapse, or lakehouse query patterns, storage layout, and workload isolation. Not for blind optimization without observed cost or performance signals.
---

# Warehouse Performance And Cost Optimization

## When to use / When NOT to use
Guides agents through warehouse performance and cost decisions. Use when optimizing BigQuery, Snowflake, Redshift, Athena, Synapse, or lakehouse query patterns, storage layout, and workload isolation. Not for blind optimization without observed cost or performance signals.

## Overview
Use this skill when data is correct but too slow or too expensive. It helps agents treat performance and cost as measurable design concerns rather than guesswork.

## When to Use
- slow warehouse queries
- runaway compute or scan cost
- poor partitioning or clustering choices
- overloaded workloads competing on shared compute
- repeated complaints about expensive marts or dashboards

Do not optimize blindly. Start from observed cost or performance signals.

## Workflow
1. Identify the real bottleneck. Measure:
   - scan volume
   - slot or warehouse usage
   - partition pruning
   - join behavior
   - concurrency patterns
2. Classify the problem. Common buckets:
   - physical design
   - SQL pattern
   - workload isolation
   - storage layout
   - refresh frequency
3. Fix the cheapest high-impact issue first. Examples:
   - partitioning (align partition keys with the dominant filter predicates)
   - clustering (sort/cluster on high-selectivity filter columns)
   - pre-aggregation (serve dashboards from rollups, not raw scans)
   - materialization change (view vs table vs incremental model)
   - compute right-sizing (match warehouse/slot size to the workload, isolate heavy jobs)
4. Keep business correctness stable while optimizing.
   - capture row counts and key aggregates before the change
   - re-run the same checks after; any difference must be explained, not waved away
   - never change filters, grain, or definitions as a side effect of a performance fix
5. Record the trade-off. Faster is not always cheaper, and cheaper is not always acceptable.
   - state baseline vs new cost/latency with the measurement window
   - note freshness or concurrency compromises accepted for the saving

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "We just need a bigger warehouse." | More compute often hides poor layout or query design. |
| "Optimization can wait until later." | Cost debt compounds quickly in shared platforms. |
| "The query only runs once a day." | Expensive daily jobs can still be major recurring waste. |

## Red Flags
- performance work starts with no baseline measurement
- cost issues are blamed on the platform alone
- optimizations change business logic without validation
- the same expensive pattern repeats across many models

## Verification
- Baseline cost or performance metrics exist
- The bottleneck category is identified
- The change preserves correctness while improving performance or cost
- The resulting trade-off is documented

<!-- Source: vaquarkhan/data-engineering-agent-skills, skills/warehouse-performance-and-cost-optimization/SKILL.md, MIT. Text-only recovery via browser 2026-12-11. -->
