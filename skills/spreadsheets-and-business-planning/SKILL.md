---
name: spreadsheets-and-business-planning
description: "Evergreen practice of working with spreadsheets and planning a small business in them: clean data tables, dates and blanks, formula and lookup pitfalls, calculating in a sheet versus code or AI, files written by scripts, charts, formatting, print and report layout; budgets, forecasts, seasonality, scenarios and variance; cost behaviour, break-even and cash; margins, churn, lifetime value and acquisition cost; weighted pipelines, channel trackers, content sheets and monthly dashboards; importing and cleaning data, pivots, advanced lookups; business plans and liquidity ratios; runway, raise sizing and valuation ranges. Use when the user builds, audits or hands over a workbook, plans a budget, forecast or business plan, models unit economics, or asks which numbers a small business or agency should track. Definitions vary, so state yours. Management arithmetic, not accounting, tax or financial advice; accounting and tax rules are handed off."
allowed-tools: Read
argument-hint: [workbook problem, budget or forecast question, metric, or chapter number]
---

# Spreadsheets and Business Planning
**Chapters**: 11 written | **Corpus**: practitioner and platform notes on spreadsheet craft, budgeting and small-business metrics | **Snapshot**: 2026-12-04

## Role and Boundaries

This skill **structures how numbers are stored, calculated, checked, charted and planned in a sheet**, and says what to verify before a figure is quoted. The user owns the data, the assumptions and the decision.

| This skill decides | This skill hands off |
|---|---|
| Table structure, formula pitfalls, sheet versus code, report layout, budget and forecast structure, break-even and cash arithmetic, metric definitions | Macro and financial reasoning -> `economics-finance`; personal savings, taxes and products in Italy -> `personal-finance-italy`; investing -> `investing-and-financial-history` |
| Which indicators a small business or agency tracks | Pricing, quoting and negotiation -> `pricing-and-sales-negotiation`; agency operations -> `small-agency-operations`; freelance admin -> `freelance-designer-ops` |
| Charts for a message and how to build them | Visual style of charts and dashboards -> `dataviz` skill if available, `graphic-designer`; slides -> `presentation-design` |
| When code or AI helps with figures | Scripts and architecture -> `coding-with-agents`, `software-engineering-practice`; statistics -> `scientific-thinking` |
| Funnel and growth inputs to a model | Conversion and paid growth -> `conversion-and-paid-growth`; client acquisition -> `client-acquisition-and-service-offers` |

**Stay in lane.** This skill gives no accounting, tax, audit, legal or investment advice. Statutory reporting, VAT, payroll and bookkeeping rules are Italian and EU rules to verify with a qualified professional against the current text (snapshot 2026-12-04). Figures in examples are invented or orientation only: compute your own from your own history.

## Evidence labels
- **primary-source**: documented by the maker of the tool or library, or a formal definition.
- **platform-statement**: stated in a platform's own documentation at the snapshot; availability and limits change.
- **vendor-benchmark** and **practitioner**: opinion or one source; orientation, not target.
- **general**: standard practice with no specific source.

## How to Use This Skill

Diagnose first: what is the file for, who edits it next, what version does the receiver use, and what happens if a number is wrong. Then reconcile before presenting.

| Task | Start with | Then |
|---|---|---|
| A table that will be summarised or imported | [ch01](chapters/ch01-data-foundations-in-a-sheet.md) | ch02 |
| A formula returns a wrong or odd value | [ch02](chapters/ch02-formulas-references-and-lookups.md) | ch01 |
| Using code or AI for figures, files written by scripts | [ch03](chapters/ch03-code-ai-and-spreadsheets.md) | ch02, ch04 |
| Charts, formatting, print, handing over a report | [ch04](chapters/ch04-charts-formatting-and-reports.md) | ch01 |
| Budget, forecast, seasonality, scenarios, variance | [ch05](chapters/ch05-budgets-forecasts-and-variance.md) | ch06 |
| Break-even, cost types, cash and liquidity | [ch06](chapters/ch06-costs-break-even-and-cash.md) | ch05 |
| Margins, churn, LTV, CAC, payback | [ch07](chapters/ch07-margins-and-unit-economics.md) | ch06 |
| Channel tracker, pipeline, lead or content sheet, dashboard | [ch08](chapters/ch08-trackers-pipelines-and-operating-dashboards.md) | ch07 |
| Importing files, cleaning, merging, pivots, shared filters, advanced lookups, dynamic arrays | [ch09](chapters/ch09-import-transform-data-model-and-pivots.md) | ch01, ch02 |
| Business plan, multi-year projection, rolling forecast, cash forecast, current and quick ratio | [ch10](chapters/ch10-business-plans-projections-and-liquidity.md) | ch05, ch06 |
| Runway, raise sizing, valuation range, funding-source comparison, financing cost | [ch11](chapters/ch11-runway-raise-sizing-and-valuation-ranges.md) | ch10, ch06 |
| Quick rules and checks | [cheatsheet](cheatsheet.md) | glossary |

## Core Principles

1. **State the definition.** Every metric and every unit gets its definition in the sheet.
2. **Raw data apart from results.** One clean table; totals and charts outside it.
3. **Reconcile before you present.** Check totals against an independent count.
4. **Inputs in one place.** Each assumption in one cell, everything else refers to it.
5. **Blank is not zero; text is not a number.**
6. **Calculate with formulas or code, never from the memory of a language model.**
7. **Keep the budget, revise the forecast.**
8. **Profit is not cash.**
9. **Round only for presentation.**
10. **Test on the receiver's version and print preview.**

## Chapter Index

| # | Chapter | Covers |
|---|---|---|
| 01 | [Data Foundations in a Sheet](chapters/ch01-data-foundations-in-a-sheet.md) | Clean tables, dates, blanks and zeros, text keys, rounding, validation, financial table context |
| 02 | [Formulas, References and Lookups](chapters/ch02-formulas-references-and-lookups.md) | Reference types, conditional counts and sums, IF logic, vertical lookup, ratios, language and versions |
| 03 | [Code, AI and Spreadsheets](chapters/ch03-code-ai-and-spreadsheets.md) | Model is not a calculator, sheet versus code, script-written files, idempotent writes, in-sheet code, three-way match |
| 04 | [Charts, Formatting and Reports](chapters/ch04-charts-formatting-and-reports.md) | Summary build, chart choice, pie rules, styles, templates, protection, print |
| 05 | [Budgets, Forecasts and Variance](chapters/ch05-budgets-forecasts-and-variance.md) | Budget jobs, build sequence, drivers, seasonality, scenarios, variance, monthly review |
| 06 | [Costs, Break-even and Cash](chapters/ch06-costs-break-even-and-cash.md) | Cost behaviour, break-even, profit versus cash, trapped cash |
| 07 | [Margins and Unit Economics](chapters/ch07-margins-and-unit-economics.md) | Gross and contribution margin, recurring revenue, churn, LTV, CAC, payback, delivery margin |
| 08 | [Trackers, Pipelines and Operating Dashboards](chapters/ch08-trackers-pipelines-and-operating-dashboards.md) | Channel tracker, dashboard choice, weighted pipeline, lead and content sheets, monthly dashboard |
| 09 | [Importing, Transforming, Relating Data, Pivots and Advanced Lookups](chapters/ch09-import-transform-data-model-and-pivots.md) | Source tables, delimited imports and locale, recorded steps, append and merge checks, dirty text, data model and star layout, pivots and shared filters, advanced lookups, dynamic arrays, test data |
| 10 | [Business Plans, Multi-year Projections and Liquidity](chapters/ch10-business-plans-projections-and-liquidity.md) | Plan questions, horizon, start-up costs, driver revenue and range, break-even, staff steps, workbook design, rolling forecast, business case and earned value, cash forecast, current and quick ratio |
| 11 | [Runway, Raise Sizing and Valuation Ranges](chapters/ch11-runway-raise-sizing-and-valuation-ranges.md) | Runway test, no-new-money plan, raise target, share ceded, scorecard and factor ranges, quantitative methods, funding-source fit, effective cost of revenue-based financing |

Sections added to earlier chapters: 10.14 (balance sheet identity check), 1.8 (text to numbers and dates), 2.7 to 2.9 (flat conditions, error wrappers, inherited workbooks), 3.9 (tool by hours saved), 4.8 (conditional rules and number formats), 5.10 (rolling forecast), 6.5 (weekly cash view), 7.7 (break-even cost per order), 8.7 and 8.8 (funnel back-calculation, editorial calendar).

## Topic Index

- **Dates, blanks, rounding**: ch01. **Lookups, conditional sums**: ch02. **Idempotent writes, code in a cell**: ch03.
- **Pie, stacked, line, rebasing**: ch04 (4.2, 4.3). **Protection and print**: ch04 (4.7).
- **Seasonal index**: ch05 (5.5). **Variance**: ch05 (5.8). **Break-even**: ch06 (6.2). **Cash**: ch06 (6.3).
- **LTV, CAC, churn**: ch07 (7.2, 7.3). **Pipeline**: ch08 (8.3).
- **Import, locale, merge, pivots, filters**: ch09 (9.2 to 9.8). **Index-match, modern lookup, dynamic arrays**: ch09 (9.10, 9.12). **Business plan, start-up costs, rolling forecast**: ch10 (10.1 to 10.9). **Cash forecast, current and quick ratio**: ch10 (10.12, 10.13), ch06 (6.5). **Balance identity check**: ch10 (10.14). **Runway, raise size, valuation range, financing cost**: ch11. Equity instruments and dilution: `business-law-basics-italy` ch13.

## Related Skills

- `economics-finance`, `personal-finance-italy`, `investing-and-financial-history`: finance concepts and Italian personal finance.
- `pricing-and-sales-negotiation`, `small-agency-operations`, `freelance-designer-ops`, `client-acquisition-and-service-offers`, `conversion-and-paid-growth`: running and selling the business whose numbers these sheets track.
- `presentation-design`, `graphic-designer`: presenting figures.
- `coding-with-agents`, `software-engineering-practice`, `scientific-thinking`: scripts, architecture and reasoning about data.

## Scope & Limits

Built from practitioner and platform notes. Platform behaviour (function availability, limits, in-sheet code, library behaviour) is a dated snapshot, and tiers and versions change: verify before promising anything to a client. Examples use invented numbers. Metric definitions differ between sources, and thresholds quoted for one business model do not transfer to another. Accounting, tax and reporting obligations are outside scope: verify the current text with a qualified professional.
