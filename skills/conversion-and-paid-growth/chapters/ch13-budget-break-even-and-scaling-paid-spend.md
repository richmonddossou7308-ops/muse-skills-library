# Chapter 13: Budget, Break-even and Scaling Paid Spend

## Core Idea
Paid spend is a decision about the **last unit of money**, not the average. Budget comes from a business goal, the ceiling on cost comes from margin, and every increase is a small controlled test with a baseline, a stop rule and a way back. Platform reports answer "what did the algorithm credit"; business revenue answers "did the business earn more". This chapter extends the economics of [ch06](ch06-paid-advertising-and-measuring-return.md); campaign structure and platform mechanics stay with `paid-media-management`.

## 13.1 Derive the budget from the goal
- **Principle**: A budget is computed backwards from a target, not invented.
- **How it works / sequence**: Sales: target revenue divided by average order value gives orders needed; orders times the acceptable cost per acquisition gives the budget needed; compare it with the current budget to see the growth factor. Leads: target leads times the lead-to-sale rate gives sales; sales times the maximum acquisition cost gives the budget.
- **Moves**: Write the assumption beside the result: "if conversion falls to X, acquisition cost rises to Y, and the budget needed becomes Z". Revise the plan when the assumption breaks.
- **Evidence**: general.
- **Trade-off**: A planning exercise, not a forecast; real cost rises as spend reaches colder audiences (13.3).
- **Does not hold when**: Margin or close rate is unknown; use a range first ([ch06](ch06-paid-advertising-and-measuring-return.md) 6.1).

## 13.2 Break-even ratio and cost ceiling
- **Principle**: The ceiling on cost per sale and the break-even return both come from contribution margin (margin after variable costs).
- **How it works (Fact)**: Maximum cost per sale = average order value x contribution margin. Break-even return on ad spend = 1 / contribution margin. Illustration: a 40% margin gives a break-even ratio of 2.5; an order of 100 at a 30% margin gives a ceiling of 30 per sale. Use this ceiling as the cap for any automated cost target.
- **Moves**: Define contribution margin once and use it everywhere; a ratio that ignores shipping, fees or returns overstates what you can pay. If the break-even ratio sits above the current ratio, revise price, order value or product before touching the campaign.
- **Evidence**: general (arithmetic).
- **Sources disagree:** [ch06](ch06-paid-advertising-and-measuring-return.md) 6.1 uses average order value x gross margin for a first, rough ceiling when variable costs are unknown; use contribution margin (this section) once shipping, fees and returns are known, since gross margin overstates what you can pay.
- **Does not hold when**: Repeat purchase is proven and cash allows paying more for the first order; then compare with single-customer value and payback ([ch16](ch16-launches-promotions-and-shop-economics.md) 16.5 and 16.10).

## 13.3 The average hides the marginal cost
- **Principle**: The easiest buyers convert first, so each extra sale costs more than the last. An average cost per acquisition hides the cost of the sales bought by scaling.
- **How it works (Fact)**: Marginal cost = change in spend divided by change in conversions between two periods. While it stays below the sustainable ceiling, scaling can continue; check it period by period.
- **Moves**: Compare marginal cost with break-even at every budget level. Two consecutive periods are not an experiment: seasonality, prices and offers move in between, so treat the result as a signal.
- **Evidence**: platform-statement for the holdout method used to estimate the true effect; general for the principle.
- **Risk**: A sudden large budget or catalogue change can disturb platform learning. *Safe alternative*: scale in steps (13.5).

## 13.4 Conditions before raising spend
- **Principle**: Scale when conditions are met, not when growth is wanted.
- **How it works**: Check five conditions: reliable tracking; a cost per acquisition or return that stayed stable over a window fixed in advance; known margin and a break-even ratio; operational capacity (stock, support, lead quality); backup creative. If the campaign is still learning or limited, do not raise the budget.
- **Moves**:
  - Fix friction first: a complicated checkout, few payment methods, unclear shipping and slow pages lower conversion, which lowers the cost you can afford ([ch15](ch15-shop-pages-checkout-and-offer-audit.md)).
  - Plan cash for extra stock and supplier payments before an increase; more traffic into a funnel that loses money multiplies the loss.
  - Read the overall marketing efficiency ratio (total revenue over total marketing spend) with the return and profit; when it falls, spending is growing faster than revenue, so hold the budget until it recovers. A platform metrics guide describes this reading; the right level depends on margin and stage.
- **Evidence**: general; platform-statement for the efficiency-ratio reading. The seven-to-fourteen-day stability window is common practice, not a platform rule.
- **Risk**: Scaling on unstable data moves spend toward a target that keeps changing. *Safe alternative*: hold budget until the conditions hold.

## 13.5 Scale as a controlled test
- **Principle**: One change at a time, a fixed baseline, a stop rule set in advance, and a revert rule.
- **How it works / sequence**: (1) Baseline: about two weeks of cost per result, return, blended ratio and frequency. (2) Hypothesis: which lever (budget, creative, audience, offer, channel). (3) Change one thing, or use independent groups. (4) Stop threshold: if marginal cost stays above the ceiling for a number of days fixed in advance, return to the previous budget. (5) Change log with date, change, expected metric and outcome.
- **Moves**: Group edits, since each edit can restart learning; keep the largest campaign steady while a test runs. Before raising again, add creative angles that are truly different. Judge the marginal return, not the average.
- **Evidence**: practitioner for the schema; platform guidance for grouping edits.
- **Sources disagree:** step size (about 10-15% versus 20-30% per step, both unverified); whether to leave the target alone for about two weeks and then move in small jumps, to raise the budget well above average and let the target govern, or to duplicate a campaign with a bigger budget (opponents say this splits the data); and whether scaling vertically (more on what works) or horizontally (new audiences, placements, creatives, markets) is better. No platform source settles it. Decision rule: pick one route, write the stop threshold first, judge against it.
- **Does not hold when**: The campaign is tiny; then fix the offer and page before any scaling route.

## 13.6 Keep test money and scale money apart
- **Principle**: A dedicated test budget stops unproven ideas from taking the money of proven campaigns.
- **Moves**: Promote mature winners into a separate scaling campaign. Do not switch off an ad with a higher cost only because it got less budget early: delivery can shift toward what the system judges better (one guide's observation; verify on your data). Size the test budget from expected cost per conversion times the conversions per day you want to read; if cost per conversion is high, the daily budget must still buy several conversions or the test is too slow.
- **Evidence**: general; vendor-benchmark for the conversions-per-day figure (agency guidance, not verified).

## 13.7 Read the signal before moving budget
- **Principle**: Each pattern points to a different lever, and a budget change is the last one to try.
- **Moves**:
  - High frequency with falling click-through: creative fatigue, add new concepts, not budget.
  - Stable cost per result with a falling blended ratio: question incrementality and the upper funnel; test them.
  - Good cost per lead with poor appointment or close rates: qualification and sales follow-up.
  - A drop after a budget increase: compare real purchases and revenue over two comparable periods, not only the conversions column; check whether spend moved to products with few sales; separate brand from non-brand; change one thing at a time.
  - Break-even above current ratio: see 13.2.
- **Evidence**: general heuristic; practitioner for the post-increase check. Confirm with a test before acting.

## 13.8 Platform revenue versus business revenue
- **Principle**: Advertising can drive sales that attribution never records, and attribution can credit ads for sales they did not cause. Neither view alone measures the incremental effect.
- **Moves**: Use platform figures to steer the optimisation; take budget decisions on total business revenue against total marketing spend. Compute platform profit and blended profit separately and expect the truth to lie in the range between them. Watch branded search and direct traffic when spend changes, remembering that seasonality and other campaigns act at the same time. For a causal answer run a holdout group that does not see the ads or a geographic holdout; for demand campaigns compare total revenue and new customers after one full conversion cycle, and if cost per conversion improves while total revenue does not, run a lift test or move the budget. Platforms offer brand-lift, search-lift and conversion-lift studies; informal regional pauses are indicators only.
- **Evidence**: platform-statement for the test types (a holdout is described as a conservative intent-to-treat comparison); practitioner for the agreement that platform and business views differ.
- **Risk**: Judging a demand or retargeting campaign only on channel-reported conversions. *Safe alternative*: compare total revenue and new customers with a control group ([ch06](ch06-paid-advertising-and-measuring-return.md) 6.12).
- **Hand-off**: Test mechanics and consent set-up belong to `digital-analytics-and-tracking`.
- **Regulated topic** (tracking and consent, data protection, Italy/EU, snapshot 2026-12-04): check the checkout with consent refused and on mobile browsers, since reported counts differ from analytics; verify the current text.

## 13.9 Judge by quality, with the criterion fixed first
- **Principle**: Decide the success criterion before the test; a cheaper result is not an advantage if the results are worse.
- **Moves**: Click-through alone can crown a false winner: a high rate with the wrong leads is not a win. Compare variants and audiences on cost per qualified lead or per customer, with the same budget and creative; a modelled audience that gives cheaper but weaker leads has only an apparent advantage. For small-budget hook and offer tests (thresholds first, too few purchases to name a winner) see [ch17](ch17-small-site-testing-and-turning-findings-into-decisions.md) 17.4.
- **Evidence**: general.
- **Sources disagree:** even rotation gives cleaner data; performance-optimised rotation finds winners faster and can cause creative fatigue. Decision rule: even rotation for a clean comparison, then move winners to optimised rotation.

## Common Mistakes
- Raising budget to fix a conversion or tracking problem.
- Reading the average instead of the marginal cost.
- Scaling because the report looks good while sales do not grow.
- Several changes at once, no log, no revert rule.
- Mixing test ideas with proven campaigns.
- Judging a demand campaign on reported conversions only.

## Checklist
- [ ] Budget derived from target, order value and acceptable cost; assumption written
- [ ] Contribution margin defined; ceiling and break-even ratio computed
- [ ] Marginal cost checked period by period
- [ ] Five scaling conditions met; cash and stock planned
- [ ] Baseline, one change, stop threshold, revert rule, change log
- [ ] Test and scale budgets separate
- [ ] Total revenue read next to platform revenue; holdout planned for big spend

## Connects To
- [ch06](ch06-paid-advertising-and-measuring-return.md) for economics and attribution; [ch10](ch10-experiment-design-and-statistics.md) for test statistics; [ch16](ch16-launches-promotions-and-shop-economics.md) for customer value.
- `paid-media-management` for campaign structure, learning phases and creative testing inside a platform; `digital-analytics-and-tracking` for incrementality tooling; `economics-finance` for marginal analysis.
