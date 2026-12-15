# Chapter 1: Measurement Foundations and Honest Reading

## Purpose
How to turn a business question into a number that can be trusted, and how to read it without fooling yourself. Everything later (platform setup, tags, attribution, reports) assumes these habits. Platform limits, delays and thresholds mentioned here are dated snapshots (2026-12-04): re-check the current documentation.

## 1.1 Start from a decision, not from the tool

**Principle.** A precise business question is worth more than many reports. A bare figure is a data point; an insight is an explanation of behaviour that points to an action.

**How it works.** Write the question first (which channels bring buyers, what do they do next, which important actions do they complete), then choose the metric, the dimension and the report that answer it. Each answer is recorded with its period and filters. Define measurement top down: business goal, then the KPI, then the metrics that feed it, then the dimensions that split it. A metric is any countable figure; it becomes a KPI only when it measures progress toward a stated goal. A dimension is worth tracking only if it could lead to a decision.

**Moves.**
- Before looking at data, decide which number would change your opinion, and check it afterwards.
- Work through a fixed sequence: question, metric and dimension, comparison, hypothesis about the cause, action, check afterwards.
- Write an insight as "customers who do X behave like Y, so we should do Z".
- Before writing a custom pipeline, list the questions and check what the platform already reports; build only for the gap, and note which events are missing because nothing collects them.
- Write a short measurement document before touching tags: for each KPI, the event or metric, its definition, its source, its owner.

**Evidence.** general (analytics practice); one practitioner testimony on built-in report coverage.

**Trade-off.** A strict question narrows what you look at and can hide a surprise; keep a light monitoring pass (see 1.2) next to the question-driven analysis.

**Does not hold when.** The data is new and nobody yet knows what to ask; then a short exploratory pass is legitimate, but its findings stay hypotheses.

## 1.2 A number needs a comparison, a denominator and a date

**Principle.** A single reading says nothing. Every figure needs a comparison, a stated denominator, a period and an origin.

**How it works.** The same data tells different stories depending on the denominator (users versus sessions, delivered versus sent, enrolled versus started). Comparisons are valid only when periods are comparable: seasonal products mislead on month-on-month, so the same period of the previous year and a longer window are the safer reference. A figure without a date and a source is recorded as unverified instead of being used. Where counting by month of occurrence and counting by publication date are both defensible, the choice is a convention to agree with the reader and then keep.

**Moves.**
- State the denominator beside every rate; pick users for "how many customers convert" and sessions for "how well a visit converts".
- Report email-style rates on delivered messages after removing permanent bounces, and split by mailbox provider.
- For completion and activation rates, declare the denominator and the time window and measure by cohort.
- Put the period method at the top of each report and keep it constant.
- Keep a note per figure: source, date, who attributed it.
- Compare a test period with an equivalent earlier period so seasonality is not mistaken for an effect.
- Keep organic and paid results in separate sections: their definitions do not match.

**Evidence.** general; practitioner (denominator on delivered messages, period convention).

**Trade-off.** Declaring every definition makes reports longer; a short definitions block at the top costs less than a debate later.

**Does not hold when.** A year of history does not exist yet; then compare with the nearest equivalent period and say so.

## 1.3 Missing is not zero; estimates are labelled

**Principle.** A metric that a platform does not return is missing, not zero, and many platform figures are estimates.

**How it works.** A platform may return nothing when a metric is below a privacy or volume threshold, unavailable for the account, or not yet processed. Platform statements describe delays of up to about two days for some insight data, a limited look-back period for account data, and timestamps in a fixed time zone; these limits change. Large explorations can be sampled and search reports return a representative sample with row limits rather than a full inventory. Metric names and definitions also change, so a metric in an old template may no longer exist.

**Moves.**
- Before analysing, have the analyst (person or assistant) list three things: metrics available, metrics unavailable under thresholds, metrics that are estimates. Write the report with available figures only.
- Store empty results as empty and show "not available" (with the reason when known), never 0.
- Write "about" next to estimated figures; choose one engagement formula, state it, and use it identically every period.
- Read account metrics one account at a time; check current metric lists before reusing a template.
- Do not decide on the most recent days; data from the last day or two can still change.
- Aggregate sampled or row-limited data by query, page, country, device or date before interpreting it.

**Evidence.** platform-statement (availability thresholds, delays, retention of account data, row limits); general.

**Trade-off.** Labelling gaps makes dashboards look less finished; it prevents false zeros that trigger wrong decisions.

**Does not hold when.** Never: even a confirmed zero is recorded as a value only after the source says the metric was collected.

## 1.4 Ratios, averages and small samples

**Principle.** A ratio across groups is built from summed values, an average that one outlier can distort is replaced by the median, and a small sample does not support small conclusions.

**How it works.** Margin is total profit over total sales, not the mean of row-level margins; a group-by shows which segment drives the total and the product mix explains why a total can grow while a ratio does not. One viral post pulls a mean up, so engagement is compared by median within groups of the same format. Differences of a point or two in a rate need enough observations; the minimum depends on the effect you expect. A segment with few sessions cannot justify a code change.

**Moves.**
- Before grouping, check size, column types and the count of missing values; confirm numeric columns are numeric and totals add up. Placeholders can hide missing values.
- Sum numerator and denominator per group, then divide.
- Use the median for engagement per format or pillar; compare formats and posting times only with adequate samples.
- Compare against your own history before external benchmarks; change one thing at a time.
- Do not alert on small volumes: wait for enough observations or report the uncertainty.

**Evidence.** primary-source (dataset checks); general (statistics practice).

**Trade-off.** Waiting for volume slows reaction; acting early on noise costs more.

**Does not hold when.** The metric is a count of rare but costly events (errors, complaints); there a single occurrence can justify action.

## 1.5 Describing is not explaining

**Principle.** Data, and an assistant working on it, can describe what changed; the cause stays a hypothesis until a comparison or a controlled change supports it.

**How it works.** Correlation is not cause: a behaviour shared by high-value customers may reflect their motivation. Funnel stages have typical diagnoses (low delivery points to a list or technical setup, few replies to targeting or the first line, few positive replies to offer strength, missed meetings to reminders), but these are common patterns to verify, not proof. Classic mistakes: confirming a belief you already hold, relying on one source, confusing correlation with cause.

**Moves.**
- Label every cause as a hypothesis, then test it with a comparison or a controlled change.
- Read a funnel stage by stage and find the worst stage against your own reference.
- Treat figures from another account as indicative: public data is incomplete.
- Inventory sources (analytics, tickets, customer records, reviews) and check they agree before testing; use numbers for how much, and recordings, surveys, tickets and interviews for why.

**Evidence.** general; practitioner (one discussion on ad fatigue).

**Trade-off.** Hypothesis labels slow the narrative; they keep a team from building a plan on a story.

**Does not hold when.** A controlled test already exists; then the test result replaces the hypothesis.

## 1.6 Choose outcome KPIs over convenient ones

**Principle.** KPIs should reflect real outcomes; metrics that privacy features or definitions make unreliable are demoted.

**How it works.** For messaging, delivery, clicks, replies, unsubscribes and complaints reflect outcomes; open rates are less reliable because mail clients can load images automatically. A campaign report is useful when it ends with a decision: what changes, what stays, which test runs next, with which single variable and minimum sample.

**Moves.**
- Pick the outcome metric that matches the decision (for example positive replies per delivered message), not total activity.
- Compare each day with a baseline from similar days and flag only anomalies.
- Close each report with the next test.

**Evidence.** general (open-rate reliability not checked against a specific source).

**Trade-off.** Outcome metrics arrive later and with fewer events than activity metrics.

**Does not hold when.** The outcome cannot be observed at all (offline sale, spoken referral); use the proxy in chapter 4 or chapter 6 and name it as a proxy.

## Checklist
1. Question and decision written first.
2. Denominator, period, comparison stated.
3. Missing, estimated and available metrics listed.
4. Ratios built from sums; median where outliers exist.
5. Causes labelled as hypotheses.
6. Report ends with a decision and the next test.

## Common mistakes
- Showing a missing value as 0.
- Averaging row-level ratios.
- Comparing a seasonal month with the previous month only.
- Reading a gap between two tools as one tool being wrong.

## Handoffs
- Platform event model and reports: chapter 2. Tags and data layer: chapter 3.
- Experimental design and measurement error: `scientific-thinking`.
- Charts and dashboards: chapter 13.
