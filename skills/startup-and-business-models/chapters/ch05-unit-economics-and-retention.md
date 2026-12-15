# Chapter 5: Unit Economics, Acquisition Cost and Retention

## Purpose
This chapter sets out the arithmetic of whether customers are worth acquiring: CAC, LTV, payback, churn, retention and margin. Thresholds are rules of thumb; compute your own. For the finance of the whole company see `economics-finance`; for channel and funnel tactics see `marketing-mba`. Evidence labels: primary-source | platform-statement | vendor-benchmark | practitioner | general.

## 5.1 Customer acquisition cost (CAC)
- **Principle**: CAC is what it takes to win one paying customer. The simple form (marketing spend / customers acquired) tends to understate it; the full form adds salaries, software, external services and overhead of sales and marketing.
- **Moves**: Use paid acquisition cost rather than a blended figure that includes organic users, since blended figures understate the cost of paid customers. In early stages, allocating only part of salaries and overheads to acquisition can be deliberate, but state it explicitly.
- **Evidence**: practitioner; general. Practitioners observe CAC tends to rise as the audience widens (not measured here).
- **Does not hold when**: Used to compare companies with different cost allocation.

## 5.2 Lifetime value (LTV)
- **Principle**: LTV = average order value x purchase frequency x relationship length; for subscriptions, LTV = average monthly revenue per customer x gross margin / monthly churn. LTV must be based on profit, not revenue, because revenue can inflate value several times.
- **How it works**: Example arithmetic: 100 per month, 25% margin, 5% monthly churn gives an LTV of 500. LTV sets a ceiling on what you can pay to acquire a customer: if a customer costs 50 and is worth 60 in profit, acquisition pays. Raising average order value (for example with bundles) lifts LTV at the same CAC. ROAS measures first-purchase revenue against spend and says nothing about long-term profitability.
- **Evidence**: practitioner (definitions; example figures are illustrative, not benchmarks); general.
- **Does not hold when**: Churn and margin are not constant; LTV is an estimate and its uncertainty grows with the time horizon.

## 5.3 The LTV to CAC ratio and its limits
- **Principle**: The ratio shows how much you can afford to spend to acquire a customer. A widely cited software guideline wants LTV above three times CAC; around 2 to 4 is often called healthy, well above 5 may mean under-investment in acquisition; at or below 1 means losing money on each customer.
- **How it works**: The 3:1 rule assumes high gross margin (about 80% or more, software-as-a-service). At lower margins the same ratio means much less, so read ratio together with margin.
- **Moves**: Include all acquisition costs and use gross margin before judging; for shops or studios recompute the threshold with real margins.
- **Evidence**: primary-source (the guideline's origin, software only); practitioner and general (bands; sector reference values come from one consultant's mostly B2B and organic data).
- **Does not hold when**: The guideline's author notes breaking it can be reasonable.

## 5.4 Payback and runway-sensitive choices
- **Principle**: Payback = CAC / (monthly revenue per customer x gross margin). A guideline for software wants payback around 5 to 7 months in the best cases and sees beyond 12 months as weak. With a short cash runway, fast payback is worth more than a higher LTV that arrives later.
- **Moves**: Set the payback target from your own margins, not a fixed reference; with a short runway, rank channels by payback first. Validate an offer on a small budget, follow it to the commercial outcome (do emails and calls arrive, how quickly), and scale only when acquisition cost is recovered.
- **Evidence**: practitioner (guideline); vendor-benchmark (runway-sensitive advice); general (formula).
- **Does not hold when**: Norms differ by business model and have changed over time.

## 5.5 Budget by channel
- **Principle**: Allocate budget by channel using each channel's CAC and payback, not by average. A retained customer often carries more value than an acquired one.
- **Moves**: Cut or test channels that do not pay back within the period you set; keep a share for the product; follow three or four channels in depth instead of estimating ten. When the marginal cost of a sale exceeds the break-even ceiling, growth must come from elsewhere (offer, price, bundles, upsells, customer value, new channels, site conversion). Before deciding, run a controlled lift test to find what share of the last unit of spend is incremental.
- **Evidence**: practitioner (partly one testimony); general.

## 5.6 Churn, retention and lifetime
- **Principle**: Monthly churn = customers lost / customers at the start of the month. Gross churn = recurring revenue lost / starting recurring revenue. Average lifetime is roughly 1 / monthly churn. Retention rate = (customers at end - new customers acquired) / customers at start x 100.
- **Moves**: Compute these each period and plan acquisition against them so you know how many new customers are needed to stand still. Annual loss compounds: retention over a year = (1 - monthly churn)^12; 5% monthly is roughly 46% lost over a year, 2% monthly roughly 22%.
- **Evidence**: platform-statement (churn and lifetime definitions); general (compounding, retention formula).
- **Does not hold when**: The formulas assume constant churn; check against cohort data.

## 5.7 Net revenue retention and hidden churn
- **Principle**: Net revenue retention (NRR) starts from opening recurring revenue, adds expansion, subtracts contraction and churn. Above 100% the existing base grows without new customers. Net churn can hide losses because expansion offsets lost customers, so track gross churn separately.
- **Moves**: Calculate on the existing base over a fixed period; report gross next to net. State your definition before comparing. Read subscription numbers (monthly recurring revenue split into new, expansion, contraction, churned; NRR; CAC) per cohort and over time, not as snapshots.
- **Evidence**: platform-statement (definitions); practitioner (gross versus net). Published benchmarks are orders of magnitude only.
- **Sources disagree**: which single metric to keep for software acquisition. Before fit, one view puts trial-to-paid conversion first; later, net revenue retention; another practitioner prefers gross revenue retention because net figures can hide churn. Choose by stage and check churn separately.

## 5.8 Reducing churn
- **Principle**: Subscription churn is commonly reduced with a pause option before cancellation, reorder reminders and education.
- **Moves**: Offer pause as an alternative to cancelling; send reorder reminders at the expected time; run onboarding by email and in-app, then winback and referral campaigns around the 30- and 90-day marks. A large part of cancellations can be involuntary (failed payments): retry at better moments, remind after each failure, decide the end state after the last attempt (cancel, unpaid, past due, pause).
- **Evidence**: practitioner (e-commerce guide tactics); platform-statement (payment recovery; retry timing and counts are provider settings and change).
- **Risk**: Retrying a permanent decline (lost or stolen card) wastes attempts. Safe alternative: stop retrying permanent declines and ask the customer to update the payment method.

## 5.9 Margin after intermediaries
- **Principle**: After validation, watch paying users, not total sign-ups. Margin is what remains after intermediaries and cost of serving each user.
- **Moves**: Compute average revenue per paying user per month minus cost of serving and fees of platforms and payment processors. Pick one channel and one segment for a defined period with a target number.
- **Evidence**: general (fee levels and platform terms change; re-check).

## 5.10 Early-stage KPIs
- **Principle**: Early KPIs answer three questions: are we growing, do customers stay, how long can we last.
- **Moves**: Pick three or four numbers, one per question; measure weekly; bring the same numbers to every investor meeting.
- **Evidence**: practitioner (the right numbers depend on the model; not a benchmark).
