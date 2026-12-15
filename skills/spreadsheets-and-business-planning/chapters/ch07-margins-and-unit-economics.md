# Chapter 7: Margins and Unit Economics

## Purpose
Definitions that a model must state and keep consistent: margins, recurring revenue, churn, lifetime value, acquisition cost and payback. Definitions vary between companies and sources, so write yours into the sheet. Evidence labels: primary-source, practitioner, general.

## 7.1 Gross margin and contribution margin
- **Principle**: Gross margin is revenue minus cost of goods sold, divided by revenue; cost of goods sold includes direct production costs such as materials and direct labour. Contribution margin is net revenue minus variable costs, divided by net revenue; it excludes fixed production costs, so it is at least as high as gross margin and shows how sales cover fixed costs.
- **Moves**: Compute gross margin per product or service from direct costs only. Use contribution margin to decide which product lines to keep or drop. Never mix the two definitions in one report. Operating and net margins are calculated on revenue with operating and net profit.
- **Evidence**: general; standard accounting definitions.
- **Trade-off**: Contribution margin depends on how costs are classified.
- **Does not hold when**: Reporting rules require a particular layout; the rules take precedence.
- **Verify the current text**: reporting and accounting rules that apply to you (Italy/EU, snapshot 2026-12-04).

## 7.2 Recurring revenue and churn
- **Principle**: Annual and monthly recurring revenue count only recurring revenue. Multiplying one month's collections by twelve is a common error because it includes one-off items. Monthly customer churn is customers lost divided by customers at the start of the month.
- **Moves**: Build recurring revenue from subscription contracts only; keep one-off income on its own line. Compute churn on the previous month's customer count.
- **Evidence**: practitioner (standard metric definitions as described in a venture-capital resource).
- **Trade-off**: Strict definitions lower headline numbers.
- **Does not hold when**: Revenue is not subscription based.

## 7.3 Lifetime, value, acquisition cost and payback
- **Principle**: With constant monthly churn, expected customer lifetime is one divided by the churn rate; at about 3 percent monthly churn that is roughly 33 months. Simple customer lifetime value uses average revenue per account, churn and gross margin: average monthly revenue per customer times gross margin, divided by monthly churn. Payback is the number of months of margin needed to recover acquisition cost.
- **Moves**: Compute CAC from all acquisition spending (sales and marketing), then LTV, then payback in months. Keep a monthly row per period with new customers, revenue, margin, acquisition cost and churn. Use net profit, not revenue or gross margin, as the basis: using the latter can inflate LTV several times. Discounting makes the estimate stronger. LTV measured on net profit is the ceiling of what you can pay to acquire or keep a customer.
- **Evidence**: primary-source for the formulas for subscription software; general for the rest. Assumes stable churn; undiscounted estimates are optimistic and formula variants exist.
- **Trade-off**: Simple formulas are transparent but fragile.
- **Does not hold when**: Churn is not constant, or the business is services or e-commerce (adapt the definitions).

## 7.4 Rules of thumb
- **Principle**: For subscription software, practitioners use LTV-to-CAC above 3 with gross margin of at least 80 percent, and CAC payback under 12 months, up to about 20 months for enterprise land-and-expand models.
- **Moves**: Compare your own figures with these thresholds as orientation, not as targets.
- **Evidence**: primary-source for the statement of the thresholds; they are conventions from one source for one model.
- **Trade-off**: A convention is easy to apply and easy to misapply.
- **Does not hold when**: The business is not subscription software.

## 7.5 Marketplaces and blended averages
- **Principle**: For a marketplace, GMV is transacted volume and not revenue; revenue is the commission share. Acquisition cost includes all acquisition spending per user, and lifetime value is the present value of future net profit, not revenue. The same cost and value metrics with contribution margin apply to e-commerce (the source does not cover e-commerce explicitly). Unit economics computed on blended averages can hide large differences between channels.
- **Moves**: Report GMV and revenue separately. Separate CAC and LTV by channel and compare LTV-to-CAC for each. A ratio of lifetime value to acquisition cost near three is a convention, not a verified threshold.
- **Evidence**: practitioner.
- **Trade-off**: Per-channel numbers rest on smaller samples.
- **Does not hold when**: There is a single channel.

## 7.6 Delivery margin for agencies
- **Principle**: Delivery margin is (average billed rate minus average hourly cost) divided by average billed rate. It shows whether projects pay.
- **Moves**: Compute per project and across the agency every month. A margin that stays low points to under-pricing, unpaid work or wrong estimates. Compare estimated and actual hours, since people tend to underestimate their own work.
- **Evidence**: general. Vendor benchmarks are region-specific and orientation only; compute your own baseline.
- **Trade-off**: Needs reliable time tracking.
- **Does not hold when**: Pricing is fixed-fee with no time record.

## 7.7 Break-even cost per order
- **Principle**: Lifetime value on net profit is the ceiling of what a customer can cost to acquire or keep; break-even cost per order equals the first order's margin plus a share of the expected margin from later orders.
- **Moves**: Example (invented): a customer costs 50 to acquire and is worth 60 over time, so acquiring similar customers pays. Base the estimate on repeat-purchase data.
- **Evidence**: general.
- **Trade-off**: Depends on repeat data.
- **Does not hold when**: Few repeat orders are observed.

## Practical checklist
1. Write the definition of each metric in the sheet.
2. Recurring revenue from contracts only.
3. LTV on profit, CAC from all acquisition spend.
4. Split by channel before concluding.

## Common mistakes
- Annualising one month of collections.
- LTV on revenue.
- Quoting a ratio of three as proof.
