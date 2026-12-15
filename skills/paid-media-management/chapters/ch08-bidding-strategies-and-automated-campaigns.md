# Chapter 8: Bidding Strategies and Automated Campaign Types

## Purpose
How to choose a bidding strategy by data volume, and how discovery-style and automated campaigns behave. Minimum volumes below are platform orientation, snapshot 2026-12-04; they change. Later parts extend this chapter with feed-based, goal-based and AI-assisted campaign types.

## 8.1 Strategy follows conversion history
- **Principle:** Automated bidding needs enough conversions before its results can be judged, and the first days are mostly noise. A new account or campaign without history starts with a volume or cost goal (maximise conversions or a cost-per-action goal); value-based targets come after stable data.
- **How it works:** One platform guide asks for roughly thirty conversions before automated bidding is evaluated and states roughly fifty for a return target in the evaluation period; another gives about 15 conversions in 30 days for search and shopping and about 50 in 35 days for one demand-generation format, with conversion values above zero. Below the volume, set a learning goal before a fine target. With few leads a month, bid simply and optimise toward the lead.
- **Moves:** Check each strategy's current minimum before choosing. Leave settings untouched for about a week (trade practice, not a platform rule). Set the daily budget a multiple of the target cost per action (ch02.4). Do not start a new account with an aggressive return target.
- **Evidence:** platform-statement.
- **Trade-off:** A cautious start costs efficiency; an aggressive one costs traffic.
- **Does not hold when:** The account has solid history; then value targets can start earlier.
- **Sources disagree:** Thresholds differ by platform page and strategy (see ch04.2); re-check the page for the exact strategy.

## 8.2 Value-based bidding needs value data
- **Principle:** If every conversion counts as the same value, bidding cannot tell a cheap sale from an expensive one. In value-based bidding you optimise the declared conversion value, so the value should reflect profit or lifetime value, not revenue alone.
- **How it works:** If the recorded conversion is a click, the system optimises clicks; if the value is gross revenue, it optimises revenue even when margin is thin. Optimising value with few conversions gives unstable results.
- **Moves:** Send margin or an estimated value; check volume before switching strategy; recalibrate the target when the value basis changes (ch01.6). Set a target ROAS from recent real results, leaving out the last days because conversions arrive late, and move it gradually. A target too low reduces conversions; too high limits volume.
- **Evidence:** platform-statement, practitioner.
- **Trade-off:** Value data improves selection and adds setup and error risk.
- **Does not hold when:** Values are uniform or unknown.

## 8.3 Discovery-style campaigns
- **Principle:** Discovery and demand-generation campaigns aim to create interest among people who are not searching, across video and discovery surfaces, while search captures existing intent. They should be judged as discovery, not as search.
- **How it works:** Creative is the main variable; they tend to work better with a warm audience, good original video, enough data and existing search demand. Lookalike quality depends on the seed (ch06.2). Read creative at asset-group level since results depend on which creative the system shows.
- **Moves:** Start with remarketing or customers; change one element at a time (title, opening frame, description); prepare several assets per format (vertical, square, horizontal), mixing video and stills; repeat the call to action in voice and on-screen text. Compare by downstream measures set in advance. Fit: visual products, launches, creative remarketing. Conversions must be reliably measured first.
- **Evidence:** platform-statement (asset guidance), practitioner (the rest; case figures not verified).
- **Trade-off:** Reach and information against short-term efficiency.
- **Does not hold when:** Demand does not yet exist and budget is small.

## 8.4 Automation without abdication
- **Principle:** Automated bidding learns from the conversions you record; weak or wrong tracking misleads the system. The advertiser's work moves to product data, the conversion signal and creative. The advertiser stays responsible for automatically generated creative.
- **Moves:** Verify tracking first (ch10); give clean data; review generated assets against the landing page; scale automated budgets gradually and do not rebuild campaigns, since each new campaign restarts without data. Automated campaigns do not replace traditional ones. Automatic rules suit alerts and budget protection better than aggressive intervention, because early data is noisy.
- **Evidence:** platform-statement.
- **Trade-off:** Less labour, less control.
- **Does not hold when:** Volume is below thresholds.

## 8.5 Moving between strategies and changing targets
- **Principle:** Move up one rung at a time: with no history maximise conversions, then a cost-per-acquisition target once data is stable, then value-based targets only after the conversion value has been stable for about four weeks or one to two conversion cycles (platform guidance, dated). Below the documented minimums start with manual or maximise-clicks bidding.
- **How it works:** A new target takes one to two conversion cycles to show; changing the target restarts learning. A target set slightly below the 30-day average, with budget held about 20-50% above average spend so the target governs, is one practitioner's method, not a platform rule. A platform document states that a budget can spend up to twice the daily average on a single day. A target too low raises volume at lower efficiency; too high limits traffic.
- **Moves:** Count conversions over the reference window before choosing a target strategy; change one parameter at a time, never target and budget together; save target changes as experiments so they can be read; do not recreate a campaign to fix a result. For large changes before a peak see ch12.9. Check each strategy's current minimum.
- **Evidence:** platform-statement (sequence, timing), practitioner (budget margin).
- **Trade-off:** Slow moves cost time; fast moves cost readable causes.
- **Does not hold when:** The account already holds solid value history.
- **Sources disagree:** Return-target minimums differ by page: about 15 conversions in 30 days on search and shopping pages against about 30 to evaluate and 50 for a return target in the general guide (also in ch04.2).

## 8.6 Feed-linked automated campaigns
- **Principle:** A feed-linked campaign is not limited to shopping placements: without separate assets it can still serve across the platform's other channels, so check product by product where spend lands. A low-priority partner placement is not a zero allocation (practitioner comment, not on the official page).
- **How it works:** Priority rules (dated platform overview): an exact-match keyword campaign takes priority over an automated campaign for the same query, and search themes rank like phrase or broad keywords. Official controls are brand exclusions, negative keywords (lists can serve several campaigns) and search themes. Group a catalogue by theme, category or section and separate by value only as far as each group keeps enough conversions; custom labels can mark value tiers. Automated campaigns publish search-term and asset reports, channel performance (beta at the time) and goal diagnostics flagging missing or broken tags.
- **Moves:** Run a dedicated search campaign for brand and exclude brand from the automated campaign; routing by priority tier with negatives lets generic queries stay on low bids and brand queries on high ones (common practice, unconfirmed). Keep standard product campaigns as a benchmark next to automated and demand-generation campaigns and remarketing (an author's proposal). Use audience signals in layers: first-party data first, other signals tested, any signal that changes nothing removed. Check diagnostics before trusting any figure. Supply image sets in every required ratio (horizontal and square required, vertical and logo optional; check the current specification) and enough headline and description variants, one promise each; an ad-strength score measures completeness, not selling.
- **Evidence:** platform-statement, practitioner (structure proposals).
- **Trade-off:** Reach and less manual work against opaque spend.
- **Does not hold when:** The feed is poor or conversion volume is thin.
- **Sources disagree:** Catalogue granularity: one practitioner suggests two to three margin tiers with separate labels and targets, another passes the correct value for margin instead of multiplying campaigns; the platform gives no number of groups.

## 8.7 An AI layer in existing search campaigns
- **Principle:** An optimisation layer in existing search campaigns adds broader matching, generated text and expanded final URLs rather than creating a new campaign type. Its features are separately switchable with dependencies (URL expansion needs text personalisation), so switching one off does not require switching the layer off.
- **Moves:** Control it with negatives at account, campaign or group level, campaign exclusions and text guidelines. Known limits (dated): it does not help when budget limits the campaign, URL expansion does not respect pinned assets, and tracking templates can cause errors on dynamic pages. Enable it only with clean tracking and a final-conversion goal and review the search-term report afterwards, because it can add query types of its own. Judge it with a split experiment lasting several weeks with enough qualified conversions and brand searches excluded, not with one month of results; lift figures reported for it were not verified.
- **Evidence:** platform-statement (limits), practitioner (experiment advice).
- **Trade-off:** Reach against control of wording and queries.
- **Does not hold when:** Tracking is weak or volume is low.
- **Risk:** Crediting the feature with brand-search sales that would have happened anyway. Safe alternative: a holdout with brand excluded.

## 8.8 Demand generation details
- **Principle:** Demand-generation lookalikes depend on seed quality and size: use more than about 100 active matching people, not a list of device IDs; the platform describes three reach sizes (narrow about 2.5%, balanced 5%, broad 10% of users in the location). Supply both image and video assets, because a campaign without video may drift toward low-quality inventory (practitioner observation), and read results by asset group.
- **Moves:** If only light events (add-to-cart, a visit) are available as conversions, read results with care, since the system optimises them if they are primary. Safe alternative: measure new customers, assisted conversions and incrementality.
- **Evidence:** platform-statement (sizes, minimum), practitioner (video).
- **Does not hold when:** Conversions are not yet reliably measured.

## 8.9 Goal-based automated campaigns as a limited share
- **Principle:** Automated campaign types hand bidding, audience and placement to the platform; the advertiser controls inputs: asset groups built around a theme, audience signals, conversion goals, budget and exclusions. They run across many inventory placements, combine assets once given conversion goals, and an optional target return or cost per action limits bidding.
- **How it works:** Value bidding needs time and volume: without them the algorithm tends to chase the cheapest phase, so allow several weeks of sufficient data before judging. Automation optimises the conversion signals fed to it; weak or wrong tracking misleads it. The value should reflect profit or lifetime value, with transaction-specific values.
- **Moves:** Give many different assets (text, images, video), use audience signals to speed learning and check whether final-URL expansion is allowed. Keep a clean feed, separate high-margin products with their own target, keep a brand-search campaign, raise budget in steps without changing the target at the same time. Check that conversions come from new demand and not from people already searching for the brand, and run incrementality tests. A practitioner view caps automated campaigns to a limited share of total spend with regularly reviewed exclusions, because the real work moves to data quality, creative variety and bidding strategy.
- **Evidence:** platform-statement (mechanism), practitioner (share, brand check).
- **Trade-off:** Less labour and opaque spend against control.
- **Does not hold when:** Volume is below thresholds; run controlled manual campaigns.
- **Sources disagree:** Two practitioner experiences contradict each other and the platform documentation on how much spend to give automated campaigns; the share is one person's view, not a rule.

## 8.10 Final-URL expansion
- **Principle:** Final-URL expansion lets the platform send users to the most relevant page of your domain and generate headlines to match. You remain responsible for reviewing those pages and assets.
- **How it works:** It is one of the switchable features described in 8.7 and 8.9; the settings and the list of generated asset types are dated platform defaults. Its effect can be read in a native experiment (ch13.4).
- **Moves:** Start with the pages you care about and widen later, excluding pages such as login pages or pages covered by other campaigns. Check the generated assets before accepting them.
- **Evidence:** platform-statement (dated).
- **Trade-off:** Reach and less manual work against control of where traffic lands.
- **Does not hold when:** The site has few pages or tracking templates break on dynamic pages (8.7).

## Checklist
1. Strategy matches the conversion history and volume.
2. Value basis declared; target recalibrated if it changes.
3. Discovery judged by its own downstream measures.
4. Tracking verified before automation is trusted.
