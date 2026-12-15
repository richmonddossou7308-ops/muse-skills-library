---
name: semantic-layer-and-metric-governance
description: Guides agents through semantic layer and shared metric design. Use when defining business metrics, reusable dimensions, governed metric contracts, or shared semantic models consumed by dashboards, analytics tools, or other teams. Not for ad hoc BI formulas when a metric needs cross-team trust.
---

# Semantic Layer And Metric Governance

## When to use / When NOT to use
Guides agents through semantic layer and shared metric design. Use when defining business metrics, reusable dimensions, governed metric contracts, or shared semantic models consumed by dashboards, analytics tools, or other teams. Not for ad hoc BI formulas when a metric needs cross-team trust.

## Overview
Use this skill when the challenge is consistency of meaning, not just correctness of rows. It helps agents define shared metrics and dimensions so teams stop rebuilding conflicting logic in every downstream tool.

## When to Use
- defining or changing business metrics
- introducing a semantic or metric layer
- standardizing dimensions and filters across teams
- governing high-value shared KPIs

Do not rely on ad hoc BI formulas when a metric needs cross-team trust.

## Workflow
1. Define the metric contract. Include:
   - owner
   - exact business meaning
   - grain
   - numerator and denominator logic
   - filters and exclusions
2. Standardize shared dimensions and time logic.
   - one definition per dimension (customer, product, region) reused by every consumer
   - explicit timezone, calendar, and fiscal-period rules for time dimensions
   - document how late-arriving and restated data affect each metric
3. Map consumers and expected use cases.
   - A metric used in finance, product, and operations may need stronger governance than a local team report.
   - list dashboards, exports, and teams that consume the metric before changing it
4. Keep metric logic centralized where possible.
   - define calculation logic once in the semantic layer, not per dashboard
   - downstream tools reference the governed definition instead of reimplementing it
5. Version or migrate breaking metric changes deliberately.
   - announce definition changes with effective dates and trend impact
   - keep old and new definitions distinguishable during migration
   - never silently redefine a KPI that stakeholders trend over time

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Everyone already knows what revenue means." | Teams often carry different assumptions about refunds, timing, and exclusions. |
| "The BI layer can handle this locally." | Local formulas multiply inconsistency and make audits harder. |
| "Minor metric changes do not need change management." | Even small definition shifts can invalidate trend lines and stakeholder trust. |

## Red Flags
- no named metric owner
- filters and exclusions are implicit
- the same KPI exists in multiple incompatible forms
- definition changes are shipped without communication

## Verification
- Metric ownership and business meaning are explicit
- Shared dimensions and filters are standardized
- Consumer impact is considered for metric changes
- Breaking definition changes have a migration or communication path

<!-- Source: vaquarkhan/data-engineering-agent-skills, skills/semantic-layer-and-metric-governance/SKILL.md, MIT. Text-only recovery via browser 2026-12-11. -->

## Worked Example: Defining "Revenue" Once
- Owner: finance analytics lead, named in the metric contract.
- Meaning: recognized revenue net of refunds and chargebacks, excluding tax.
- Grain: one row per order per day; numerator is net recognized amount, denominator is not applicable.
- Filters: completed orders only; test and internal accounts excluded explicitly.
- Time logic: recognition date in UTC, fiscal calendar mapping documented.
- Consumers: finance close, product dashboard, operations weekly review.
- Change rule: any redefinition ships as a new version with an effective date.
- Verification: dashboard totals reconcile to the finance close for the same window.
