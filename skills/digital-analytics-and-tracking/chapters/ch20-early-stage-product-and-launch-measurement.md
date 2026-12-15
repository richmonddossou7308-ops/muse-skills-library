# Chapter 20: Early-Stage Product and Launch Measurement

## Purpose
How to measure a new product, a validation test or a launch with few customers: which channels pay, whether the fit is real, how to read a smoke test, how to see churn coming and how to read a launch against a sensible baseline. Activation and time to value are in 11.1, retention curves in 11.9, KPI design in chapter 17. All numeric thresholds here are practitioner or vendor suggestions: set your own from data (snapshot 2026-12-04).

## 20.1 Compare channels on cost per paying customer

**Principle.** Compare acquisition channels on the same criterion, cost per paying customer, not cost per click; separate paid from organic.

**How it works.** For each channel track cost, visitors, sign-ups, activated users and paying customers in one place. A blended average that includes organic users hides whether paid campaigns work; acquisition cost tends to rise as the audience grows. Customer lifetime value is based on net contribution margin, not revenue, and it caps what you can pay to acquire a customer. A channel is worth using only if acquiring a customer costs less than the customer is worth and the volume can be repeated; founders tend to underestimate acquisition cost, so count every cost (19.3). Be sceptical of referral sources where many share but the real effect is small. Benchmarks for the ratio come from software guides and vary by sector.

**Moves.**
- Compute acquisition cost by channel, then compare with margin-based lifetime value by source and segment before scaling spend.
- Add a channel or stage only when you have data for it: a ten-step funnel built on twenty customers is noise.

**Evidence.** general; practitioner (paid versus organic, rising cost with audience; numeric examples in the sources are illustrative).

**Trade-off.** Per-channel tracking costs setup time and avoids funding the wrong channel.

**Does not hold when.** A channel has too few data points to compare; treat it as an exploration.

## 20.2 Cohorts by source, and the weakest step first

**Principle.** Cohort analysis by sign-up period and segmentation by source show whether the business is changing and who the real audience is; the weakest step is fixed before more traffic is bought.

**How it works.** Group customers by sign-up period and follow the share of each group completing key actions (starting a trial, paying). Stable percentages across cohorts mean nothing important has changed; a sudden shift is worth investigating. Segment by source (for example, by search keyword) to see which audience converts, and track activation at 7, 14 and 30 days. Before scaling traffic, read the ratio between visits, sign-ups and answers to learn which step is weak, then fix the offer, the form or the follow-up first.

**Moves.**
- Build one table: cohort, source, activation at 7/14/30 days, payment.
- Decide before launch what to track, and read decision-supporting numbers (sign-ups, demo requests, purchases) rather than raw views (17.4).

**Evidence.** general.

**Does not hold when.** Customer counts are tiny; read individual cases and interview.

## 20.3 A fit survey, and its limits

**Principle.** Fit can be probed with a survey of returning users asking how disappointed they would be if the product disappeared.

**How it works.** Survey users who came back at least once. A share above roughly 40 percent answering "very disappointed" is commonly read as a fit signal; the author of the rule places it between about 35 and 45 percent, so it is fuzzy. Aim for at least about 30 answers and look for a pattern among the 10 to 20 "very disappointed" respondents. Asking about the desire for a solution in general, rather than about your product, gives false positives.

**Moves.**
- Ask returning users only; read the open answers of the strongest group first.
- Repeat on later cohorts to see movement, not a single number.

**Evidence.** practitioner (threshold from one practitioner's method).

**Risk and safe alternative.** Treating one pass over the threshold as proof of fit: repeat on a new cohort and cross-check with retention (11.9).

**Does not hold when.** Fewer than a few dozen returning users exist; use interviews.

## 20.4 Reading a smoke test

**Principle.** Read the results of a demand test against a threshold fixed in advance, in the order ad, page, offer.

**How it works.** Look first at the click-through rate on the ad, then at the bounce rate (a very high bounce suggests visitors do not find what they expected), then at conversion. Above the threshold, move to a harder test or a first product; close to it, change the headline, the call to action or the channel; well below it, rethink positioning, audience or concept. Interview some of the people who signed up. Tactics such as countdown timers and social proof can raise conversion without proving demand; followers overstate interest; a sign-up is not a purchase; with a few hundred visitors, a handful of sign-ups shifts the rate by several points. The threshold suggestions in vendor material are benchmarks to adapt, not targets.

**Moves.**
- Write the thresholds and the next step for each outcome before the test begins.
- Count a stronger action (payment, deposit, booked call) separately from sign-ups.

**Evidence.** vendor-benchmark (thresholds); general (reading order).

**Does not hold when.** Traffic is too small for rates to be stable (1.4).

## 20.5 Seeing churn early

**Principle.** Churn can be anticipated from product usage while there is still time to act, and a churn signal is useful only if it would have flagged past cancellations with enough lead time.

**How it works.** Choose three to five leading indicators specific to the product, such as depth of feature use rather than plain logins. Compare each customer with their own baseline (for example a drop below half of their recent average in a core action) and pass a short list each week to a person who acts. Back-test the rule on the previous year's cancellations and count how many it would have flagged early; if few, the indicators are wrong. The lead time needed depends on your renewal cycle. A cohort retention curve that flattens after a period shows a core group is staying, and the work is to find what they share; a curve that keeps falling shows no retention point yet (11.9). Read curves per cohort and segment, because a flat average can hide a falling segment. Thresholds from individual practitioners are to be tested on your own data.

**Moves.**
- Write the rule, back-test it, assign the weekly list to a person.
- Compare what retained users do in the first days with what churned users do (11.1).

**Evidence.** practitioner (usage signals); general (back-test, curve reading).

**Risk and safe alternative.** A prediction that nobody acts on is useless: name an owner for the list.

**Does not hold when.** Contract terms fix the exit date; then watch the renewal window (11.2).

## 20.6 Reading a launch against a baseline

**Principle.** Compare post-launch sales with a baseline average over a longer period, not with the launch peak, and read retention by segment rather than for everyone at once.

**How it works.** A longer average (one practitioner suggests 60 days) is the baseline; the length is a choice, not a standard. Launching to everyone tends to give lower retention than launching to a chosen segment (vendor observation), so segment the audience, compare retention curves and send the next step first to the segments with the best curves; this needs enough users in each segment. Build the launch dashboard per channel: subscribers by source, clicks per email, sales-page visits, purchases and refunds. Email opens are unreliable (15.2), so judge email on clicks, replies and downstream sales, and send reminders to people who clicked, not to people who "opened". Tag each link with source, medium and campaign in one lowercase convention (2.4).

**Moves.**
- Fix the baseline window and the dashboard before launch.
- Review on a date fixed in advance (13.6).

**Evidence.** practitioner (baseline length, dashboard); vendor-benchmark (segment launch); platform-statement (campaign parameters, case-sensitive, from analytics documentation, snapshot 2026-12-04).

**Does not hold when.** The launch is a one-off with no repeat; archive the final figures anyway.

## Checklist
1. Cost per paying customer by channel, paid separate from organic.
2. Cohort table by source; weakest step identified before spend.
3. Fit survey on returning users only, read as a signal.
4. Smoke-test thresholds written before the test, read ad, page, offer.
5. Churn rule back-tested and owned.
6. Launch baseline and dashboard fixed in advance.

## Handoffs
- Activation, churn, lifetime value: chapter 11. Experiments: chapter 12. KPI design: chapter 17.
- Product strategy and validation method: `marketing-mba`, `behavior-and-decision-science`.
