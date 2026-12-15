# Chapter 19: Testing Beyond the Page: Email, Outreach, Offers, Pop-ups and Prices

## Core Idea
The rules of [ch10](ch10-experiment-design-and-statistics.md) (hypothesis, one primary metric, sample and duration fixed first, no peeking) apply to every channel, not only to web pages. The channel changes the *unit* (contacts, recipients, carts, customers), the *right metric* (meetings booked, clicks and orders, incremental orders, revenue per user) and the *size of effect you can see*. Small lists and small outreach batches mostly show noise; the honest response is larger changes, more cycles and reading the replies. Tool and copy detail stay with `copywriting-and-email-marketing` and `digital-analytics-and-tracking`.

## 19.1 Test design checklist for any channel
- **Principle**: Decide the parameters before the start: hypothesis, primary metric, smallest effect worth detecting, sample size and duration, with recipients or visitors assigned at random.
- **How it works**: A rough approximation for a conversion test: per variant, about 16 times p(1 - p) divided by the squared minimum effect, where p is the baseline rate; the general form for a continuous measure is about 16 times the variance divided by the squared effect. Both are approximations: use a calculator for real decisions ([ch10](ch10-experiment-design-and-statistics.md) 10.5).
- **Moves**:
  - Peeking is the commonest error: stopping at the first significant look inflates false positives well above the declared level (figure and worked example in [ch10](ch10-experiment-design-and-statistics.md) 10.5). Fix the sample in advance, or use sequential methods with checkpoints set beforehand, or a Bayesian method.
  - With several variants the chance of at least one false positive is 1 - (1 - a)^m for m independent comparisons at level a. The simplest correction divides the threshold by m; it is conservative and needs more visitors. Correlated variants need another approach.
  - Read by a fixed procedure: planned sample reached, one primary metric, corrected threshold. "Almost significant" is not a win; testing many metrics is another form of multiple comparisons. With little traffic, test one variant against the control; failing to reach significance is a valid outcome.
  - Segments are planned before the test: a variant that loses overall can win in a subgroup, and segments chosen afterwards produce false findings.
- **Evidence**: primary-source for the stopping illustration and the arithmetic of comparisons; general for the procedure.
- **Does not hold when**: The audience is a handful of named accounts; then read the conversations instead of the percentages.

## 19.2 Tests that do not need a test tool
- **Principle**: An A/B test chooses the best of the variants you give it; it cannot find the option you did not try, so the quality of the ideas matters more than the tool.
- **Moves**: Find the cause before testing solutions: watch recordings and run a small usability test, then test two or three fixes that target that cause. Fix obvious usability problems first. On a small store with little traffic, test larger changes and confirm with qualitative data; a clear winner on few sessions can be noise. For the inconsistent visitor and conversion thresholds quoted by different sources (sources disagree, neither is a standard) see [ch10](ch10-experiment-design-and-statistics.md) 10.12: fix the threshold and run length before starting and compute your own sample.
- **Choosing a tool**: use stable criteria, not brand: who builds the variants (visually or in code), the conversion goal defined before launch, your traffic against what the test needs, and privacy and consent (does it set identifiers that need consent?). Features and prices change; check when you choose.
- **Evidence**: primary-source and platform-statement for the principle and the suggested thresholds; general for the criteria.

## 19.3 Email send time and frequency
- **Principle**: No open source identifies a universal best day or hour; any quoted "best day" is unverified. Regularity and gradual volume growth matter more than a magic hour.
- **Moves**: Start from a hypothesis tied to the audience (professionals on a weekday morning, consumers in the evening), then compare two options on half the list each across several sends, changing one variable at a time. Judge on clicks and purchases, not opens: some mailbox privacy features preload content, so opens are unreliable.
- **Frequency**: Judge a change on its overall effect. Engagement can fall before unsubscribes rise; watch total weekly clicks rather than clicks per email, and split by mailbox provider to see whether reputation is involved. Compare a control group kept at the old rhythm with a group moved to the new one, rather than changing everyone.
- **Small lists**: on a small list a difference between variants is usually noise; read the replies and change the message, and test only when each variant gets enough sends, decided in advance.
- **Evidence**: platform-statement for the sending-rhythm advice; practitioner for the frequency method; general for the test design. No thresholds are established.

## 19.4 Offer tests in recovery and win-back flows
- **Principle**: Test offers with random groups of equal size, a written hypothesis and a fixed period, and judge by orders and revenue per recipient, not by opens.
- **Moves**: Split abandoned carts randomly (no incentive, a percentage discount, free shipping), fix the duration, change one variable, start from the no-discount variant, and keep a discount for a small group to see whether it adds sales or only moves sales that would have happened anyway. Practitioner advice; small samples do not support solid conclusions.
- **Win-back timing**: define a lapsed customer by the product's own purchase cycle, not a fixed day count: if customers typically return every few weeks, waiting twice as long means the customer is already lost. Aim at re-activating and keeping, not at one return. Prefer new value (a feature, a result) over discounts ([ch11](ch11-activation-retention-and-product-led-growth.md) 11.10).
- **Evidence**: practitioner; the lapse method is common practice, not a measured benchmark.

## 19.5 Discount pop-ups as experiments
- **Principle**: A discount pop-up is judged by orders, margin and useful sign-ups, not by the number of emails collected. More sign-ups do not mean more profit if new subscribers use the discount on purchases they would have made anyway.
- **Moves**: Show it to half the traffic and not to the other half; compare orders, margin and sign-up quality. Test timing (on entry, after scroll, on exit), offer (discount, free shipping, content) and wording; on mobile check that it is easy to close and does not hide content. Your own previous period is the only useful baseline for the sign-up rate; no reliable sector figure was found. See also [ch15](ch15-shop-pages-checkout-and-offer-audit.md) 15.8.
- **Evidence**: general; practitioner for the margin risk.
- **Risk**: Discounts given to buyers who would have bought anyway. *Safe alternative*: limit the offer and compare incremental orders with a control group.
- **Regulated topic** (consent for email capture, Italy/EU, snapshot 2026-12-04): verify the current text.

## 19.6 Outbound outreach as an experiment
- **Principle**: Outbound scales through experiments: one declared hypothesis (a new message for one segment), a sufficient sample, one variable at a time, measured on meetings booked rather than on replies alone.
- **How it works**: Small tests detect only large differences. With a low baseline response rate, a test of about a hundred contacts per variant reveals only big jumps; smaller expected differences need several hundred per variant. Below about a hundred per group do not run a quantitative test: read the quality of the replies or accumulate more weekly cycles. These numbers come from one vendor's assumptions about baseline, power and confidence: recompute with your own and note that other vendors suggest different minimums.
- **Moves**: Estimate the smallest difference worth detecting and the sample it needs before testing. Do not pick a winner after one week or stop early on a difference; fix end date and success metric first; do not trust a difference in reply rate if meetings booked do not move with it. Once an experiment shows a result, formalise the process, assign people to lists and messages and let the CRM keep the count. For replacing a direct call request with a qualification form, see [ch14](ch14-single-action-landing-pages.md) 14.12.
- **Evidence**: vendor-benchmark for the sample figures; general for the method.
- **Regulated topic** (prospecting, consent, data protection, Italy/EU, snapshot 2026-12-04): verify the current text.

## 19.7 Ad and hook tests
- **Principle**: An ad test changes one thing, starts from a written hypothesis (for example a numeric headline will raise click-through rate), and sets sample size and duration from expected volume, not from the calendar.
- **Moves**: Track a downstream signal (add to cart, purchase) next to click-through and hook rate: at small budgets clickbait can win the early metric. Change one variable (hook, format, timing) and observe a full cycle before deciding; treat a single person's opinion as a hypothesis. See [ch13](ch13-budget-break-even-and-scaling-paid-spend.md) 13.9 for judging by quality.
- **Evidence**: practitioner; early metrics are only indicative at small budgets.

## 19.8 Price tests carry real costs
- **Principle**: A price A/B test shows two prices to random groups at the same time; it has real costs and needs planning. Test the page and the message before the price.
- **Moves**: Fix the sample before starting; run at least two billing cycles for subscriptions; change one variable; assign users by lawful criteria such as region or randomisation; measure revenue per user and costs such as support, not only conversion. Where possible compare different plans instead of the same product at two prices.
- **Evidence**: vendor-benchmark (two vendor articles and a forum thread); some forum answers were promotional and are not used.
- **Risk**: Showing different prices to customers who can compare them can feel deceptive, and buyers on the test price may need migration or a refund. *Safe alternative*: test plans or messages rather than the same product at two prices.
- **Regulated topic** (price display, consumer rules, Italy/EU, snapshot 2026-12-04): consult a professional and verify the current text.

## 19.9 Personalisation and funnel changes
- **Principle**: Personalisation begins with two simple segments (new versus returning, or country) and a single change, measured like any other test. A survey linking personalisation to higher spend reports perception, not cause.
- **Moves**: Change one thing, for example a welcome banner for returning visitors, and test it. An active funnel improves faster by finding its biggest loss and testing one change at a time than by a full rebuild: do not change title, offer and price together. Each test needs enough traffic at that step. A multi-stage automated funnel is a chain of stages, each with an entry and an exit condition; build one path first, measure the pass-through rate between each pair of stages, add a stage only when the link before it converts, and route contacts by what they open, click or buy. Stage-rate product: 9.9.
- **Evidence**: general; the stage names are a common pattern, not a tested template.

## 19.10 Ad-test mechanics: split tests, explore versus exploit, concepts per ad set
- **Principle**: A test is valid only if it changes one variable and compares audiences that do not overlap; split testing assigns people to separate groups so the comparison is clean.
- **Moves**:
  - Test one variable at a time (audience, delivery optimisation, placement, creative or budget). Before starting fix the confidence level, the efficiency metric (for example the lowest cost per action) and the attribution model; a platform guide describes creative tests with two to seven cells, each with one ad. Mechanics may change: re-check the current documentation.
  - Balance **exploring** new concepts with **exploiting** winners: keep a share of the budget for new concepts and use the rest to iterate on proven ones with trend and segment data; decide the split by reviewing results over several days. The right split depends on budget and conversion volume.
  - Test in a separate campaign from the one that scales, with one concept per ad set and two or three executions inside; shared budgets can concentrate spend on early favourites (one practitioner's account: verify on the current platform). Decide the test budget in advance, for example a multiple of the target cost per acquisition, and judge at that point, not on the first day. A fixed budget spread across many creatives can leave most at zero: fewer variants per ad group is one option.
  - Write down why you think an ad won before making variants, otherwise you copy the surface instead of the idea. Keep the offer and main footage fixed and change only the opening: several openings on the same body footage are a cheap way to test hooks, and views, clicks and conversions decide which stays. Larger tests of clearly different concepts teach more than many small changes; test the angle before the hook.
  - Early vs downstream signal: 19.7. Do not switch off an ad after a few hours; keep audience and budget equal and wait for enough conversions. The path from ad to sale has at least four steps (attention in the feed, click, landing page, action), so the page deserves the same care as the creative and must repeat the ad's offer ([ch02](ch02-offer-clarity-and-landing-page-structure.md) 2.4).
- **Evidence**: platform-statement for the split-test rules; practitioner for the exploration share, budget rule and creative method (opinions; single-variable tests need enough volume to read).
- **Sources disagree:** whether to test creatives under low or high budgets; no source settles it. Decide the budget and threshold in advance and read early results as signals.

## Common Mistakes
- Stopping a test at the first favourable peak.
- Reading opens instead of clicks and orders.
- Calling a winner on a few hundred contacts.
- Judging a discount by sign-ups, not incremental orders.
- Testing the same product at two visible prices.
- Many variants and many metrics with no correction.
- Letting the tool decide the question.

## Checklist
- [ ] Hypothesis, primary metric, smallest effect, sample, duration, assignment written
- [ ] Correction planned if more than two variants
- [ ] Segments planned before the test
- [ ] Email: one variable, clicks and orders as metrics, control kept
- [ ] Offer or pop-up tests include a no-incentive control
- [ ] Outreach: meetings booked as metric; sample against baseline
- [ ] Price tests reviewed for fairness and legal rules

## Connects To
- [ch10](ch10-experiment-design-and-statistics.md), [ch17](ch17-small-site-testing-and-turning-findings-into-decisions.md), [ch18](ch18-validating-demand-fit-and-early-traction.md), [ch15](ch15-shop-pages-checkout-and-offer-audit.md), [ch11](ch11-activation-retention-and-product-led-growth.md).
- `copywriting-and-email-marketing` for email craft and programmes; `digital-analytics-and-tracking` for test tooling and consent; `pricing-and-sales-negotiation` for price setting; `scientific-thinking` for statistics.
