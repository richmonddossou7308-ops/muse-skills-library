# Chapter 1: Diagnosing a Site That Does Not Convert

## Core Idea
"The site does not sell" has three common causes, and they need different fixes: **not enough relevant traffic**, **an offer that is not clear**, and **blockers between interest and action**. Diagnose with data before changing the site or buying advertising. The site is a bucket: repair the holes before pouring in more water.

## 1.1 The three causes, in order
- **Principle**: Check in this order: traffic (how many people, and the right ones?), offer (do they understand what is sold, for whom, and what to do next?), blockers (what stops a person who is interested?).
- **How it works / sequence**:
  1. Count: visits per month and results per month (enquiries, bookings, orders). Results divided by visits is the conversion rate.
  2. If visits are very few, nothing can be measured: the problem is traffic, not the page.
  3. If visits are reasonable but results are rare, read engagement (bounce, time, pages per session) by channel. Quick exits suggest a confusing offer or the wrong visitors.
  4. If people engage but do not act, look for blockers: no visible next step, a premature or heavy request, weak proof, slow or broken mobile pages, a missing price signal.
- **Moves**: Write the arithmetic into every client report: monthly visits x conversion rate = results; results x close rate x value = revenue. Changing either side of the product is a lever.
- **Evidence**: Practitioner consensus.
- **Trade-off**: A tidy order can hide that two causes coexist. Re-run the order after each fix.
- **Does not hold when**: The business sells something the market does not want. No page work fixes that; go back to the offer and the market (`marketing-mba`).

## 1.2 Where traffic comes from
- **Principle**: Traffic is either paid (advertising) or earned (rankings, organic social, referrals, email). Quality matters more than volume.
- **Moves**: Split every metric by channel. A channel with high volume and no results is a signal about relevance, not a success. Check that the keyword, the promise in the ad or post, and the page agree.
- **Evidence**: Practitioner consensus.
- **Does not hold when**: Traffic is so small that channel splits show noise only; collect more data first or use qualitative checks (1.5).

## 1.3 Engagement and conversion thresholds
- **Principle**: Engagement metrics show whether the offer is understood; thresholds are orientations, not rules.
- **Moves**:
  - Read bounce rate **by channel**: traffic from social feeds is in scrolling mode and bounces more.
  - Read conversion **by device**. A large gap between desktop and mobile points to a poor mobile experience.
  - Read landing pages sorted by **conversion rate**, not only by visits. A page with huge traffic and none of the results is a candidate for rewrite or for stopping the traffic.
  - Use **before and after** comparisons for diagnosing drops, and extend the date range before drawing conclusions from small numbers.
- **Evidence**: Position for the numbers. One practitioner treats a bounce rate above about 60%, a session under about 1.5 minutes and fewer than about 2 pages per session as warning signs; others give different bands. **Unverified** as general standards. Conversion rates of a few percent are often quoted as a decent starting point for a service site and low double digits for the best cases, with strongly diminishing returns; **Unverified**, they vary by sector, traffic quality and what is counted as a result.
- **Trade-off**: Compare yourself with your own history and segments before comparing with outside averages.
- **Does not hold when**: The page is meant to be quick (a contact page, a phone number lookup): a high bounce there can be success. Define the result first.

## 1.4 Locating the drop in a funnel
- **Principle**: Work on the step with the biggest loss, not on the page you like least.
- **How it works / sequence**: Write the steps (landing, product or service page, form or cart, confirmation). Count people at each step. The largest relative drop is the first target. For a shop see [ch07](ch07-e-commerce-product-pages-checkout-and-order-value.md).
- **Moves**: Set alerts on conversion rate so a break (a form that stopped working, a tracking tag lost in an update) is noticed in days, not months. Test the site yourself in a clean browser; your own browser may show a cached version.
- **Evidence**: Practitioner consensus.
- **Does not hold when**: There is no tracking on the steps. Set up event tracking first; do not guess.

## 1.5 Quantitative first, then qualitative
- **Principle**: Numbers show **where** people leave; observation shows **why**.
- **How it works / sequence**: Suspect in analytics (whole site or one section) -> locate by entry page, channel and device -> identify the cause by manual walk-throughs, chat logs and support questions, heatmaps and session recordings (where used lawfully), and short user tests ([ch03](ch03-calls-to-action-forms-trust-and-testing.md)).
- **Moves**: Put a handful of open questions to real customers and to staff who talk to them: why did you choose us, what almost stopped you, what was unclear. Ask a tester who is typically less technical than the team and resembles the real customer what they think the site offers.
- **Evidence**: Practitioner consensus.
- **Trade-off**: Recordings and heatmaps raise privacy and consent questions; check the rules for your market and mask personal data.

## 1.6 Typical blockers (checklist of suspects)
Irrelevant traffic · wrong channel for the intent · benefits and credibility hidden below the fold · call to action too aggressive for the stage, or buried · amateur look on mobile · little proof · slow pages · outdated content · forms that ask too much · a prestige product with no recognised brand and no explanation · the next step is not visible.

## 1.7 Define the conversion rate and the goal
- **Principle**: A conversion rate means something only with a declared denominator and a clear definition of the action counted.
- **Moves**: Divide conversions by visitors and say whether the denominator is sessions or unique users. Write the goal as a metric, a target and a date (for example more mobile orders within a set number of weeks). Segment the funnel by device and source, map it from listing to purchase, and work first on the step with the largest loss. Rank ideas by expected impact and effort and do the cheap, high-impact change first ([ch10](ch10-experiment-design-and-statistics.md)). A funnel shows where people leave, not why: add recordings or interviews for the reason. Typical shop conversion rates are only an order of magnitude; compare with your own history first.
- **Evidence**: general; practitioner for the funnel step.
- **Does not hold when**: Tracking events are missing or inconsistent; set them up first.

## 1.8 Page speed as a blocker
- **Principle**: Slow or unstable pages lose visitors before any copy is read, so fix loading before testing words.
- **How it works**: A public web-performance standard (snapshot 2026-12-04; re-check the current definition) calls loading good at a largest contentful paint within 2.5 seconds, an interaction-to-next-paint within 200 milliseconds and a cumulative layout shift within 0.1, measured at the 75th percentile of loads, separately for mobile and desktop.
- **Moves**: Check mobile first, since much discovery traffic comes from phones. Published studies link faster mobile pages with more conversions, but they come from vendors that sell speed, so they indicate direction, not a result to promise; measure your own pages with a before-and-after comparison.
- **Evidence**: primary-source for the thresholds; vendor-benchmark for the link to conversion.
- **Risk**: Heavy tracking or replay scripts slow pages. *Safe alternative*: sample a share of sessions and re-check load metrics after each new script.

## Common Mistakes
- Buying advertising before checking analytics and whether the next step is visible.
- Judging conversion on very few visits.
- Averaging all channels and devices into one number.
- Optimising the home page when the loss is on a campaign landing page.
- Copying an outside benchmark as a target.
- Redesigning the look before understanding why people leave.

## Checklist
- [ ] Result defined and tracked (form, call, booking, order)
- [ ] Monthly visits, results and conversion rate written down
- [ ] Split by channel, device and landing page
- [ ] Largest funnel drop identified
- [ ] Qualitative evidence collected (customers, staff, tester)
- [ ] Cause named as traffic, offer or blocker
- [ ] One change chosen with a measurable expected effect

## Connects To
- [ch02](ch02-offer-clarity-and-landing-page-structure.md) for the offer; [ch03](ch03-calls-to-action-forms-trust-and-testing.md) for blockers and tests; [ch06](ch06-paid-advertising-and-measuring-return.md) for paid traffic economics.
- `ux-ui-expert` ch41 (results-driven audit) and ch10 (measuring impact) for audit method; `scientific-thinking` for small numbers and evidence.
