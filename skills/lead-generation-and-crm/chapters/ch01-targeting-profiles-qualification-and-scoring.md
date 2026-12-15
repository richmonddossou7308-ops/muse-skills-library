# Chapter 1: Targeting, Profiles, Qualification and Scoring

## Purpose
Decide who is worth pursuing before any tool, form or message exists. Most weak lead generation is a targeting problem that tools then amplify. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general.

## 1.1 Choosing segments
- **Principle**: Candidate segments are better chosen by explicit criteria than by the size of the market: problem size, budget, ease of reaching the decision-maker, competition, fit with the offer, length of the sales cycle.
- **How it works**: Put candidate segments in a table, score each criterion, start with one or two segments rather than ten. A smaller segment that is reachable, has an urgent problem and a single decision-maker often yields meetings sooner than the largest theoretical market.
- **Moves**: Anchor scores to won deals when they exist; without customers, treat scores as hypotheses to test with conversations. Test the chosen segment on a small batch (tens, not thousands) before committing budget.
- **Evidence**: General.
- **Trade-off**: Criteria and weights are the team's choice; the method gives no universal ranking, and a small batch only reveals large differences.
- **Does not hold when**: There is no way to reach the segment at all; reachability then outranks every other score.

## 1.2 Ideal customer profile versus buyer persona
- **Principle**: The ideal customer profile (ICP) describes the *company* that fits the product best and delivers the most value over time; the buyer persona describes the *person* inside it who decides or influences. They are different tools.
- **How it works**: Start from the best existing customers (most value, longest stay, most referrals), not the largest. List what they share, compare with customers who left, and write attributes such as industry, size, geography, technologies in use, budget and the problem solved. Add **negative criteria**: traits that exclude a company.
- **Moves**: Turn the profile into a scoring scheme in the CRM and review it on a regular cycle. Pick contacts by their role in the problem, not by job title.
- **Evidence**: General; one vendor guide treats a profile untouched for about half a year as probably outdated (vendor-benchmark, re-check against your data).
- **Trade-off**: A tight profile excludes some buyers who would have bought; a loose one makes sales chase out-of-profile leads.
- **Does not hold when**: There are no customers yet. Write the profile as a hypothesis and revise it after the first deals.

## 1.3 Write the target before opening any tool
- **Principle**: A prospect list starts from a written definition (sector, area, size, role). Each extracted field must justify its place; fewer personal fields means fewer data-protection obligations (see [ch08](ch08-data-protection-and-consent-basics.md)).
- **Moves**: Run any collector or enrichment with a low result limit, inspect a handful of rows by hand, and scale only when the sample matches the profile. Contact-finding and filter tools give estimates (a "probably valid" address may be wrong, people change jobs), so a small curated list beats a large unverified one. Check an exported list by hand before importing it.
- **Evidence**: General.
- **Trade-off**: Manual checking costs time; skipping it costs sender reputation and trust.
- **Does not hold when**: The list comes from a customer database you already own and keep clean.

## 1.4 Qualification as a small scorecard
- **Principle**: "Qualified" must be defined in writing before leads are counted. Qualification trades volume for quality.
- **How it works**: Choose criteria for your own product, starting from the profile of your best customers. Each criterion is an open question to investigate, not a gate recited in a call. Use a short scorecard of measurable criteria, each marked yes, maybe or no; exit the funnel when an essential criterion fails.
- **Moves**: BANT (budget, authority, need, timeline) works as a conversation guide, not a checklist: ask how the client spends on similar solutions rather than "what is your budget", identify who influences the decision, record each answer as qualified, partly known or unknown, and revisit it across the cycle. Record a non-qualifying prospect with a clear label and stop chasing; it is still data.
- **Evidence**: General.
- **Trade-off**: More filtering means fewer but better-fitting requests; too little fills the calendar with unfit prospects. Choose the level by what an hour of your time costs, and measure fit after the calls.
- **Does not hold when**: The deal is so small or the cycle so short that a qualification step costs more than the call.

## 1.5 Lead scoring
- **Principle**: A score ranks which contacts enter the pipeline and who is contacted first. It reflects interest, fit with the target, and likelihood to buy.
- **How it works**: Separate **fit** (explicit attributes: role, company, sector, form answers) from **behaviour** (implicit: clicks, visits to the pricing page, demo requests, replies). Keep to a handful of signals. Subtract points for spam signals, free email domains in B2B, or falling activity. Let scores **decay** and cap repeated low-value events so old or repeated activity does not inflate a contact.
- **Moves**: Weight actions close to a purchase decision (viewing prices) above passive ones (a download). Calibrate point values by comparing each action's close rate with the overall close rate; agree the hand-over threshold with sales, because a score alone is not actionable. Store scores, preferences and delays as contact data so automations can use them.
- **Evidence**: Platform-statement (scoring guidance), general.
- **Trade-off**: A richer model is harder to explain and maintain; a simple one is easier to trust.
- **Does not hold when**: Volume is too low to calibrate; use a plain rule (for example "asked for a call") until data accumulates.

## 1.6 Signals and timing
- **Principle**: Observable triggers (a funding round, a leadership change, hiring, a visit to the pricing page) can tell *when* to reach out; firmographic and technographic data tell *whether* to.
- **How it works**: Signals fall into behavioural, intent, firmographic, technographic and custom categories. They lose value at different speeds: engagement within hours or days, usage patterns over weeks. The task is prioritising signals, not collecting more.
- **Moves**: Label signal type in the CRM, define actions only for signals that correlate with revenue, and reach out soon with a message that names what was observed. AI makes personalisation and spam equally cheap, so the edge moves to choosing the recipient and the moment.
- **Evidence**: Vendor-benchmark and practitioner; improvement figures from tool sellers are not independent.
- **Trade-off**: Signal-driven outreach is slower to build than a bulk list.
- **Does not hold when**: Signals are not captured reliably; a wrong signal creates a confidently wrong message.

## 1.7 Product-qualified leads and company matching
- **Principle**: For products with a free tier or trial, a product-qualified lead (PQL) is qualified by behaviour inside the product rather than a form.
- **Moves**: Score frequency, breadth and depth of use; set the threshold from cohort data and check it against retention; agree definitions across marketing, sales and support. A signup with a personal email can be linked to a company using several signals, with a confidence level per match; act only on high-confidence matches.
- **Evidence**: Vendor-benchmark and practitioner (thresholds are product-specific).
- **Trade-off**: A wrong company match in the CRM is worse than no match.
- **Does not hold when**: Usage is not instrumented or users are too few to set a threshold.

## 1.8 Roles inside the account, and learning from discards
- **Principle**: Within one company separate three roles: the **user** who feels the problem, the **decision maker** who pays, and the **blocker** who can stop the purchase. Write to each about their own part of the problem.
- **How it works**: The ICP is checked against CRM data (size, sector, tools used, the problems that brought customers to you), validated by interviewing customers, and differs by segment; a profile built from a narrow segment is easier to act on. Common errors: casting the net too wide, relying on assumptions, ignoring the problems the solution actually solves. Use the profile to qualify before the first call.
- **Moves**: Record for each criterion whether the answer is confirmed, assumed or unknown, so the framework shows what you still need to find out; a framework used only to fill fields tells little. Label outcomes (qualified, partly known, unknown, not qualified) with a reason (not a fit, not now, to nurture later); a clean funnel makes the forecast credible. Record the reason for every discarded lead and use these reasons to refine the profile. Score both declared information and observed behaviour, and advance only when criteria are confirmed. Keep leads that fit but are at the wrong moment on a nurture list with a review date. Count qualified leads only against the written definition (typically budget, role, urgency) and report quantity and quality separately.
- **Evidence**: General and practitioner; the ICP method comes from vendor guidance, and the role split is an untested practitioner schema.
- **Trade-off**: More roles mean more messages to write per account.
- **Does not hold when**: One person is buyer, user and payer.

## Checklist
1. Write the ICP (with exclusions) from best customers.
2. Name the buyer role separately.
3. Define "qualified" in writing, with a scorecard.
4. Test on a small, hand-checked sample.
5. Separate fit from behaviour in scoring; let scores decay.

## Common mistakes
- Profiling from the biggest customers instead of the best.
- Counting leads before defining "qualified".
- Buying or scraping large lists in place of a short verified one.
- Scoring with dozens of signals nobody can explain.

## Handoffs
Pricing and negotiation -> `pricing-and-sales-negotiation`. Positioning and market theory -> `marketing-mba`. Niche and offer for a solo service business -> `client-acquisition-and-service-offers`.
