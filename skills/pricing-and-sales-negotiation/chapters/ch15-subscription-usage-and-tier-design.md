# Chapter 15: Subscription, Usage and Tier Design

## Core Idea
When you sell a recurring or metered offer (a retainer, a productised service, a software product, an AI-assisted service), two design choices decide the economics: **what you charge per** (the price metric) and **how the offers are stepped** (tiers, free entry points, upgrades). A good metric grows with the value the client receives; a good ladder gives each step a different reason to exist. Product-level strategy (segmentation, launch pricing) stays in `marketing-mba` ch03; this chapter covers the mechanics that touch a small provider.

## 15.1 Choosing the Price Metric
- **Principle**: The unit you bill should grow with the value the client gets, be easy to understand and be predictable. (General.) Value falls into a few categories: saving time or money, generating revenue and reducing risk, with reputation and emotional value as extra categories. Practitioners report that revenue creation is the easiest to sell, so lead with it only where the offer really delivers it. (Practitioner.)
- **How it works**: Test a candidate metric with three questions: does the bill grow when the client gets more value; is the metric easy to understand; can they predict it. If the value is the same for every client, a flat rate may work better.
- **Moves**:
  - Ask what the client's value grows with (seats, projects, volume, results) and bill on that.
  - Four common models: flat, tiered, usage-based, per active user. Usage-based and per-seat prices raise fears of unpredictable bills, so consider hybrids: a fixed base plus usage above a threshold, caps during the first period, a calculator that compares seats with usage, or credit packs. For small clients who dislike variables, a fixed price per location or per unit can be simpler. (Practitioner; based on forum threads and single-company accounts.)
  - Bill in a unit the client understands (a draft, a resolved ticket, a finished page) rather than a technical unit, and **show consumption before the limit is reached**; clients often dislike surprises more than they dislike paying. (Practitioner and platform-statement; one user's comment on limits.)
  - Buyers tired of subscriptions ask what the recurring fee adds: tie the price and payment model to visible recurring output (ch11).
- **Evidence**: general, practitioner; platform-statement for the trade-off summary in 15.2.
- **Trade-off**: Variable pricing follows value more closely but costs predictability.
- **Does not hold when**: clients buy a fixed deliverable consumed at handover; a one-off fee fits better (ch02).

## 15.2 Usage-Based Versus Flat: The Predictability Trade
- **Principle**: Usage-based pricing grows with adoption, but customers face unpredictable bills; flat plans are predictable but can hide cost risk. Compare pay-per-use, credit packs, flat-plan caps and outcome-based prices as variants of one trade-off. (Platform-statement, general terms; individual opinions on seat-based versus transaction-based pricing are not rules.)
- **Moves**: Choose between subscription, usage-based and hybrid models by asking whether a flat unlimited plan can hide a cost you carry. For high variable costs consider pricing per result, or per volume with minimums. Clients generally dislike counting every click, but you must still know which clients cost more than they pay.
- **Evidence**: platform-statement; practitioner.
- **Trade-off**: Hybrids cover both sides and add explanation effort.
- **Does not hold when**: variable cost is negligible; then simplicity wins.

## 15.3 Variable Cost Per Customer
- **Principle**: Price so that the variable cost of each customer is covered. In offers where every extra customer or use has a real cost (computing, cloud, human support), unlike classic software, margin must be computed **per customer and per usage band**. (Practitioner; vendor-benchmark for the observation that such businesses report lower gross margins than typical software, with dated and unverified figures that are not reproduced here.)
- **Moves**: Calculate gross margin per client and per usage tier before setting prices; choose a metric that grows with value; reserve a sales contact for accounts whose price justifies it.
- **Evidence**: practitioner; vendor-benchmark.
- **Trade-off**: Per-client margin tracking needs usage data from day one.
- **Does not hold when**: you are a one-person service with no metered costs; then use the effective rate (ch13.2).

## 15.4 Free Tiers, Trials and Reverse Trials
- **Principle**: Free entry offers are acquisition tools with a cost. A **free tier** gives a free base with paid tiers (risk: it cannibalises the paid one); a **free trial** gives time-limited access; a **reverse trial** starts with paid features for a period and then falls back to a free tier instead of cutting the user off. (General.) Trials usually convert a larger share of signups into paying customers, while free tiers usually bring more signups and spread (vendor-benchmark from a survey of mostly business software; not targets).
- **How it works**: The cost of serving free users is part of acquisition cost. A free plan can fail in both directions: an unlimited free plan multiplies infrastructure and support load, while one so limited that it hides the real complexity prevents evaluation; a time-limited trial can show full value. (Practitioner; two self-reported retrospectives with no published results.) A free tier is sustainable mainly when the cost per free user is close to zero and limits are well placed; when each use has a real cost, one practitioner argues for charging from the start.
- **Moves**:
  - Choose the model by what the user must see before paying and by what the free tier costs to serve; consider a reverse trial where cutting users off would lose them.
  - Give a real result early (a usable text or analysis in the first minutes). Set free limits that cover the trial of value but not the whole cost of heavy use.
  - Decide which functions stay free and which are paid, so free use creates a path to paying instead of replacing it. Monitor how many free users pay; no universal conversion rate exists, so measure your own.
  - Test on revenue per visitor and retention, not on conversion alone; compare models by cohort with identical definitions.
  - For busy small-business buyers a free trial helps only if you set it up for them (ch11); for services, the bounded equivalent is a short, capped free taste (ch07, ch16).
- **Evidence**: general; practitioner; vendor-benchmark as marked.
- **Trade-off**: Free users generate signal and spread at a cost; paid-from-the-start lowers volume and raises quality of signal.
- **Does not hold when**: distribution is not the bottleneck or each use is expensive; then free entry is a cost, not an investment.

## 15.5 Tiers, Versions and Value Ladders
- **Principle**: Offering slightly different versions at different prices captures different willingness to pay; each plan should answer a different segment, and moving to the next plan should bring clear extra value, not an arbitrary block. (General; one published framework: each tier raises the willingness to pay of its target segment through functions, support or guarantees.)
- **Moves**:
  - Package into **three to five tiers where each includes the previous one**; list exactly what each contains to limit scope creep; avoid large price jumps (a doubled price can look like a huge step); name tiers to show progression without making the base tier look small. The lowest tier shapes which clients you attract. (Practitioner; example prices are illustrative.)
  - Limits work as distinct upgrade levers: capacity, feature sets, type of use, time, support level. Put features that matter to teams (control, integrations) in higher plans, not the basics everyone needs.
  - Test each change alone against a comparison group; measure how many try each offer, how many pay and how many stay.
  - **Value ladder**: a sequence of offers with rising commitment, where the first step is the smallest that proves value to a stranger. Design the central offer first, then a free or low-cost entry aimed at it and narrowed to one problem; each step must stand on its own and give something different, otherwise the client picks the cheapest. Add a step only when the previous one sells regularly and clients ask for more, and document delivery flows before widening the offer. In business sales add steps for the people who approve purchases, not only for users. (Practitioner; many sources come from sellers of digital products, so use the idea as a schema.)
  - **Same product, several durations** is price versioning: clients sort themselves by willingness to pay; a longer plan may convert less while collecting cash earlier. Test with random assignment and an outcome fixed in advance; measure revenue per visitor, the share collected in the first 30 days, renewals at term end and cancellations, not only conversion; do not change prices midway. (General; the test logic is general practice.)
  - **Risk**: promising something free and refusing it at the paid step; uneven price jumps; upselling before value is shown; buyers of the cheaper term reselling or switching. Safe alternative: keep promises consistent across steps, use jumps the buyer can justify, offer the upgrade after value is shown and restrict transfers.
- **Evidence**: general; practitioner; primary-source for the tier framework.
- **Trade-off**: More tiers capture more segments and add choice load (ch11 caps options at what the client can process).
- **Does not hold when**: segments do not differ in price sensitivity or arbitrage between versions cannot be controlled.

## 15.6 Expansion: Upsell and Cross-Sell
- **Principle**: The main monetisation levers are increasing usage, adjusting price structure and selling related offers. An **upsell** proposes a better version; a **cross-sell** adds a compatible item to an existing client. Both work best after the client has reached a first result and when the offer resolves the practical **and** emotional side of the same job. (General and practitioner.)
- **Moves**:
  - Start from the main purchase and ask what worry or effort remains after it; offer an add-on that removes it, then test the price with real buyers. Price points are hypotheses until validated.
  - Offer an upgrade when the client reaches a limit or a result, not right after sign-up; keep the terms clear.
  - Measure expansion revenue (extra seats, upgrades, usage beyond the plan) **per cohort**, not across the whole base; net retention above 100% means expansion outweighs losses. Retention benchmarks are orientation only.
  - Keep the add-on proportionate to the base item and time it well: after purchase an upsell does not disturb a completed sale, before purchase cheap low-risk extras work better. Relevance beats quantity; give each offer one aim and a minimum margin. (Platform-statement for proportion and timing; practitioner accounts from single shops for acceptance rates, which do not generalise.)
  - **Risk**: add-ons that do not raise value erode trust; an upsell that feels exploitative damages the relationship; pressure selling with confusing terms can be unethical. Safe alternative: offer only when the add-on solves a need the client already has; AI-generated bundles and prices are untested guesses until checked with client data.
- **Evidence**: general; practitioner; platform-statement.
- **Trade-off**: Expansion is the cheapest growth but spends trust.
- **Does not hold when**: the client has not yet seen results.

## 15.7 Approaches at Product Level, in One Table
| Approach | Needs | Weakness |
|---|---|---|
| Cost-plus | Your costs | Ignores demand and competitors |
| Competitive | Competitor prices | Matching can squeeze margin |
| Value-based | Evidence of what clients will pay | Takes research (ch01, ch14) |
| Skimming | High launch price lowered over time | Needs a clearly superior offer |
| Penetration | Low launch price to win share | Expectations are hard to reverse |
(Platform-statement descriptions; the right choice depends on the market and goal.) Use costs as the floor and value as the target.

## Checklist
- [ ] Metric grows with value, is easy to understand and predictable?
- [ ] Variable cost and margin known per client and per usage band?
- [ ] Free entry has a cost estimate, a limit that still shows value and a path to paid?
- [ ] Each tier has a different reason to exist and no giant jumps?
- [ ] Upgrade offered after a result, not before?

## Connects To
- ch02 (models), ch04 and ch11 (ladders and tiers), ch13 (margin), ch14 (testing).
- `marketing-mba` ch03 (pricing strategy), `conversion-and-paid-growth` (shops, funnels), `ai-adoption-in-organizations` (AI-based service economics).
