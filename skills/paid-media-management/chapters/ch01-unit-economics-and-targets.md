# Chapter 1: Unit Economics, Targets and Return Measures

## Purpose
Paid media is judged against money kept, not against platform ratios. This chapter fixes the numbers every other chapter relies on: margin, break-even, target cost per acquisition, target return, and the order in which they are set. Figures quoted are orientation only; recompute with your own costs.

## 1.1 Margin sets the limit
- **Principle:** A paid campaign must respect the margin of what it sells. Margin = (revenue minus variable costs) divided by revenue; variable costs include product, shipping, payment fees, packaging, returns and the discount actually applied. Fixed costs (rent, salaries) are left out by design.
- **How it works:** Contribution per order = price - product cost - shipping - fees - discount. Contribution after marketing = contribution - ad cost per order. The first tells you what the order leaves; the second whether the spend leaves anything.
- **Moves:** Compute margin per product group, not one average. Include a fixed per-transaction fee, expected returns and real discounts. Use first-order margin as the main line and show repeat-purchase value on a separate, cautious line. Re-check margins when prices or supplier costs change.
- **Evidence:** platform-statement (definitions), general (method).
- **Trade-off:** Per-group margins are more accurate but cost more to maintain.
- **Does not hold when:** Repeat purchase is the whole business case; then a negative first order is acceptable only if the repeat rate is measured (not assumed) and cash can wait for it.
- **Risk:** One average margin, or accounting gross margin, hides returns, discounts and fees and can make a loss-making product look profitable. Use per-group margins that include those costs.

## 1.2 Break-even return and break-even acquisition cost
- **Principle:** Break-even ROAS = 1 divided by the contribution margin (a fraction). A 40% margin gives 2.5; a 50% margin gives 2. In marketplaces the same limit is the break-even ACOS: the margin before advertising, after commissions, logistics and returns. Above it each ad-attributed sale loses money.
- **How it works:** The maximum allowable acquisition cost for a first customer = order contribution minus fixed per-order costs; extended to later orders only within a return window chosen before measuring. If that ceiling is too low, the case depends on repeat purchase.
- **Moves:** Derive one target cost per acquisition from these figures and reuse it everywhere: budget model, bid settings, reports. A cost typed by hand and disconnected from margin can set a budget that loses money on every sale. Keep a buffer below break-even; profit needs headroom.
- **Evidence:** general (arithmetic), practitioner (single target cost rule).
- **Trade-off:** A prudent first-order base understates lifetime value and may under-invest in customer acquisition.
- **Does not hold when:** Fixed campaign costs (production, fees) are large; add them as a separate line (orders needed = fixed spend divided by contribution per order after acquisition cost).

## 1.3 Three thresholds per product group
- **Principle:** Campaign targets are fixed before launch so they are not renegotiated mid-campaign.
- **How it works:** For each product group set break-even, target and alarm (the level that triggers a stop). Derive them backwards from margin: the maximum cost per order equals the contribution of a single order. Later orders enter only in a separate scenario.
- **Moves:** Write the three numbers and the stop rule in the plan; name who decides if an alarm fires and by when.
- **Evidence:** general.
- **Trade-off:** Fixed thresholds can stop a campaign that would have recovered.
- **Does not hold when:** Volume is so low that a single week is noise; use the alarm over a defined window, not a single day.

## 1.4 Return ratios measure different things
- **Principle:** ROAS (attributed revenue / ad spend), total marketing efficiency (total revenue / total marketing spend), acquisition cost per new customer, ACOS (ad spend / ad-attributed sales) and TACoS (ad spend / total sales including organic) answer different questions.
- **How it works:** ACOS and ROAS use ad-attributed sales; TACoS and total efficiency use total revenue. ACOS is normally higher than TACoS because its denominator holds only ad sales. Falling TACoS with rising revenue suggests ads also lift organic sales; rising TACoS with flat sales means review campaigns and the product page.
- **Moves:** Use platform metrics (click-through rate, cost per thousand impressions) to explain why something moves, and business metrics (margin per order, acquisition cost, total efficiency) to decide whether spending pays. Read both together. Platform ROAS defined on revenue does not show profit: profit on ad spend (profit / ad spend) breaks even at 1 whatever the business, and profit per click is what remains from each paid visit after all costs.
- **Evidence:** platform-statement (definitions), general.
- **Trade-off:** Total-revenue measures are robust to attribution error but do not say which campaign sold.
- **Does not hold when:** Different tools report on different attribution models; their figures are not directly comparable.
- **Risk:** Stopping all campaigns because ACOS looks high in isolation, or judging by TACoS alone. Read ACOS against break-even and TACoS against total revenue together. No universal target thresholds exist; ranges quoted in the market are opinions of sellers and tools.

## 1.5 A strong ratio can hide a weak result
- **Principle:** Decide where to scale by contribution, not by the platform return ratio. Heavy discounting can give a high ROAS and a worse contribution than a lower ROAS at full price.
- **How it works:** Maximum allowable acquisition cost = average order value x margin - target profit, extended to repeat orders in a stated window.
- **Moves:** Per campaign, compare two lines: contribution per order and contribution after ads, with actual cost of goods next to ad spend. Check against the business's own numbers; timing and returns can distort one campaign.
- **Evidence:** general; practitioner for the contribution-tracking suggestion.
- **Trade-off:** Contribution tracking needs cost data joined to ad data.
- **Does not hold when:** The goal is explicitly awareness or market entry and a loss is budgeted as an investment with a written ceiling.

## 1.6 Target ROAS follows the value basis
- **Principle:** A target ROAS depends on the value assigned to conversions. If the value basis changes, the target must be recalibrated.
- **How it works:** A target set on revenue becomes a different number on contribution. With contribution at 35% of revenue, a 400% revenue target is about 140% on contribution (4 x 0.35 = 1.4).
- **Moves:** Set target ROAS from business goals and historical ROAS. Record conversion values for several weeks, or one to two conversion cycles, before value-based bidding. Avoid a target so high that it limits the traffic you need.
- **Evidence:** platform-statement (record values first), general (arithmetic).
- **Trade-off:** Lower targets give volume at lower efficiency.
- **Does not hold when:** Conversion values are all equal or zero; then there is nothing to calibrate (see ch08).

## 1.7 Projection as a chain, with scenarios
- **Principle:** An ad projection is a chain from budget to revenue and must be compared with break-even before money is spent.
- **How it works:** Budget / cost per click = clicks; clicks x conversion rate = orders; orders x average order value = revenue; revenue / budget = projected ROAS. If break-even ROAS is above projected ROAS, the projection already shows the campaign does not pay. Subtract variable costs and ad spend from projected revenue to get contribution after marketing; a negative base case means do not launch, or run only as a small test.
- **Moves:** Build three scenarios (cautious, base, optimistic) with different conversion and cost-per-click values and state the assumptions. Compute the worst case (for example conversion at half the base) and check the loss fits the affordable budget. Model seasonal peaks separately and compare them with the same period of the previous year. A linear spend projection is an early warning of overspend or a missed target, not a forecast.
- **Evidence:** general. Platform forecasts from planning tools are estimates, not guarantees: one documented method uses the last 7 to 10 days corrected for seasonality, while real results depend on bids, budget, ad quality, location and market (platform-statement).
- **Trade-off:** Scenarios cost effort but prevent a single-number commitment.
- **Does not hold when:** Inputs are untested; benchmarks used for cost per click and conversion rate are assumptions until real data replaces them.
- **Risk:** Returns, discounts, commissions and taxes are often forgotten. Tax treatment is regulated: dated theory for Italy/EU, snapshot 2026-12-04; verify the current text.

## 1.8 One reference number per channel function
- **Principle:** Each ad channel serves a different function and needs a different reference number.
- **How it works:** Channels that capture existing demand (search) are read by ROAS or cost per acquisition on margin. Channels that create demand are read more by total marketing efficiency, share of new customers and acquisition cost.
- **Moves:** Keep per channel a short table: one efficiency metric, one volume metric and the number that triggers a decision. Total efficiency does not show which campaign sold, so read it with platform return.
- **Evidence:** general (practical rule, not a standard).
- **Trade-off:** Different yardsticks complicate comparison across channels.
- **Does not hold when:** One channel does both jobs in your funnel; then judge it on both.

## 1.9 Compare against your own trend
- **Principle:** Compare performance against your own history and margin, not against category averages that cannot be verified.
- **Moves:** Track weekly click-through rate, conversion rate and ACOS or CPA per campaign type; compare similar products in one catalogue; read every figure with margin (a good ACOS on a low-margin product is a loss). Benchmarks circulating online usually come from software vendors.
- **Evidence:** general.
- **Does not hold when:** There is no history; then set a declared hypothesis with success criteria written in advance (see ch02).

Verify the current text of any tax or accounting treatment before relying on it.

## 1.10 Working formulas
- **Principle:** A few formulas turn margin into decisions per click, per ad and per period.
- **How it works:** Profit per click = (conversions x average order value x margin - spend) / clicks; the break-even cost per click is total margin / clicks, and above it each click loses money. Maximum cost per acquisition = margin one customer leaves minus the margin you want to keep (100 left, 40 kept: 60). Value per click = conversion value / clicks sorts ads on one number, since the ad with most clicks may not earn most per click; automatic delivery spreads impressions unevenly, so confirm a ranking with a split test. Projected spend = spend to date / days elapsed x days in the period; for conversions multiply by a delay factor from your own history, otherwise recent days understate the result. With a 30% contribution after a discount, break-even ROAS is about 3.3.
- **Moves:** Compute profit on ad spend per campaign and per product group next to ROAS; where they diverge suspect a margin problem. Use the total margin of the order, not only of the advertised product. Test any use of profit as a bidding input on a small share of budget first, since varying margins can starve volume.
- **Evidence:** general; vendor-benchmark for profit on ad spend (promoted by tool vendors, not a standard metric).
- **Trade-off:** Precise but dependent on platform-attributed revenue; if inflated, calculated profit is inflated.
- **Does not hold when:** Orders are so few that the figures swing; linear projections also miss badly on strongly seasonal campaigns.

## Checklist
1. Margin per product group, after all variable costs, discounts and returns.
2. Break-even ROAS or ACOS and break-even acquisition cost computed.
3. One target cost per acquisition used in budget, bids and reports.
4. Break-even, target, alarm written per group before launch.
5. Three scenarios, including a worst case that fits the budget.
6. Value basis stated for any ROAS target; recalibrate if it changes.
