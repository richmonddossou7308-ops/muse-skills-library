# Chapter 4: Auction, Delivery, Learning Phase and Consolidation

## Purpose
How ad delivery systems decide who sees what, why results are volatile after changes, and how to decide between many small groups and few large ones. Thresholds are platform orientation only; re-check the current documentation.

## 4.1 The auction ranks total value, not the bid
- **Principle:** The winning ad has the highest total value, built from the bid, the estimated action rate and ad quality. A lower bid can win with a stronger, more relevant ad. One auction distributes impressions across all eligible surfaces of a platform, so you buy an outcome, not a specific app or feed.
- **How it works:** Platform documentation states that quality is penalised by omitted information, sensational language and engagement bait. After an ad is shown, feedback adjusts quality: positive interactions raise it, hiding or reporting lowers it, a fast bounce after the click reads as a poor experience. New accounts start lower because the action-rate estimate relies on history. Cost of impressions follows competition: when more advertisers raise budgets, the same impressions get dearer.
- **Moves:** When costs rise, identify which component is weak before raising the bid; creative quality is the component you can improve without spending more. When an ad rarely wins, the cause is more often weak relevance than a small budget. Quality diagnostics compare an ad with competing ads on quality, engagement and conversion rate: they are diagnostics, not levers; the decision metric stays cost per result. Compare ad performance at the same time, budget and audience; read cost per result first, then volume, then result quality.
- **Evidence:** platform-statement.
- **Trade-off:** Quality work is slower than a bid change.
- **Does not hold when:** The auction is for a reserved or fixed-price buy (ch03.4).
- **Sources disagree:** Some write the value formula additively, others multiplicatively; treat it as a principle, not an equation.

## 4.2 The learning phase
- **Principle:** After launch, a new ad set or ad, or a significant edit, the system explores. Results are volatile and cost per result is often higher; volatility usually falls after a set number of results or days. Pauses, large budget changes and rebuilds can prevent exit.
- **How it works:** Early swings in cost are normal. A quoted rule of thumb is about 50 optimisation events in seven days per ad set; a platform post (October 2026, internal analysis, no disclosed method) links ad sets below about 50 weekly events to a higher cost per purchase. Treat it as an order of magnitude.
- **Moves:** React slowly and batch changes; avoid pauses and rebuilds while learning; judge after the stated volume or period; do not make decisions on very few conversions. Large edits restart learning, so group them and make them rarely. Frequent budget changes do the same, so set budgets from a plan, not daily. If the target of an automated bidding strategy changes, expect a new learning period.
- **Evidence:** platform-statement.
- **Trade-off:** Waiting delays corrections; acting early adds noise.
- **Does not hold when:** Tracking is clearly broken: fix it at once.
- **Sources disagree:** One platform page gives about 25 results or 7 days for the general learning phase; search campaigns have their own thresholds, one page giving 3 to 7 days and 15 to 20 conversions (or 60 to 100 clicks for traffic goals); another guide asks for roughly thirty conversions before automated bidding is judged. Contexts differ; check the current page for your campaign type.

## 4.3 Segment or consolidate
- **Principle:** Whether to segment or consolidate depends on how many optimisation events each group can collect, not on preference. Segmentation buys readability (attribution of results, budget following margin, isolated tests) at the cost of diluted data and repeated learning. Consolidation gives more data per group and fewer restarts but moves the real work from targeting to creative.
- **How it works:** A single small daily budget split across many ad sets means none gets enough events. Fewer, larger ad sets with broad audiences give each more conversions, so learning is faster and trends are easier to read.
- **Moves:** Count weekly conversions per group; if the budget cannot reach about 50 per week per group, consolidate. Segment only for a strategic reason (different markets, margins, messages) and check each segment still reaches the threshold. Consolidate targeting first, then concentrate testing on creatives that differ in concept. Do not split a small budget across campaigns with different purposes. Do not delete inherited history before auditing (ch05).
- **Evidence:** platform-statement for the volume figure; practitioner for the practice.
- **Trade-off:** Consolidation loses segment-level control and may hide a losing segment.
- **Does not hold when:** Markets, margins or legal constraints require separate groups.
- **Risk:** Consolidation without genuinely different creative does not improve results.

## 4.4 Where the budget sits
- **Principle:** Budget at campaign level lets the system distribute spend across ad sets in real time toward the best opportunities; budget at ad-set level gives control and guaranteed, equal spend for tests. The evidence on which is better is mixed.
- **How it works:** Campaign-level budgeting works best when ad sets have similar audience sizes, the same optimisation goal and consistent settings. Mixing a very large and a very small audience sends most spend to the large one. Frequent structural edits and manual pausing of weak ad sets work against it, since each new ad set triggers a readjustment period. Daily spend varies, the total stays controlled.
- **Moves:** A common practice is to test variations with equal ad-set budgets, then move winners into a campaign-level budget for scaling; moving a winner can lose its performance, so duplicate rather than move. Keep prospecting and retargeting in separate campaigns.
- **Evidence:** platform-statement, practitioner.
- **Trade-off:** Control against automatic reallocation.
- **Does not hold when:** The test needs equal exposure per variant: use ad-set budgets.

## 4.5 Automated delivery shifts the work to inputs
- **Principle:** Platforms are moving decisions about placement, budget and audience to automated systems; the advertiser's leverage shifts to inputs: correct conversion data, simple account structure, varied creative and clean product data. Automated delivery works best when it receives correct data and the account structure is simple.
- **How it works:** Delivery narrows a large pool of ads to a few candidates and then ranks them, so near-identical variants add little. When delivery targets broad audiences, creative becomes the main lever because much audience selection happens inside the ad. Start with automatic placements and remove one only after data shows a quality or brand-safety problem on it; a wider set lets the auction find cheaper impressions.
- **Moves:** Start with broad audiences: a bigger pool gives the auction more chances to deliver, observe and optimise. Use platform recommendations as five levers: simpler account structure, automation tools, varied creative, first-party or server-side data and clean catalogues.
- **Evidence:** platform-statement, practitioner. Platforms describe creative variety as a benefit, not the single decisive lever.
- **Trade-off:** Less control, less manual work.
- **Does not hold when:** Conversion data are wrong or volume is tiny; automation then optimises the wrong target (ch08).
- **Sources disagree:** Practitioners conflict on whether specific placements waste budget; the account's own data should decide (ch05.6).

## 4.6 Reading the learning label and the auction report
- **Principle:** "Learning limited" means few events rather than a penalty; judge by cost per result, not by the label. A significant edit restarts learning (the definition of significant is not public); small budget changes may not, large jumps can. Accounts that edit daily may stay in learning.
- **How it works:** Auction reports show how often you compete and why you lose impressions. Track impression share, overlap rate and outranking share weekly for the same campaigns, and split lost top-of-page share into lost by budget (spend more) and lost by rank (better bids or ad quality). Rising overlap with falling outranking share is a hypothesis about a new competitor, to be verified. A platform document states the report shows no data below 10% impression share and some metrics exist for search only (snapshot 2026-12-04).
- **Moves:** Ad position also depends on landing-page quality, search context and asset impact; higher quality can pay less per click, and a quality score is a diagnostic summary, not a setting. Negative feedback and engagement bait count against quality; an ad rated below average can still meet its goal.
- **Evidence:** platform-statement (reports, learning), practitioner (diagnostic reading).
- **Trade-off:** Weekly exports cost time and give hypotheses, not proof.
- **Does not hold when:** Volume is too low for share metrics to exist.
- **Sources disagree:** Third-party guides give percentile bands for quality diagnostics and claim low rankings raise costs; neither is verified against the platform.
- **Sources disagree:** Budget level for a small new account: one view spreads budget evenly across ad sets so each gets money and moves to campaign level once winners are known; another favours campaign level from the start to shift money to converting ads.

## 4.7 What resets learning, and limited learning
- **Principle:** Learning starts after launch or a significant change. A platform document lists the edits that reset it: targeting, placements, the optimisation event, creative, strategy or bid, a large budget change and a pause beyond about a week; small changes do not. If the volume is not reached a "limited learning" status appears.
- **How it works:** The status reflects too few events for the budget and structure, so the repair is more events per group (a larger budget, fewer groups, a broader audience), not a different goal. Near-identical creatives built on the same hook are treated as copies, so fewer, truly different ones help. Large edits are better grouped and made rarely, then left alone for several days. Accounts with a very large number of ad sets become rigid (see 4.8).
- **Moves:** Plan edits as batches; when a budget is too small to produce results the group never leaves learning, so reduce groups first. Judge cost per result, not the label.
- **Evidence:** platform-statement (reset list, status), practitioner (copies, batching).
- **Trade-off:** Batching delays corrections.
- **Does not hold when:** Tracking is broken; fix it at once.
- **Risk:** Fixing limited learning by switching to a higher-funnel event such as add-to-cart, which attracts people less likely to buy. Safe alternative: keep the optimisation event aligned with the business goal and consolidate.
- **Sources disagree:** ch02.4 and ch05.2 describe moving to a more frequent event when purchases are too rare; this section warns against doing so merely to leave the label. Both are conditional: move up only when the cheaper event still correlates with sales, and check cost per purchase either way.

## 4.8 Campaign-level budget: conditions and pacing
- **Principle:** A campaign-level budget is distributed by the system in real time across ad sets and works when settings are consistent: at least two ad sets, the same budget type, the same bid strategy and the same performance goal (a practitioner-compiled list; check current requirements). Choose the bid strategy first, since some cannot be changed after creation. The budget sits at one level, never both.
- **How it works:** Ad sets of very different audience size send most spend to the large one; so use audiences of similar size and optimisation event. Frequent structural edits and manual pausing of weak ad sets work against it, and practitioners advise against ad-set spend limits there. Daily spend varies while the total stays controlled; a platform document states weekly spend can reach about seven times the daily amount (dated snapshot 2026-12-04; re-check pacing options). Very large campaigns (a platform document cites around 70 ad sets) can no longer change bid strategy or turn off campaign-level budget.
- **Moves:** Two or three ad sets, similar audiences, no changes for several days, judged at campaign level. With ad-set budgets each variant has guaranteed spend for a fair test, at the cost of no shift to the best performer. A creative that won a test with fixed budgets may fail when moved into a campaign-level budget: duplicate and compare. When one variation is clearly stronger a campaign budget may concentrate on it early. With a small budget run one or two ads in one focused ad set and add structure only when budget supports it.
- **Evidence:** platform-statement (settings, pacing, large-campaign limit), practitioner (audience size, moving winners).
- **Trade-off:** Automatic reallocation against direct control.
- **Does not hold when:** The test needs equal exposure: use ad-set budgets (4.4).

## Checklist
1. Weak component of the auction value identified before raising bids.
2. Weekly events per group counted; consolidate below the threshold.
3. Changes batched; no pauses or rebuilds during learning.
4. Budget level chosen for the purpose (test versus scale).
5. Inputs (data, structure, creative) fixed before blaming delivery.
