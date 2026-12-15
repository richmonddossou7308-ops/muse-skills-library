# Chapter 13: Reporting, Dashboards and Assistant-Assisted Analysis

## Purpose
How to build a recurring report, prepare data for an AI assistant, and choose tools, so that numbers come from sources, commentary is clearly commentary, and a person is accountable. Foundations are in chapter 1; this chapter holds the production habits.

## 13.1 Numbers from the source, commentary from the assistant

**Principle.** In a recurring report the numbers come from the data source; the assistant writes only the commentary; a named person checks the key figures at source before anything is sent.

**How it works.** Raw observations live in one table and commentary elsewhere; every figure carries date and source; a change calculation belongs to a formula, not to the model. The assistant reads figures, compares with the previous period and drafts a few sentences, with no conclusions the numbers do not support. Data pulled into a generated page or dashboard is sampled against the source before it is trusted.

**Moves.**
- Recalculate a few KPIs from the source each period; when they differ, compare definitions first, as that is usually the cause.
- Sample entries from the dashboard and compare each with the original; check permissions of each connected tool first; larger datasets need a systematic check.
- Put the last-update date and source beside every comment.

**Evidence.** general.

**Trade-off.** The human check costs minutes and is the control that matters.

**Does not hold when.** The report is internal and disposable; a lighter check is acceptable, but still unsent figures stay unverified.

## 13.2 Preparing data for an assistant

**Principle.** Analysis by an assistant is reliable only when the data is structured and the question precise.

**How it works.** One header row, one record per row, one table per sheet, no blank rows. State the period, the target metric (for example acceptable cost per acquisition or return on ad spend), the margins, what the assistant must not suggest, and the output format. Supported file formats depend on model, plan and workspace. An assistant describes the data you give it and flags changes; it does not establish cause (1.5). Dataset checks before analysis: 1.4.

**Evidence.** platform-statement (help document describing preparation steps).

**Does not hold when.** The data lives behind a connector: then check the connector's permissions and read-only scope.

## 13.3 Charts and standard reports

**Principle.** Show trends with lines and comparisons with bars, with an honest scale and readable labels; build a recurring report once and reuse it.

**Moves.**
- Start bar axes at zero; label values directly where possible.
- Save the report as a view or template so the same dimensions, metrics and date range apply each period; note any change to filters or definitions.
- Let a report end with a written decision (1.6).

**Evidence.** general; practitioner (standardisation).

## 13.4 Tools by question

**Principle.** Choose tools by the question to answer, not the other way round, and by event volume, tracked users, data retention and who will run the analysis, not by list price.

**How it works.** Start with tools already available (a spreadsheet or SQL on order data, product analytics for in-product behaviour, a CRM or email tool to act on segments, a warehouse with scripting for predictive models), and add one only when a precise question goes unanswered. Growth questions should be answerable without asking a technician each time: event-level tracking, shared definitions, self-serve dashboards, and one identity across site, product, billing and consent planning (the identity, billing and consent items are the writer's additions to a vendor list).

**Moves.**
- Before choosing, define the key events (a short list), estimate their monthly volume and test three real business questions in each candidate.
- Plan setup effort and technical skills, which all tools require; check current prices and limits on official sites.

**Evidence.** general; practitioner (one testimony); vendor-benchmark (requirements listed by a vendor that sells such a product).

**Trade-off.** A cheap tool with badly named events becomes expensive later.

## 13.5 Dashboards built around a decision

**Principle.** A dashboard or reporting view is built around one decision (scale, keep, switch off), not around what the menu offers; basic metrics say how much, custom metrics say what is happening.

**How it works.** Start from the standard view, remove the columns you do not use and keep what decides (name, results, cost per result, amount spent, purchases); a column that changes no decision does not belong. Insights are for deciding: choose one question before opening a report, make one change, wait enough conversion time, compare with the same period before (7.6). Custom formulas and columns: base metrics and hand-check in 8.8. For client dashboards a reporting tool may lack features and an export to a dedicated tool may be needed; business metrics such as ROAS and margin are still compared with the source of truth outside the platform. Social dashboard layout: 9.9.

**Moves.**
- Note any change of filters, definitions or formulas beside the view (2.7).
- Write the decision the view supports in its title or note.

**Evidence.** general; practitioner (tool-specific formula rules; re-check).

**Does not hold when.** The report is exploratory and no decision is yet defined; label it as exploration.

## 13.6 Review rhythms and keeping history

**Principle.** Reporting runs on three rhythms (a quick daily check for spikes and drops, a weekly review, a monthly report), and the key numbers are kept outside the platform.

**How it works.** Native dashboards often keep only a limited history, so export key numbers regularly; the length of history is dated and varies (check current settings). Review best and worst performing content to see what to repeat and what to drop: tag each post by pillar and format, compare per tag, update the strategy on the difference (9.11). Check a campaign at one day and seven days, change one variable at a time, judge after the test period (12.4). Review on a date fixed in advance, not the day after release: agree the date with the client several weeks after a launch.

**Evidence.** general; platform-statement (history limits).

**Does not hold when.** The activity is a one-off with no repeat; archive the final figures anyway.

## 13.7 Report anatomy: question first, business first, conclusion in the title

**Principle.** A report starts from a business question, opens with business impact before platform metrics, and gives every chart a title stating the conclusion.

**How it works.** Ask a precise question first (which channel brings the highest average order value, where customers leave the journey, which products sell together), then open the matching report; compare periods of the same length and season, and read absolute values and percentages together. A chart title states what the data shows (for example that reach doubled in a given month) rather than naming the measure. Limit metrics to a few per client (for example revenue, conversion rate, order value, new versus returning customers), define each in writing (14.1) and review on a fixed schedule. Compare against a baseline from your own first months and avoid conclusions from single peaks. Close with a written decision (1.6).

**Moves.**
- One question per page of the report; one decision at the end.
- Put the measure, period and source beside each figure.

**Evidence.** general.

**Does not hold when.** The report is exploratory: label it as such (13.5).

## 13.8 A dashboard in a spreadsheet

**Principle.** A dashboard answers a short list of written questions; a chart that answers none of them is removed.

**How it works.** Put the headline indicators (for example revenue, number of orders, average ticket) at the top, one trend chart and one breakdown chart in the middle, and two or three filters on the side; fewer readable charts beat many. One filter control can drive several pivot tables only when they share the same data source, connected through the report-connections option in the filter's settings; confirm the tables point at the same source first, and note that a web version may support these controls only for local pivots (check the current limits). When an assistant finds patterns in an exported performance table, export one row per post (date, format, hook, theme, impressions, comments, clicks), remove third parties' names, ask for grouping by theme and a top-three versus bottom-three comparison, then recheck the arithmetic and test the hypotheses; with small samples a pattern can be chance (13.1, 13.2).

**Moves.**
- Write the questions the dashboard answers at its top; delete any chart without one.
- Check the shared source of linked tables before relying on one filter.

**Evidence.** general; platform-statement (shared source requirement; limits depend on version).

**Does not hold when.** Data comes from a live connector with its own filters; follow the connector's rules (13.5).

## 13.9 Assistant analysis of exports: client data, reach and usage

**Principle.** An assistant turns exported data into charts and comparisons quickly, but its output is checked on a case you already know, the decision stays with the analyst, and every output needs a user and a decision.

**How it works.** Export as CSV, load it into an analysis tool and ask for specific charts, giving context such as acceptable cost per acquisition and margins. What matters in a tool that reaches several channels is how it gets at the data more than the underlying model: test it on a period already reported and compare its answers with figures you have, because wrong or incomplete data reduces accuracy. Start from recurring questions (return on spend, spending pace). Before judging a drop in conversions, compare ad, analytics and back-end data for tracking problems. Ranking claims from a vendor that places its own product first are self-interested. Uploaded client files may not be deletable, so ask permission before uploading. Every analytic output needs a user, a decision it informs and a usage measure: practitioners report that dashboards requested but never opened are a recurring waste; track who opens each one, merge or remove the unused, and pair pull dashboards with scheduled reports or alerts where a decision needs a push (one view from practitioner discussions, not a measured study).

**Moves.**
- Check inputs and outputs against a known case before trusting a new tool.
- Record the permission to upload; strip personal data and third parties' names.
- Review dashboard opens quarterly.

**Evidence.** practitioner (checks, unused dashboards); vendor-benchmark (tool ranking, self-interested).

**Does not hold when.** The data never leaves the analyst's own environment; the permission step is then internal.

Regulated topic (uploads of client or personal data, Italy/EU, snapshot 2026-12-04): data-protection rules apply to uploads; verify the current text (chapter 5).

## Handoffs
- Foundations: chapter 1. Platform model: chapter 2.
- Choosing what to monitor and what to analyse: chapter 17. Sales-side reports: 19.6.
- Visual design of charts and decks: `presentation-design`, `graphic-designer`.
