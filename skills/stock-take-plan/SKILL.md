---
name: stock-take-plan
description: 'Plan and reconcile a shop stock take: count method, zones and teams, cut-off for deliveries and sales, count sheets, recount rules, and the variance report afterwards. Use when asked to plan a stock take, organise a stock count, reconcile count against the system, or why a stock count is off. Not for setting reorder points or safety stock (use inventory-planner / retail-replenishment).'
---

# Stock Take Plan

## When to use this skill
- Planning a full or cycle stock count for a shop, bakery, fabric store or stockroom.
- Reconciling counted quantities against a till, spreadsheet or paper record.
- Explaining why a count is off and which variances to investigate first.

## When NOT to use this skill
- Setting reorder points, safety stock or order quantities: use inventory-planner or retail-replenishment.
- Writing the loss-cause report after variances are known: use shrink-report.

A stock take goes wrong before anyone counts: deliveries arrive mid-count, the
stockroom is not tidied, two people count the same bay, and the result cannot be
trusted. Plan the count so the number means something, then turn variances into
a short list of causes to investigate.

## What this produces
- A count plan: full or cycle count, date, zones, teams, timings.
- A pre-count checklist and a cut-off rule for deliveries, transfers and sales.
- Count sheets by zone, with blind-count columns.
- Recount thresholds and who signs off.
- A variance summary by value and by cause, once counts are supplied.

## Required inputs
Ask for these if not provided:
- Type of shop, floor and stockroom layout, approximate number of lines.
- Full count or cycle count, and the reason (period end, audit, shrink concern).
- Date and time available, and whether the shop trades during the count.
- People available and their experience.
- How stock is recorded: till system, spreadsheet, paper, WhatsApp order book.
- High-value, high-theft or hard-to-count lines (e.g. watches, fabric rolls by metre).
- After the count: system quantity and counted quantity per line, with unit cost in FCFA.

## Framework
1. **Tidy before you count.** Face up shelves, consolidate part cases, label
   unlabelled stock, clear returns and damages into a marked area.
2. **Freeze movement.** Set a cut-off time. Deliveries after it are held
   unopened and labelled "after count". Sales during the count, including
   Mobile Money sales, are logged separately with time and reference.
3. **Zone the shop.** Each bay, fixture and stockroom shelf belongs to one
   zone with one owner. Mark zones as counted.
4. **Count blind.** Counters do not see the system quantity. Count in pairs:
   one counts, one records.
5. **Recount by rule.** Recount any line whose variance exceeds a set value
   or percentage, using a different person.
6. **Investigate before adjusting.** Check for unbooked deliveries,
   mis-scanned or unrecorded sales, wrong unit of measure (piece vs pack vs
   metre), stock in the wrong location and unrecorded damages or waste —
   critical for perishables such as bakery stock.
7. **Report variance by value**, not line count, and group by likely cause.

## Output format
### Stock take plan: shop, date
**Method:** full / cycle, shop closed / trading. **Cut-off:** time.

| Zone | Area | Counter and recorder | Start | Finish |
|---|---|---|---|---|

**Before the count**
- [ ] Shelves faced and part cases consolidated
- [ ] Returns, damages, waste and reserved stock separated and labelled
- [ ] Deliveries after cut-off held aside
- [ ] Count sheets printed, pens, labels, zone markers

**Count sheet (per zone)**

| Location | Product code | Description | Unit | Count 1 | Count 2 | Counter |
|---|---|---|---|---|---|---|

**Recount rule:** recount if variance exceeds the agreed value in FCFA or
percent, by a different counter. Sign-off: named role.

**Variance summary (after the count)**

| Product | System | Counted | Variance units | Variance value FCFA | Likely cause | Action |
|---|---|---|---|---|---|---|

**Totals:** stock value counted, net variance, gross variance, as a share of sales.

**Assumptions and gaps**
- Assumed thresholds or layout.
- Data needed to complete the variance summary.

## Quality checks
- [ ] Every area of the shop and stockroom sits in exactly one zone.
- [ ] A cut-off time and a rule for post-cut-off deliveries are stated.
- [ ] Counts are blind and done in pairs.
- [ ] Recount thresholds are set before counting starts.
- [ ] Variance is reported by value with gross and net shown.

## Anti-patterns
- **Do not give counters the system quantity.**
- **Do not adjust the system before investigating large variances.**
- **Do not report only net variance.** Overs hide unders.
- **Do not count while deliveries are being put away.**
- **Do not blame theft first.** Process errors are usually the larger share.

## Example triggers
- "Plan Sunday's stock take for a convenience store with four staff."
- "Make count sheets for the stockroom and the shop floor."
- "Here is system versus counted. What should I look into?"

Source: adapted from mohitagw15856/pm-claude-skills (MIT), pm-retail-shopfloor,
retrieved as text 2026-12-12; FCFA/perishables notes added for local retail.
