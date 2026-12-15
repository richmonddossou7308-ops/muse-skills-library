# Chapter 8: Paid Media Metrics and Unit Economics

## Purpose
How to read advertising metrics as a chain tied to the funnel stage and the business result. The chapter covers the small-budget caveat, metric levels, the pre-click and post-click chain, reach and fatigue, video ad metrics, break-even and profit, brand lift and account audits. Store KPI definitions and funnel reading are in chapter 14; ad attention and recall are in 16.5.

## 8.1 Click metrics on small budgets

**Principle.** With small budgets, click metrics such as click-through rate and hook rate are only indicative and must be paired with a later signal.

**How it works.** A curiosity hook can win on clicks and lose on carts. Pair each click metric with a downstream step such as add-to-cart per click or cost per cart, and decide the winner on cost per cart or per purchase.

**Moves.**
- Read click-through and hook rate together with the next step in the funnel.
- Decide the winner on the outcome nearest to the business result that has enough volume.
- Confirm the purchase event itself before reading results (chapter 6).

**Evidence.** practitioner (comments on small per-variant budgets; no verified threshold).

**Trade-off.** Later signals are rarer and slower; early signals are noisy.

**Does not hold when.** Volume is large enough that the outcome metric itself is stable.

**Risk and safe alternative.** Picking a winner on click metrics alone rewards curiosity bait: decide on cost per cart or per purchase.

## 8.2 Three levels of metrics, one definition each

**Principle.** Keep performance metrics at three levels (channel, conversion, business), define each once, and match the metric family to the funnel stage and the decision.

**How it works.** Channel level: spend, impressions, CPM, CTR, CPC. Conversion level: conversions, cost per acquisition, ROAS. Business level: total revenue, blended ratio, cost to acquire a customer, new customers, average order value, margin. Platform metrics (reach, CPM, CTR, CPC, results, cost per result, frequency) explain what moves; business metrics belong to the company's own source of truth. Awareness uses reach and frequency, consideration uses click-through, view rate, engagement and cost per landing-page visit, conversion uses cost per acquisition, ROAS, conversion rate, average order value and, for leads, cost per lead plus lead quality tracked after the lead arrives. Scaling is read at two levels: platform metrics decide what to change inside a campaign, business metrics decide how much to spend (e-commerce: revenue and blended efficiency; lead services: cost per appointment and close rate; call funnels: cost per call held). A KPI answers a decision (scale, keep or cut) and is fixed before launch; the other metrics explain why. A campaign dashboard shows what happened, not why: add the KPI set for the objective and a qualitative check.

**Moves.**
- Choose the family from the objective before planning; set thresholds from your own history, past benchmarks or small test campaigns, not from one external number.
- Read account, campaign, ad set and ad level in that order before changing anything.
- For leads add landing-page views to see who reaches the form; for e-commerce add cart, checkout started and purchases.

**Evidence.** general; platform-statement (metric definitions); practitioner (call funnels, funnel adds). Typical cost ranges quoted by consultants are orders of magnitude only.

**Trade-off.** More metrics explain more and decide nothing.

**Does not hold when.** The business model differs (marketplace, subscription); pick the business metrics for that model.

## 8.3 Reading the chain: pre-click and post-click

**Principle.** Split campaign metrics into pre-click (reach, CPM, CTR, CPC) and post-click (conversion rate, cost per action, order value) to locate the problem.

**How it works.** High CPM with normal CTR points to an expensive auction (crowded audience, peak season); low CTR to creative or offer; good CTR with high cost per acquisition to the landing page, price or tracking. Read impressions and impression share (how often you appear), then CTR (relevance), CPC, conversion rate, cost per conversion and return. When cost per acquisition is high, check whether traffic is missing (lost impression share) or conversion is missing (page, offer, tracking). A high CTR with low conversions points to a gap between promise and landing page. A cheap click is worth little if the person does not reach the page (2.11).

**Moves.**
- Order of diagnosis: data, then traffic, then offer, before targeting or budget (7.6).
- Never read one number alone; judge the set.

**Evidence.** general (common-sense reasoning, not a platform rule); what counts as high or low depends on the account.

**Does not hold when.** The campaign is in its learning phase; wait before reading cost per acquisition.

## 8.4 Reach, frequency and creative fatigue

**Principle.** Awareness metrics are read together: reach (unique people), impressions (opportunities to see), frequency (impressions divided by reach), cost per thousand impressions; the number that matters is reach at a frequency neither too low nor excessive.

**How it works.** Planning measures: GRP is reach times average frequency and CPP is cost per GRP; the GRP convention varies, so state it. Rising impressions with flat reach means the same people see the ad again. Creative fatigue shows as frequency rising while click-through falls on the same ad; falling click-through at stable frequency points to the audience or the auction. Published frequency thresholds conflict across sources (values from about 3 up to about 7 are cited, none backed by a primary source), so the trend is more informative than any absolute number. Hook-rate and hold-rate thresholds circulating online are blog rules.

**Moves.**
- Review reach and frequency weekly; track delivery and frequency first, then click-through and cost per click, then conversions.
- Set your own thresholds from the highest-spend ads of the last 14 to 28 days.
- Judge cost per acquisition against break-even from margin, not a sector benchmark.

**Evidence.** platform-statement (no universal target frequency published); general (definitions). Sources disagree on fatigue thresholds; use the trend.

**Does not hold when.** The campaign is small and frequency is naturally low; judge on outcomes.

## 8.5 Video ad metrics as a diagnostic chain

**Principle.** Video ad metrics answer one question each: does the opening stop the scroll, does attention last, is the next step compelling, does the landing page close.

**How it works.** A weak opening means rework the first seconds; a good opening with weak hold means the body does not keep the promise; good hold with weak click-through means revise the call to action or offer; good click-through with weak conversion means check landing page, checkout and audience. Hook rate (short views divided by impressions), watch percentages and cost per watch event are industry conventions, not official metrics, and tools compute them differently (some divide by impressions); compare cost per watch event only between campaigns using the same duration threshold. Pair early metrics with a downstream signal (8.1). Compare only items with the same objective and billing logic; an early winner can reverse with more data. For awareness use impressions and reach; for consideration views and view rate; for action conversions and value. Metric names are platform labels that have changed.

**Moves.**
- Compare against your own account median, not vendor benchmarks, which disagree.
- Pick three or four well-performing videos, look for what they share, keep conclusions provisional when volume is low.

**Evidence.** practitioner; general; platform-statement (metric names change; re-check).

**Does not hold when.** The platform's video metrics are defined differently from the ones described here; read its definitions first.

## 8.6 Break-even, profit and the campaign statement

**Principle.** Platform ROAS is judged against break-even and against profit, not against a sector figure; the campaign profit statement is the final check on whether ads pay.

**How it works.** Break-even ROAS is one divided by contribution margin, where contribution margin is revenue minus variable costs (product, shipping, payment fees) before advertising; fixed costs are left out; a target ROAS keeping a profit is one divided by (margin minus profit kept), for example 40 percent margin with 10 points kept gives about 3.3 (derived arithmetic, not a platform definition). The campaign profit statement is the income statement for one campaign: revenue net of discounts and returns, cost of goods, shipping and commissions, ad spend, resulting contribution; full acquisition cost also includes tools, salaries, consultants, discounts used to win customers, creative and commissions. A higher average order value (purchase value divided by purchases) raises margin per sale at equal cost per purchase; with few orders one large order moves the average, so compare with your system or use the median, and check tax treatment is the same across events. In prospecting the main metric is cost per new customer, since ROAS counts only what the platform can attribute; monitor CPM, link CTR, cost per content view and per add to cart, frequency and cost per new customer, and make sure the ad set has enough conversions before reading cost per acquisition. Lifetime value and cohort payback: 11.8. Full unit economics and targets: `paid-media-management`.

**Moves.**
- Keep margin in a spreadsheet joined to platform data (6.8).
- Read results against break-even: above it the campaign earns, below it loses.

**Evidence.** general (arithmetic and accounting logic); platform-statement (full-cost list).

**Does not hold when.** Variable costs are unknown; then the break-even is an estimate to be labelled.

## 8.7 Awareness lift and brand measurement

**Principle.** Whether an ad changed what people remember or think needs an experiment: exposed and control groups drawn at random from the same audience and measured by survey.

**How it works.** Brand awareness is also tracked with impressions, reach, view rate and audience growth, not only clicks. Brand-lift studies depend on budget and on platform and account availability.

**Moves.** Compare ad recall and awareness between exposed and control groups and read the difference, not the raw survey score.

**Evidence.** platform-statement.

## 8.8 Auditing an ad account and its custom metrics

**Principle.** An account audit checks structure and volume first, then the concentration of results, then tracking; missing data is marked unavailable, never assumed.

**How it works.** Audit over a window at least as long as the purchase cycle, compared with a comparable earlier period (window lengths from one practitioner guide are starting points); larger budgets justify longer windows. Go level by level, then break down by placement, age or device to find where the result concentrates, not to assign blame. Compare the number of ad groups with weekly conversions per group, check whether a small share of ads produces most results (verify on the account's own data), check for duplicated events, a missing purchase event and missing server-side signals. Output four lists: ads to keep, groups to merge, tests to run, data missing. Audit creatives as well as audiences. A placement report is not a full performance report: a site appearing in it proves neither cost nor human traffic; review it as a list for exclusions, weekly. Averages hide weak parts: a strong channel can mask a weak one, and volume moving from automated into parallel campaigns can reveal overlap (one trade article; its date and one claim are unverified). A custom metric is a formula over metrics the platform already records, so it is only as reliable as its inputs; before building one, list base metrics and check which fields the platform still returns, which windows apply and how far back history goes (platform documents report fields no longer returned from early 2026 and about 13 months of history for unique-count fields; re-check). A custom column is correct only when it reproduces a result computed by hand from three real rows; name it to state numerator and denominator. Examples: link clicks divided by landing-page views shows a slow site before cost per click looks odd; avoid spaces in custom event names and expect division by zero to return an error (tool-specific).

**Moves.**
- Build a reporting view around one decision; remove unused columns.
- Review channel reports weekly, not daily.

**Evidence.** general; practitioner; platform-statement (field changes; dated).

**Trade-off.** Reporting tools often lack the features of dedicated BI tools, so client dashboards may need an export.

**Does not hold when.** The account is too small for concentration to mean anything; read cases.

## 8.9 Low-volume campaigns, leading signs of fatigue and what CTR cannot say

**Principle.** With few sales a day, one day is noise; read in blocks against break-even, act on the metric that actually worsened, and read click-through rate only within its own format and objective.

**How it works.** Practitioners judge low-volume campaigns over blocks of three or four days, and compare cost per purchase over a longer window (for example seven days) with the break-even point; this is practice, not a statistical test, and the block length follows sales volume. Analyse from the business result backward: cost per result against target, then frequency, click-through rate and conversion rate, and renew creative when a metric worsened, not on a calendar. One practitioner observes that the click-through rate of a winning ad starts to fall roughly a week before its results do, which leaves time to prepare the next concept; the lead time varies by account. Read the funnel as a chain: cheap clicks with expensive add-to-cart mean the ad attracts the wrong people, so look at the drop between click, cart and checkout, and at how long the video holds attention. Click-through rate is clicks divided by impressions; its good value depends on format and objective, it measures neither emotional response nor brand effect, and published benchmarks are not used here: pair it with outcomes (sales, brand search). Platform-reported return is directional, not an accounting figure: compare it with the blended ratio of total revenue to total spend (7.3), split new from returning customers, keep the same period and attribution window, and record when creative or budget changed. Break-even and target maths: `paid-media-management` (chapter 1, unit economics).

**Moves.**
- Use three- or four-day blocks below a few sales a day; compare with break-even, not with a sector figure.
- Watch click-through rate of the best ad weekly as an early warning; prepare the next concept before results fall.
- Report platform return next to blended return and new-customer share.

**Evidence.** practitioner (blocks, fatigue lead time, funnel reading); general (CTR definition, reading order); platform-statement (return is the platform's estimate).

**Trade-off.** Longer blocks delay decisions and avoid reacting to noise.

**Does not hold when.** Volume is high enough for daily reads to be stable.

## Handoffs
- Signals and tracking: chapter 6. Credit versus cause: chapter 7.
- Planning and running paid media: `paid-media-management`, `conversion-and-paid-growth`.
