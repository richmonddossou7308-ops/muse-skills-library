# Chapter 14: Store KPIs, Promotions and Funnel Reading

## Purpose
How to define and read the core numbers of an online shop or a small business site: conversion, order value, acquisition cost, margin, efficiency ratios, funnel steps and promotion periods. Event wiring is in chapter 4; credit versus cause is in chapter 7; break-even and campaign economics are in 8.6 and in `paid-media-management`. Tool definitions and menus change (snapshot 2026-12-04).

## 14.1 Write every metric definition once

**Principle.** A metric is any measurable figure; a KPI is a metric chosen to track one objective. Each KPI gets a one-line written definition, and every report uses that line.

**How it works.** Platform guides define the core store ratios as follows: conversion rate is completed purchases divided by sessions (or by visitors, stated); average order value is gross sales minus discounts, divided by orders, usually before tax, shipping and later adjustments; customer acquisition cost is total sales and marketing cost divided by new customers; return on ad spend is revenue attributed to ads divided by ad spend; gross margin is net sales minus cost of goods sold, divided by net sales; lifetime value is order value times frequency times lifespan, with a margin-based version. Other useful indicators are contribution margin, repurchase rate and return rate. Tools differ on the edges (before or after shipping and tax, whether acquisition cost counts all spend or only advertising), so two reports with the same metric name can disagree without error. Average order value is read next to the median, because a few very large orders lift the mean.

**Moves.**
- Keep a definitions sheet: name, formula, basis (tax, shipping, discounts, returns), source, owner.
- Compare periods or channels only when the definitions match; state the basis at the top of the report.
- Define acquisition cost on new customers, not on orders, and say whether it covers all spend or advertising only.
- Read conversion rate, order value and profit per order in the same view before deciding.

**Evidence.** platform-statement (definitions from commerce-platform guides; re-check, they differ between tools). Sources disagree: the efficiency ratio (total revenue divided by total marketing spend, see 7.3) is defined in one guide with revenue and in another source with contribution margin in the numerator, and one guide cites a healthy range that it says to adapt to margin and stage; fix one definition before comparing periods and treat any range as context.

**Trade-off.** A definitions sheet costs an hour and removes most later arguments.

**Does not hold when.** The business model is not a shop (subscription, marketplace, services); take the business metrics of that model (chapter 11).

## 14.2 Read KPIs together: revenue is three levers

**Principle.** Revenue equals sessions times conversion rate times average order value, and a drop is traced to one of the three before anything is changed.

**How it works.** Compute the three factors for each period and compare them; the one that moved points to traffic, page or offer, and basket composition. No single KPI decides: a low conversion rate does not say why, order value means little without profit per order beside it, and a high return on ad spend on a thin margin can still lose money. A high cart-abandonment figure tells where to look, not that the shop is failing. Before judging a product or channel, count all its costs (goods, fees, shipping, advertising, returns): practitioners report products that looked good on revenue turning out mediocre once everything was counted.

**Moves.**
- Put sessions, conversion rate, order value and profit per order for the same periods in one sheet with the same definitions.
- Compare ad return with the break-even from margin (8.6), not with a sector figure.
- Compare channels on the same indicators (visits, conversions, revenue, cost) within the same shop, each rate against its own history; external averages are context only and vary widely between studies.

**Evidence.** general; practitioner (the product example). No open benchmark was found for social or email channels, so such values stay unverified.

**Trade-off.** Reading metrics jointly is slower than reading one headline number and prevents wrong decisions.

**Does not hold when.** Volume is too small for rates to be stable; read counts and cases.

## 14.3 KPI governance: target, owner, review date

**Principle.** A short list of KPIs, each with a target, an owner, a source and a review date, is easier to act on than a long list.

**How it works.** Separate guide metrics, which you can move immediately (demo requests, add-to-cart), from result metrics, which follow (revenue, margin), and give each a data source and a reporting frequency. A funnel model locates drop-offs, but stages influence each other, so an isolated stage metric can mislead. A vendor suggests fewer than about ten KPIs, with alerts reviewed daily, the funnel weekly, and margin and acquisition cost monthly: adapt to the team. Reports open with business impact (revenue, contacts, conversions) before platform metrics; vanity metrics (followers, likes, isolated views) do not show whether a goal is reached, although whether a metric is vanity depends on the goal. Choose three to five indicators per goal; write the question the business needs answered (how much is sold at what margin, where orders come from, where customers leave, who buys again) and check the dashboard answers it.

**Moves.**
- For every KPI write: target, owner, source, frequency, review date.
- Review on a fixed schedule; do not add a metric without removing one.
- Open each report with the business result, then the platform metrics that explain it.

**Evidence.** general; vendor-benchmark (review frequencies and the count of KPIs); practitioner (guide versus result metrics).

**Does not hold when.** The activity is exploratory and no decision is defined yet; label it exploration (13.5).

## 14.4 Reading the purchase path and the ad funnel stage by stage

**Principle.** Count the people reaching each step, find the step where the step-to-step rate collapses, then use session evidence to learn why.

**How it works.** The purchase path is cart, checkout start, purchase; the ad funnel is impressions, clicks, product views, add-to-cart, checkout, purchase. Each loss usually has a different cause: many clicks with few product views points to the landing page or the wrong audience; many carts with few checkouts points to cart friction (hidden total cost, forced account, form length, missing trust signals). Counts show where the loss is, not why: the reason comes from recordings, interviews or tests with real people (12.6). Each funnel step has one expected action and one event that records it; a landing, checkout, bump, upsell and thank-you sequence is read only if each step has its event.

**Moves.**
- Write for each step: the expected action, the event, how it was verified.
- Fix the stage that collapses first; do not tune later stages while an earlier one leaks.
- Judge a quiz or similar lead tool by starts, completions, emails left and whether quiz takers convert better than others over the same period; if no difference appears after a month, it occupies space without paying for itself.

**Evidence.** general. Forum opinions on quiz results are not measurements.

**Trade-off.** A fine funnel needs more events to maintain.

**Does not hold when.** Traffic is too low for step rates to be read; use recordings and interviews.

## 14.5 Measuring a promotion period

**Principle.** Without a controlled test, a promotion's effect is an estimate; judge it against a normal period and label any uplift as an estimate.

**How it works.** In three steps: base numbers (revenue, orders, average order value, margin after product, shipping and fulfilment costs), customer mix (new versus returning buyers), and a comparison week from a normal period. Then check whether sales fall afterwards, which may mean demand was brought forward. Discounts given to customers who would have bought anyway cut margin without adding sales, which is why new and returning buyers are measured separately. A promotion is measurable when each promotion view or click is sent as an event with promotion identifier, name, creative name and slot, and when the purchase event carries the transaction identifier, value, currency, items and the coupon used; on a test order, check the coupon and the transaction identifier arrive. Sales from an email flow are attributed with consistent campaign tags (chapter 15) and by reading orders from the store's own system, so that no single report decides.

**Moves.**
- Compare orders in analytics with the order list; where they differ, fix the tag before trusting either.
- Record the coupon or promotion identifier on every purchase and on every order in the store system.
- Keep the post-promotion weeks in the comparison.

**Evidence.** practitioner (the three-step method, merchant testimonies); general; platform-statement (promotion event fields; names change across versions, check the current specification).

**Does not hold when.** A holdout or split was run; then the test result replaces the estimate (7.4, 12.3).

## 14.6 Payment methods, listing pages, peak periods and borrowed results

**Principle.** Decide with your own store data: market averages, vendor case studies and thin comparisons do not transfer.

**How it works.** Payment-method data is comparable only with the same definition and period; shares in vendor material come from other sources and are not benchmarks for one shop. Start from what your customers already pay with, compare each method's fees with margins, and monitor checkout abandonment and failed payments by method. A listing page is judged by the rate from product-list view to product view and by filter use: if filters are rarely used and bounce is high the right filters are probably missing. Micro conversions (product view, add to cart, checkout start, newsletter, wishlist) give frequent data when purchases are few and the purchase rate is unstable: compare the rate at each step, while the purchase stays the macro goal; the distinction is industry usage, not a standard. Before a peak period analytics should decide where to act: compare acquisition by channel with a normal period or last year, read product-level revenue and quantity and the view-to-purchase ratio to find pages that need work, look for abandonment at one step (a shipping cost revealed late points to price transparency) and check stock, mobile experience and payment options, after confirming tracking is correct (4.4). A promotion's acquisition cost is corrected for returns, cost of goods, logistics and discounts: a large promotion can lose money while a curated one with the same spend earns; reconcile analytics with orders, normalise the campaign parameters and resolve identities across devices before any modelling. A single merchant's large conversion gain or a striking vendor case carries selection effects: test the feature on your own traffic with a before-and-after comparison or a split test. Conversion benchmarks from forums and marketing posts are contradictory or unsourced: compare with your own history, and check method, sample size and source of any claim of the form "we analysed N stores". If conversion is far below usual, look at checkout before buying more traffic. Write down each change with the metric it should move and compare after an adequate period, otherwise improvement cannot be told from chance.

**Moves.**
- Review the same short set each period: sessions, conversion rate, order value, acquisition cost, repeat rate, margin after product, shipping and fees (14.1).
- Log each change with its expected metric and direction.
- Before a peak, list the five checks above and who owns each.

**Evidence.** general (own history, selection effects, change log); platform-statement (payment data definitions); vendor-benchmark (peak-period method: no figures used); practitioner (benchmarks contradict).

**Trade-off.** Own-history comparison needs a period of data and is the only fair one.

**Does not hold when.** The shop is new and has no history; label early numbers as a baseline.

## Handoffs
- Events and purchase integrity: chapter 4. Break-even and campaign statement: 8.6. Credit versus cause: chapter 7. Lifetime value and payback: chapter 11.
- Improving the page or the offer: `conversion-and-paid-growth`. Campaign economics: `paid-media-management`.
