---
name: shrink-report
description: 'Write a retail shrink report: how much stock was lost, where, split into theft, damage and waste, supplier and delivery error, and administrative error, with evidence for each and a short action plan. Use when asked to write a shrink report, explain stock loss, why shrinkage is up, or analyse shrink by department. Not for planning the count itself (use stock-take-plan).'
---

# Shrink Report

## When to use this skill
- Explaining stock loss after a stock take, by department or product line.
- Preparing a loss report for an owner or area manager.
- Separating waste and damage from theft in the loss figure.

## When NOT to use this skill
- Planning or reconciling the count itself: use stock-take-plan.
- Accusing or investigating an individual: that goes through the organisation's
  own process, never this report.

Shrink is the gap between the stock the books say a shop has and the stock on
the shelf. A useful report does not stop at the total. It says where the loss
is, how sure anyone is about the cause, and what will be done by whom. Be
strict about not presenting a guess as a finding.

## What this produces
- Shrink for the period as value at cost and as a percentage of sales, against
  the previous period and the target.
- A breakdown by department and by cause category.
- The top loss lines by value.
- For each cause, the evidence and a confidence level.
- Three to six owned actions with dates, and the measure that will show
  whether they worked.

## Required inputs
Ask for these if not provided:
- Period covered and the stock take dates at each end.
- Sales for the period, by department if available, in FCFA.
- Variance data: product, department, units and value, known and unknown loss.
- Recorded waste, markdowns, damages and returns to supplier. For bakery and
  food, unsold perishables recorded daily are known loss, not shrink mystery.
- Delivery discrepancies and credit claims.
- Incidents: thefts recorded, till shortages, voids and refund reports,
  Mobile Money reversals.
- The shrink target and last period's figure.
- Any changes in the period: new layout, new staff, new supplier, new channel
  such as WhatsApp orders.

## Framework
1. **Define it once.** Shrink value equals book stock minus counted stock, at
   cost. Shrink rate equals shrink value divided by sales for the period.
   State whether sales are at retail and loss at cost.
2. **Known and unknown.** Recorded waste, damage and markdowns are known
   loss. The remainder is unknown loss and needs a cause.
3. **Four cause categories.** External theft, internal theft, supplier and
   delivery error, administrative and process error (pricing, scanning, unit
   of measure, unrecorded waste).
4. **Evidence before attribution.** Assign unknown loss to a cause only where
   there is evidence: incident logs, delivery checks, till exception reports,
   location of the loss. The rest stays "unexplained".
5. **Concentration.** A small number of lines usually carries most of the
   loss. Rank by value.
6. **Actions target causes.** Each action names the cause it addresses, the
   owner, the date and the measure.

## Output format
### Shrink report: shop, period
**Headline:** shrink value at cost, rate of sales, against last period and target.

| Department | Sales | Shrink value | Shrink rate | Change |
|---|---|---|---|---|

**By cause**

| Cause | Value | Share | Evidence | Confidence |
|---|---|---|---|---|
| Known: waste and damage | | | | High |
| External theft | | | | |
| Internal theft | | | | |
| Supplier and delivery | | | | |
| Administrative error | | | | |
| Unexplained | | | | |

**Top loss lines**

| Product | Department | Units | Value | Note |
|---|---|---|---|---|

**What changed this period:** list the changes.

**Actions**

| Action | Cause addressed | Owner | By | Measure |
|---|---|---|---|---|

**Next review:** date.

**Assumptions and gaps**
- How unknown loss was split, and what that split rests on.
- Data that would move loss out of "unexplained".

## Quality checks
- [ ] The basis is stated: loss at cost, sales at retail or cost.
- [ ] Known and unknown loss are separated.
- [ ] Every attributed cause cites evidence and a confidence level.
- [ ] An "unexplained" line exists and is not forced to zero.
- [ ] Actions have owners, dates and measures.

## Anti-patterns
- **Do not attribute unexplained loss to theft by default.**
- **Do not name or imply individual staff.**
- **Do not mix cost and retail values** in one table.
- **Do not list twenty actions.** Pick the few that match the largest causes.
- **Do not report a rate without the sales figure behind it.**

## Example triggers
- "Shrink went from 1.4 to 2.1 percent. Write the report."
- "Break this variance file down by department and cause."
- "Which lines are costing us the most?"

Source: adapted from mohitagw15856/pm-claude-skills (MIT), pm-retail-shopfloor,
retrieved as text 2026-12-12; perishables/FCFA notes added.
