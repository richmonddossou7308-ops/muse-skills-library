# Chapter 8: Retention, Segmentation and Store Automation

## Purpose
Repeat purchases are often cheaper than new customers. This chapter covers segmentation by value, repeat-rate benchmarks and the rules for store automation. Messages to customers are subject to consent and advertising rules: dated theory for Italy and the EU, snapshot 2026-12-04; verify the current text. Sections 8.7 to 8.9 cover lifecycle messages, recovery flows and product clustering.

## 8.1 Calibrate RFM to the sector
- **Principle**: Segmenting by recency, frequency and monetary value works only with thresholds calibrated to the sector; in high-frequency businesses a recency of 90 days already means churn.
- **How it works**: Same method, different thresholds. Illustrative actions: leave recent, frequent, high-spend customers alone and avoid discounts; reactivate those who used to buy weekly and have not ordered for 30 days; keep one-time low-value buyers on a light sequence.
- **Moves**: Validate segments on a different period before acting.
- **Evidence**: general (examples, not measured results).
- **Trade-off**: Targeting precision against complexity.
- **Does not hold when**: Very few customers or one-off purchase categories.
- **Use in a peak**: Exclude the best customers from paid retargeting, so the budget does not reach people who would buy anyway; send at-risk customers a stronger incentive with a single, clear call to action. Thresholds must be set on your own data. Evidence: general.

## 8.2 Repeat purchase: own cohorts first
- **Principle**: Repurchase rates vary a lot by category, so external benchmarks serve only comparison with your own cohort data.
- **Moves**: Segment repeat rates by category and acquisition cohort and set targets from your own history.
- **Evidence**: vendor-benchmark (secondhand, not reproduced; verify before use).

## 8.3 Automation: when and how
- **Principle**: Automate a task when it repeats, follows a clear rule and carries a low cost of error; not because it is possible. Store workflows are built from a trigger (event), conditions (checks on data) and actions (what the flow does or sends).
- **Moves**: Test automations that touch customers, discounts or money with test orders; customer-facing messages need the right consent before going live.
- **Evidence**: general; platform-statement.
- **Does not hold when**: Rare tasks or high cost of error; keep a person in the loop.
- **Pick the first automations**: For a week, log the team's repeated tasks and rank them by frequency, time and error risk. Start with frequent, low-risk internal tasks such as tagging and internal alerts, and enable internal automations before customer-facing ones. Start from an existing template, simulate with a test order, test each flow end to end, and write down what it does and when it runs, so its purpose is still clear months later. Evidence: general; platform-statement (plan-level availability and usage limits change).
- **Risk**: Enabling a customer-facing or money-related automation without a test run. Safe alternative: test order first, consent checked, then enable. Consent requirements are dated theory for Italy and the EU, snapshot 2026-12-04: verify the current text.

## 8.4 Back-in-stock and cart-recovery limits
- **Principle**: Do not promise a "notify me when back in stock" feature until the full loop is tested, since a button may only collect addresses. A cart-recovery flow reaches only checkouts left incomplete for a short window after an email is entered and skips customers who already bought.
- **Moves**: Test end to end with a real address. Judge recovery by extra orders versus a group receiving no message, not opens. Recovery fits only where there is real purchase intent. Where the cause is an unexpected extra cost, a message does not fix it: show costs early (chapter 5).
- **Evidence**: platform-statement; practitioner.
- **Back-in-stock test loop**: Subscribe with your own address on a variant, restock that variant, and check that the email arrives; then check what the store does with the collected addresses. The email must respect the customer's marketing consent. Practitioner reports say a separate app is usually needed, and built-in support was not confirmed on 2026-12-03.
- **What a recovery flow reaches**: Only checkouts that stay incomplete for a short window after an email is entered (one platform documents about ten minutes on 2026-12-03; re-check). It sends nothing to customers who already bought, had a payment error, have no shipping address, entered a phone number, or whose products are unavailable or free without shipping. Expect it to cover only part of your abandoned checkouts and measure the share it actually reaches before judging results. Evidence: platform-statement.
- **Messaging channels and consent**: Collect consent to messaging at checkout, separately from email consent, and make it withdrawable. Messaging platforms restrict unsolicited business messages: contact only people who consented, and use pre-approved templates where the platform requires them outside the active conversation window. Risk: messaging people who never gave their number or consent; safe alternative: explicit opt-in at checkout and an immediate stop on withdrawal. Policies change: check the current policy and consent rules (dated theory, Italy and EU, snapshot 2026-12-04; verify the current text). Evidence: vendor-benchmark (the roughly 70 percent abandonment figure is an aggregate, and many abandoners say they were only browsing).
- **Judge by incrementality**: Keep a control group that gets no message and compare additional paid orders with the cost of messages and returns. A short message that answers the likely doubt (shipping, size) can work better than a discount push. Evidence: practitioner (one store-owner discussion; an unsourced open-rate figure there is not used).

## 8.5 Reading a report
- **Principle**: Every report reviewed in a meeting should end with a decision and a named owner, otherwise it is only a dashboard. Diagnose the cause before moving budget.
- **Evidence**: general.
- **Moves**: If a channel shows many sessions and few sales, first check that tracking parameters are correct and that mobile checkout works, then test a dedicated landing page before reallocating spend.
- **Read the shop as a sequence**: channel, then behaviour, then result: where buyers come from, product views, cart additions, checkout starts, then orders, revenue and average order value. An abandoned cart does not say why, so check device, shipping costs and payment methods. Revenue alone misleads if tracking is incomplete: state which purchases are not measured (ad blockers, refused consent). Evidence: general; platform-statement (event names and parameters depend on the analytics tool).
- **A funnel shows where, never why**: Find the stage with the largest drop, then look for the cause with session recordings, interviews or usability tests. Each stage points to a family of causes to test: after the product view, description quality and technical problems; after add to cart, price comparison; during checkout, step complexity, shipping costs, guest access, slow pages, login errors. Per product, a low add-to-cart rate with many views points to the product page (price, photos, trust); many adds with few purchases point to a later checkout problem. These are hypotheses, confirm with a test. Evidence: platform-statement; practitioner. Tracking set-up belongs to `digital-analytics-and-tracking`.
- **Layers of analysis**: path events first (view to purchase, with currency, value and items), then known checkout friction, then value per order, then real margin; the result is a list of hypotheses ranked by estimated impact.

## 8.6 Mobile app
- **Principle**: A dedicated app pays off mainly with a base of repeat customers, not from traffic alone.
- **Evidence**: general; practitioner (individual testimonies; no official source compares costs and results, and any traffic threshold in discussions is one person's opinion).
- **Moves**: Start from store data: how many customers buy again, what share of traffic is mobile and how it converts, and whether the mobile site is fast. Lighter alternatives are a responsive site, an installable web app, and email or SMS notifications with consent. Before building, measure for a month how many customers would use an app, for example with a survey or a site banner.
- **Does not hold when**: There is already a large base of repeat buyers asking for one.

## 8.7 The basic automation set
- **Principle**: Around the cart, a shop's basic set usually includes a welcome flow, a post-purchase flow with a review request, replenishment for consumable products and reactivation of inactive customers.
- **Moves**: Set replenishment timing from the product's consumption cycle and treat every timing as a hypothesis to test on your own catalogue. Post-purchase messages: an order confirmation with a useful guide, a delivery confirmation with an invitation to share, and a refund notice that asks the reason and offers an alternative. After a peak, run cross-sell, loyalty, subscription and win-back sequences for dynamic segments.
- **Evidence**: general; vendor-benchmark (examples come from one platform's guidance).
- **Trade-off**: More touchpoints against fatigue and unsubscribes.
- **Does not hold when**: There are too few customers to fill the segments.

## 8.8 Abandoned-cart flows in structure
- **Principle**: Recovery is often the most valuable automation for a shop, but when the real cause is an unexpected extra cost, such as shipping revealed late, no email solves it: fix the rule on the site, publish a clear shipping rule on product and cart pages, then build reminders on top.
- **How it works**: Work best as separate flows per stage, with clear exits.
- **Moves**: One flow for "added to cart" and one for "checkout started", filtering the second out of the first. Platform guidance suggests waiting roughly 2 to 4 hours before the first message and 20 to 48 hours before the second, with two or three messages usually enough. Exit anyone who has ordered. Show only the abandoned products with a link back to the cart. Keep the discount for the last message or offer it only to people who have never bought. Start with email only, check results, then add other channels. In a peak use staged timing (first reminder within hours, a second later, a shorter window for post-purchase upsell), test every flow in the weeks before, and do not send promotions to customers with an open support ticket.
- **Evidence**: platform-statement; vendor-benchmark (timings are suggestions, test them on your own data). A published meta-analysis of checkout studies cited by vendors puts abandonment near seven in ten carts: orientation only.
- **Risk**: Automatic emails sent twice, or to people who already bought, because the platform's default emails are still on. Safe alternative: switch off the default emails and set exit conditions.
- **Does not hold when**: Very low volume, where handling each abandoned cart by hand is possible.

## 8.9 Cluster products as well as customers
- **Principle**: Product clustering groups products, not customers, by behaviour: who buys them, what they are bought with, margin, seasonality and returns. Crossing product families with customer segments gives more precise audience lists.
- **How it works**: With k-means each group has a centroid (the mean of its points); assignment and centroid updates alternate and the result is only a local optimum, so repeat with different starts. Choose the number of groups in advance, using measures such as the silhouette coefficient.
- **Moves**: Build a few behavioural product families, give each a different objective and budget, and check the groups with a test like any other segmentation. Dirty data gives meaningless groups, and the definition of similarity is the analyst's choice.
- **Evidence**: general; no vendor guide was found describing this as a platform function (not verified).
- **Does not hold when**: The catalogue is too small for groups to differ.

## Common mistakes
- Using another sector's RFM thresholds.
- Judging recovery messages by opens instead of extra orders.
- Going live with automations that were never run on test orders.

## When NOT to apply
- Before there is a repeat-purchase base to segment.
