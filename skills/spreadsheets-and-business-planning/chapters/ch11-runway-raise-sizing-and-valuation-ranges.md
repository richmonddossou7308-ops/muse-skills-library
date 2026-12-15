# Chapter 11: Runway, Raise Sizing and Valuation Ranges in a Model

## Purpose
The modelling angle on funding: how a sheet shows runway, sizes a raise, checks the share ceded, builds a valuation range and compares funding routes. Legal and instrument detail (term sheet, pre/post-money definitions, dilution across rounds, option pool, SAFE, share classes, funding sources and incentives) is in `business-law-basics-italy` chapter 13; stage and investor-readiness reasoning is in `startup-and-business-models` chapter 7. This is dated theory (Italy/EU, snapshot 2026-12-04): management arithmetic, not investment, valuation, lending, legal or tax advice. Examples use invented figures. Evidence labels: vendor-benchmark, practitioner, general.

## 11.1 Burn, runway and the question a model must answer
- **Principle**: Burn rate is the monthly pace at which cash is consumed; runway is cash divided by net burn, in months. A model should also answer a blunt test: at constant costs and recent growth, does the cash you hold reach profitability?
- **How it works**: The test depends on the two assumptions it names (constant costs, recent growth), so they sit in input cells, not inside formulas. Many founders cannot answer the test from their own numbers, which is itself a warning sign (practitioner).
- **Moves**: Keep every assumption on one input sheet and link results to it, so a reader can change an assumption without touching a formula. Compute monthly net burn, runway and the profitability test side by side, and rerun them before each funding conversation. Use runway to decide when to start a raise or cut costs.
- **Evidence**: general (definitions); practitioner (the profitability test).
- **Trade-off**: A constant-burn runway is simple and optimistic when spending grows; a rolling forecast (chapter 10, 10.9) is more realistic.
- **Does not hold when**: Revenue is strongly seasonal; use a dated cash forecast (10.12).
- **Verify the current text**: insolvency and reporting duties are legal matters (Italy/EU, snapshot 2026-12-04).

## 11.2 A plan that needs no new money
- **Principle**: A cash forecast finds shortfalls early, and a version of the plan that reaches break-even without new capital protects against a raise that does not go as hoped.
- **How it works**: Growth itself deepens the cash gap (stock, hiring, acquisition spend arrive before revenue), so a raise that slips makes a growth plan fail faster than a flat one.
- **Moves**: Keep two or three versions of the model from the same formulas: one with no new money, one for each raise amount you might close. Revisit the forecast when the raise slips, not only when it closes.
- **Evidence**: practitioner (one essay and general practice).
- **Trade-off**: Extra versions to maintain.
- **Does not hold when**: Funding is already contractually committed.
- **Verify the current text**: insolvency rules (Italy/EU, snapshot 2026-12-04).

## 11.3 Sizing the raise
- **Principle**: A raise target can be sized from team cost over a horizon, with several plans for different amounts.
- **How it works**: Rough estimate: number of people times monthly cost per person times a horizon in months. Add the non-people costs from the cost list (chapter 10, 10.4). A target slightly below what is hoped for is easier to reach quickly, and reaching it can build momentum (practitioner).
- **Moves**: Write, per round: stage, the round type that fits it, the capital needed to reach the next milestone (customers, revenue, product) and the share you would give up. Use unit metrics as a gate: accelerate spending only if lifetime value to acquisition cost and acquisition payback (chapter 7) meet your own thresholds; otherwise fix the model first.
- **Evidence**: practitioner (one essay and software-business guides); vendor-benchmark for typical round types by stage.
- **Trade-off**: A small target leaves less buffer.
- **Does not hold when**: Spending is mostly stock or capital expenditure rather than people.
- **Note**: Sources disagree: round sizes and typical round types for the same stage differ between sources, years and markets; none was verified for Italy. Use any benchmark median as an order of magnitude only and check recent data for your market.
- **Verify the current text**: no figure here is a market norm (Italy/EU, snapshot 2026-12-04).

## 11.4 Share ceded: a check, not a target
- **Principle**: The share a founder cedes in a round is the investment divided by the post-money valuation (definitions and dilution across rounds: `business-law-basics-italy` chapter 13).
- **How it works**: Reported ranges of the share given per early round are unevenly reported and depend on traction and context, so they are a starting point to test.
- **Moves**: Before a round, compute the share ceded in a cell next to the raise target and compare it with your own traction and with a second scenario, not with a quoted range as if it were a goal. Put several rounds in a row to see cumulative dilution.
- **Evidence**: general.
- **Trade-off**: One ratio hides option pool, preferences and other terms.
- **Does not hold when**: The instrument is convertible and not yet priced.
- **Verify the current text**: terms and instruments (Italy/EU, snapshot 2026-12-04).

## 11.5 Valuation ranges when there is no revenue
- **Principle**: A startup with no revenue has no financials to analyse, so it is valued with judgement-based methods built on comparables or factor scores; each gives an estimate, not a number to defend.
- **How it works**: A scorecard multiplies the average pre-money value of comparable funded startups by a weighted score across team, product progress, traction, market size and competitive advantage. Factor methods add or subtract an amount per factor or risk category from a base value, with a cap on each factor. The caps and amounts used in published versions are illustrative and were not checked for Italy.
- **Moves**: Lay out the factors, weights and caps in input cells, run at least two methods and compare the ranges. Where they disagree, the reasons for the gap are the useful part.
- **Evidence**: general.
- **Trade-off**: Fast and transparent; depends on the choice of comparables and weights.
- **Does not hold when**: There are real revenues or cash flows to use (11.6).
- **Verify the current text**: this is theory, not a valuation (Italy/EU, snapshot 2026-12-04).

## 11.6 Valuation methods with numbers behind them
- **Principle**: Quantitative methods need revenue, cash flows or assets, and each has a blind spot, so no single method is right.
- **How it works**:
  - Discounted cash flow discounts forecast cash flows at a rate reflecting risk; a higher rate demands faster growth to justify the same value.
  - Revenue multiples apply a range taken from comparable sales, lowered when the technology is less proprietary.
  - Cost to duplicate adds what it would cost to rebuild the assets; it excludes brand and goodwill, so it can understate companies with revenue.
  - Book value is assets minus liabilities.
  - Scenario-weighted methods weight best, base and worst cases by probability.
- **Moves**: Build one sheet per method from the same input sheet, show the results as a range, and state the largest single assumption of each.
- **Evidence**: general. Sector multiples and forecasts are uncertain.
- **Trade-off**: Each added method is more upkeep and more false precision.
- **Does not hold when**: The business is pre-revenue (11.5).
- **Verify the current text**: no valuation is given here (Italy/EU, snapshot 2026-12-04).

## 11.7 Choosing funding sources by fit
- **Principle**: Choose a fund or investor by the overlap of its stage, sector and size with your company, not by a generic label, and add value beyond money to the comparison, not valuation alone.
- **How it works**:
  - Angels invest their own money, often at the earliest stages and often as mentors, and often pool in groups that share deal flow and due diligence. They cover the gap between family funding and formal venture capital, because many funds find very small deals hard to evaluate. Many angel investments lose all their value.
  - Venture funds manage pooled third-party money and have a finite life, with an investment period followed by years to exit. A small fund can accept modest exits; a large fund needs very large outcomes to move its return.
  - Check how central early-stage investing is for the fund and how senior the partner leading your deal is (practitioner). Ask founders already funded by it, especially those who went through several rounds, how the process and relationship went.
- **Moves**: Build a comparison table: stage funded, sector, typical size, value added (network, strategic help), reputation, references from funded founders.
- **Evidence**: general; practitioner (references and partner seniority). Fund terms differ and were not checked for Italy.
- **Trade-off**: Fit takes more research than chasing the highest valuation.
- **Does not hold when**: Few investors are available; then compare the terms.
- **Verify the current text**: fund and investor structures and any contractual step (Italy/EU, snapshot 2026-12-04).

## 11.8 Effective cost of revenue-based financing
- **Principle**: Revenue-based financing repays as a share of daily sales, so its real cost depends on sales volume and it can squeeze cash when the repaid share exceeds the margin.
- **How it works**: The fee is fixed while the repayment period shortens when sales are strong and stretches when they are weak, so the annualised cost moves.
- **Moves**: Calculate the effective cost of the advance including all fees, then compare it in a table with a bank loan or a credit line on the same cash timing. Use it for inventory with a predictable return rather than to cover losses; test the repayment share against the gross margin in a weak-sales scenario.
- **Evidence**: general.
- **Trade-off**: Little equity ceded; potentially high cost and a drag on cash.
- **Does not hold when**: Margin is thin and sales are uncertain.
- **Risk**: Using it to cover recurring losses. Safe alternative: fund a loss only from a plan that reaches break-even (11.2).
- **Note**: Sources disagree on which countries are eligible, and rates and fees were not verified; check the current terms.
- **Verify the current text**: a regulated financial product (Italy/EU, snapshot 2026-12-04); theory only.

## Practical checklist
1. Assumptions on one input sheet; burn, runway and the profitability test beside them.
2. A no-new-money version of the plan.
3. Raise target from people times cost times horizon, plus other costs; several amounts.
4. Share ceded computed and compared with a second scenario.
5. Two valuation methods, shown as a range.
6. Funding sources in one comparison table.
7. Effective cost of any financing compared with a loan.

## Common mistakes
- A runway number from a single month.
- Defending one valuation figure.
- Copying benchmark rounds or percentages as rules.
- Choosing an investor on valuation alone.
- Taking revenue-based financing to cover losses.
