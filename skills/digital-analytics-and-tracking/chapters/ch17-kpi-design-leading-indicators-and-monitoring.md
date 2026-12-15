# Chapter 17: KPI Design, Leading Indicators and Monitoring

## Purpose
How to choose a few indicators that deserve the name KPI, how to tell numbers that guide action from numbers that only flatter, and how to separate a light regular check from a real analysis. The first definitions (metric, KPI, dimension, top-down order) are in 1.1; governance of targets and owners is in 14.3. This chapter adds the tests and the traps. Thresholds and cadences are suggestions to set from your own baseline (snapshot 2026-12-04).

## 17.1 Tests for a KPI, and what to do with dimensions

**Principle.** A metric becomes a KPI only when it measures progress toward a stated goal, can be influenced by your work, and is backed by reliable data.

**How it works.** Sessions alone are a metric; sessions tied to a goal of growing visits are a KPI. Check the candidate against five properties (specific, measurable, achievable, relevant, time-bound) and decide whether it is leading (an early sign) or lagging (a result). Common failure modes: measuring only what is easy, indicators that can be manipulated, and poor data. Younger businesses tend to tie KPIs to growth and adoption and established ones to profitability; this split is vendor guidance, not a finding. A dimension answers "of what kind, from where, when": it is worth tracking only if you can write the decision question it serves (for example "which campaigns bring sign-ups?"). A recurring "(not set)" or empty value in a dimension is usually a sign of incomplete tracking, not of a real segment.

**Moves.**
- For each candidate KPI write: the goal it serves, the event or metric that computes it, the dimensions that split it (three columns, filled before tagging, see 1.1).
- Drop any metric whose movement would not change a decision, even if it is easy to collect.
- Keep the number of KPIs low; do not chase metrics that do not feed a KPI (likes that do not improve retention).

**Evidence.** general (the five properties and leading versus lagging are standard management concepts); vendor-benchmark (growth versus profitability split).

**Trade-off.** A short KPI list leaves some behaviour unwatched; it keeps attention on what moves the goal.

**Does not hold when.** The activity is exploratory and the goal is not yet known; label it exploration and do not report its figures as KPIs (13.5).

## 17.2 A north star metric and its inputs

**Principle.** One north star metric captures the value a product delivers to customers; a few input metrics the team can actually move sit beneath it.

**How it works.** A good north star is tied to customer value, reflects the strategy, leads rather than lags revenue, and is usually one per product. Three to five input metrics surround it and are read through breadth (how many use it), depth (how much), frequency (how often) and efficiency of use. An example of a leading input: the share of new trial accounts with several active users in the first week. The metric is reviewed whenever the strategy changes, because it encodes the strategy.

**Moves.**
- Draw the metric tree (north star at the top, inputs below) so that a move at the top is read down to the input that changed (11.4).
- Assign each input an owner and a review date (14.3).
- Re-check the north star at each strategy review.

**Evidence.** practitioner (north star and input-metric structure).

**Trade-off.** One headline metric focuses the team and can hide quality problems: pair it with a quality measure (17.3).

**Does not hold when.** The business sells one-off services with no repeated use; then use outcome KPIs per project (chapter 19).

## 17.3 Leading indicators, quality pairing and distortion

**Principle.** Revenue is slow and hard for a team to move, so day-to-day targets are leading indicators; each leading indicator is paired with a quality check, because a measure that becomes a target can stop measuring what matters.

**How it works.** Leading indicators (proposals sent, paying customers, cohort retention) are easier to act on and harder to link to results; lagging ones (annual revenue) are the result. When targets turn into bonuses, people optimise the count, not the outcome. A composite of adoption, breadth and depth keeps a few heavy users from distorting the picture. Key results should be leading and measured often enough to correct course within the cycle; a measure visible only once a year leaves no room to adjust. KPIs track continuous health (for example monthly active users); OKRs push a defined change within a period such as one quarter.

**Moves.**
- Next to each count, add a quality measure (conversion of proposals to deals, satisfaction next to the main metric, retention by cohort in early stages).
- Choose key results that can be read weekly or monthly; use KPIs for ongoing health and OKRs for one change in the cycle.
- Review whether the leading indicator still predicts the lagging one.

**Evidence.** general (leading and lagging); practitioner (pairing with quality, composite); platform-statement (KPI versus OKR distinction as described in a planning guide).

**Trade-off.** Paired measures double the reporting load and prevent gaming.

**Does not hold when.** The lagging result is visible fast enough to steer directly (a daily sales count in a shop).

## 17.4 Vanity and actionable metrics

**Principle.** A vanity metric looks good but does not suggest what to do; an actionable metric leads to a decision. The same number can be vanity in one business and actionable in another.

**How it works.** Ask whether a change in the number would change a decision. Total site visits and raw page views are typical vanity figures; so is a daily-active count inflated by a one-off spike that does not return. Actionable measures are per customer or per cohort, tied to outcomes (payments rather than clicks, sign-ups, demo requests, purchases) and testable. Growth can hide losses: a headline growth number is risky as a key result if acquiring each user costs more than the user brings in.

**Moves.**
- Decide before launch what to track, and test readiness this way: after one week of data, can you answer "what did we learn?"
- Pair any growth number with cost and value per unit before it becomes a target.
- A simple landing page with tracking and a booking call measures interest before polished assets exist.

**Evidence.** general (lean-product practice); practitioner.

**Risk and safe alternative.** Setting a headline growth number as a key result without unit economics: pair it with cost and value per unit first (8.6, 11.11).

**Does not hold when.** An awareness goal is the stated objective; reach is then the legitimate measure, read with its definition (9.4).

## 17.5 Monitoring is not analysis

**Principle.** Monitoring is a regular light check for breakage; analysis is a deeper look that starts from a question. Different rhythms, different outputs.

**How it works.** A monitoring dashboard has five or six indicators tied to goals, with a named person who checks it and when. Quick checks run daily or weekly; deep analysis runs monthly or quarterly. Thresholds fixed in advance trigger an analysis; numbers are paired with qualitative tools (heatmaps, recordings, surveys) to understand why (12.6). Included in every monitoring routine: a check that tracking still fires, because bots, deleted cookies and consent choices distort counts and a silent tag failure looks like a real drop (18.6).

**Moves.**
- Write who checks which indicator at which rhythm, and what threshold opens an analysis.
- Start an analysis from a question, a comparison and a hypothesis (1.1), not from the dashboard.
- Remove indicators that nobody used after a month.

**Evidence.** vendor-benchmark (cadences are a guide's suggestion; thresholds belong to each team); general.

**Trade-off.** A thin monitoring set can miss a slow change; the monthly deep look covers it.

**Does not hold when.** A launch or promotion is running; daily monitoring of the specific funnel steps is then justified (14.5).

## 17.6 A number needs a question, a threshold and an action

**Principle.** Every number taken into a meeting needs a question it answers, a threshold that matters and an action it triggers; a number with none of the three leaves the report.

**How it works.** Link numbers to decisions: if conversion drops between quote and close, review the offer or the follow-up; if cycle time lengthens for one segment, review qualification; if one source brings many leads but few deals, move budget. A KPI with no linked decision is decoration. Thresholds come from your own baseline, not from external averages.

**Moves.**
- For each reported indicator keep a line: question, threshold, action, owner.
- Review the line after a month and delete unused indicators (14.3).

**Evidence.** general (practical decision rule).

**Does not hold when.** The report is an archive for the record; keep it separate from the decision report.

## Checklist
1. Each KPI serves a written goal, is influenceable, has reliable data, and is leading or lagging by label.
2. Each dimension has a decision question.
3. North star plus three to five inputs, one owner each.
4. Every leading indicator has a quality pair.
5. Vanity test: would a change alter a decision?
6. Monitoring and analysis have separate rhythms and thresholds.
7. Every number has a question, a threshold and an action.

## Handoffs
- Definitions and governance of store KPIs: chapter 14. Foundations: chapter 1. Cohorts and curves: chapter 11, chapter 18.
- Goal setting and strategy: `marketing-mba`. Experiments: chapter 12.
