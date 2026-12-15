# Chapter 13: Experiments, Optimisation Loops and Native Tests

## Purpose
How to turn paid-media changes into readable experiments: the loop, the plan, the test budget, the order of tests, native platform experiments and the discipline around winners. Creative-specific test design is in ch09.2 and ch09.8; scaling steps are in ch02.8 and ch02.11; learning resets are in ch04.2 and ch04.7. This chapter adds the cross-cutting rules. Thresholds are platform orientation, snapshot 2026-12-04; re-check the current documentation.

## 13.1 The optimisation loop and the written plan
- **Principle:** Optimisation is a loop: measure, form one hypothesis, change one thing, measure again, and leave the campaign running long enough before judging. An objective is well written only if, at the end of the flight, you can say with a number whether it was reached.
- **How it works:** Apply a "how will we know" test to each objective before approving it. When objectives coexist (for example awareness and sales), give each its own channel or phase instead of splitting one budget between them. A plan for an existing account has four parts: a diagnosis of structure, measurement and wasted spend; up to three priorities ordered by expected impact; one experiment with one variable and a metric fixed in advance; and the automations to switch on as alerts. It closes with a review date.
- **Moves:** Change at most one variable per cycle (frequency, message or budget). Keep a weekly quick check and a monthly serious review, and write the reason for every budget move. Take every figure in the plan from the real account, not from examples.
- **Evidence:** general (planning method); practitioner (review rhythm, a suggestion adapted to campaign volume).
- **Trade-off:** One change per cycle is slow; several changes at once give no readable cause.
- **Does not hold when:** Tracking is broken or spend runs past the stop threshold: fix or stop first (ch11.2).

## 13.2 Test budget and what a small result means
- **Principle:** Calculate the test budget before starting: number of variants, number of days and minimum spend per variant. Too many variants on a small budget leave each one with too few impressions for a reading, and a test with little spend or few clicks is inconclusive, not a loss.
- **How it works:** Fewer variants with more budget each, aiming at enough conversions to tell them apart. A sibling that has spent far less and looks cheaper is not a reason to switch off the other ad; let delivery reach a meaningful volume first. No public standard significance method was found for ad tests: any sample-size formula you adopt is your own choice and should be declared as such. Comparing two ads inside an automatically optimised group does not compare equal audiences, because delivery steers each ad to different people; with only a few dozen conversions a difference may be noise (a rough warning, not a validated threshold).
- **Moves:** Write minimum thresholds (days, impressions, clicks or purchases) before judging; if conversion takes longer than the planned window, extend the test. A platform states that a formal creative test needs at least seven days and that shorter tests can be inconclusive (platform-statement, re-check). Prefer a few truly different concepts to many diluted ones when the budget is small. Platform learning applies per ad set, not per individual creative.
- **Evidence:** platform-statement (minimum duration); general (budget arithmetic); practitioner (no-standard caveat).
- **Trade-off:** Waiting for volume delays decisions; judging early produces false winners and false losers.
- **Does not hold when:** The test only needs to reveal a clearly broken step (ch09.8).
- **Sources disagree:** How long to wait. Some practitioners advise not waiting for statistical significance because it slows learning; others warn that volume without new concepts only produces noise. Choose by budget and margin and record the rule before the test. How many variants per test: one practitioner suggests about eight, a platform-function guide up to five, and ch09.8 and ch09.9 give three to five; there is no official number, adapt it to budget.

## 13.3 Order of tests, controls and winners
- **Principle:** Test in sequence, one variable at a time, otherwise you cannot tell what worked. Once a creative wins, it becomes the control for the next variant.
- **How it works:** A common order is creative on a fixed audience first, then the audience with the winning creative, then the offer or the format (ch09.8 gives a different order of creative elements; the two are compatible: this one orders levers, that one orders creative elements). The next variant of a winner is either a new hook with the same body or the same hook with a new body. Changing the objective or heavily editing an ad group can restart learning, so avoid pauses and rebuilds while the system is learning and judge only after the learning period.
- **Moves:** For a creative test, one practitioner suggests placing the variants in one ad group with a broad audience so each reaches comparable people, comparing them on the same audience and time window after the planned budget has run. When committing budget rather than choosing ideas, do not switch ad sets on and off; compare ideas at equal budgets, check delivery before judging, and record what was decided and why. A winner's heuristic thresholds (days, impressions, clicks, purchases) depend on margin and volume (vendor-benchmark).
- **Evidence:** general (sequence); platform-statement (learning restart); practitioner (single ad group, control rule).
- **Trade-off:** A single ad group gives cleaner audiences and lets delivery concentrate on one variant.
- **Does not hold when:** The platform cannot equalise budgets between variants.
- **Sources disagree:** ch09.8 keeps competing creatives in separate ad sets so one does not take all delivery; the single-group view above says the opposite for audience comparability. Decide by what the test must show (equal exposure or equal audience) and check delivery before reading the result.

## 13.4 Native campaign experiments
- **Principle:** An experiment compares a control group with one or more groups that carry your change, and changing one thing keeps the result readable. A native experiment isolates the variable better than launching a new campaign with a different objective, because audience, history and timing stay comparable.
- **How it works:** At the end either stop, promote the change to the control, or keep it as an independent campaign. A platform documents four types of automated-campaign experiment: uplift, upgrade, optimization and custom. Design rules protect against bias: run at least four to six weeks (longer when conversion lag is long), discard the first seven days, split traffic rather than budget at 50% and keep the split fixed once started; a spend gap under 20% is normal. With a product feed, uplift experiments are not supported, so a budget shift is simulated with the upgrade type; optimization experiments test settings such as final-URL expansion or asset variants (ch08.10).
- **Moves:** Name one variable and one metric before launch. Save target and strategy changes as experiments so they can be read (ch08.5). Enough conversion volume is needed; one forum threshold of about 15 to 30 conversions a month is unofficial and must be checked on your own data (ch04.2 lists documented thresholds).
- **Evidence:** platform-statement (experiment types and design rules, dated; re-check).
- **Trade-off:** Experiments cost weeks and split traffic; they give a cause where a before-after comparison gives only a story.
- **Does not hold when:** Volume is too low for either arm to learn; then run one controlled change and read total revenue.

## 13.5 Winners are rare: hit rate, cost per winner and rotation
- **Principle:** Creative results are very uneven: a few creatives win and many do not, even in large accounts, so testing has to be planned for many attempts. Treat the first small batch of content as research that shows which hooks, personas or problems resonate before more is spent on creators and formats.
- **How it works:** Track the share of winning creatives across tests and the cost per winner: total test spend plus production cost, divided by the number of winners. Spend is concentrated: within an ad set a few top ads often take most of the budget, which explains why winners are rare (vendor-benchmark; check on your own data, no figures used here). Creator content loses effect as frequency rises, so rotate creators and brief variants every few weeks, starting from the point where return on spend begins to drop (vendor rule of thumb).
- **Moves:** Expect most new creatives not to win and budget for it. Spend more on the creators and formats that show a result. Prioritise new concepts over variants of a winner. When cost per acquisition rises because the creative is tired, add new creatives instead of only raising the budget, reading cost per acquisition and frequency together (ch09.8).
- **Evidence:** vendor-benchmark (hit rate, concentration, rotation); practitioner (research batch, refresh rule).
- **Trade-off:** Counting cost per winner makes testing look expensive; it also stops hidden spend on untested ideas.
- **Does not hold when:** Budget funds only one or two creatives (ch09.1).

## 13.6 Copies of a winner and the two meanings of scaling
- **Principle:** Vertical scaling raises the budget on a campaign or ad set that works; horizontal scaling multiplies it through new ad sets, audiences, creatives, placements or copies of the winner. Identical copies of a winning ad set compete with each other when there are many.
- **How it works:** Use vertical scaling for a stable winner and horizontal scaling to multiply reach (ch02.8, ch02.11 for steps and rules). Start with a few clones and watch audience overlap; practitioners disagree on the method and on duplicating winners at all.
- **Moves:** Scale one lever at a time (budget, audience or creative), in gradual steps, and record the date of each change. If cost per qualified lead rises above the threshold agreed with the client, go back; if sales do not grow, scaling is not working even when platform reports look good.
- **Evidence:** general (definitions, one-lever rule); practitioner (clones). No source verifies a specific step size.
- **Does not hold when:** A seasonal peak forces speed (ch12.9).
- **Sources disagree:** One article reverses the two terms (vertical for multiplying, horizontal for raising the budget). Define them in your team before reporting.

## 13.7 A fixed routine for a small budget, and search levers after launch
- **Principle:** A small budget can follow a simple routine: set the maximum acquisition cost, then allocate across capture, demand creation, capped retargeting and tests. After launch, scale in steps and watch marginal return, because average return hides saturation.
- **How it works:** Most budget goes to channels that capture existing demand, a share to demand creation, a capped share to retargeting and a share to tests; review the blended ratio monthly and run an incrementality test on the largest channel each quarter (practitioner method, not a standard split; ch02.5 lists disputed splits). To check saturation, raise the budget gradually, replace saturated creatives, wait for stability, then run a holdout lasting several weeks to see whether sales fall when the channel is reduced. In search, scale comes from three levers: wider coverage of converting queries, formats with visuals, and more ambitious bids. Read the actual search terms, build dedicated groups for the converting ones and exclude the wasteful ones; raise the budget in steps; move to value-based targets only after enough conversions (ch08.5).
- **Moves:** Use automated setups only when tracking is solid, otherwise they amplify noise. Holdout length and size depend on the business.
- **Evidence:** practitioner (routine, holdout); platform-statement (search levers; conversion thresholds change).
- **Trade-off:** A holdout costs sales for several weeks and tells you whether the channel is incremental.
- **Does not hold when:** Volume is too low for a holdout to be readable (ch03.5).

Verify the current platform documentation before relying on any threshold here.

## Checklist
1. Each objective passes the "how will we know" test; coexisting objectives have their own channel or phase.
2. Test budget computed (variants, days, minimum spend); thresholds written before judging.
3. One variable per cycle; levers tested in sequence; the winner becomes the control.
4. Native experiments: traffic split, first week discarded, one variable, one metric.
5. Hit rate and cost per winner tracked; creators and briefs rotated.
6. Scaling terms defined in the team; each change dated.
