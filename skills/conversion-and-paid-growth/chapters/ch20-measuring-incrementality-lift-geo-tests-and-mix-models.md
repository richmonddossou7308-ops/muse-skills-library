# Chapter 20: Measuring Incrementality: Lift Tests, Geo Tests, Holdouts and Mix Models

## Core Idea
A platform report says which conversions an ad system **credited** to itself; incrementality asks how many of them **would not have happened without the ads**. The only way to answer is a comparison with a group (or area, or period) that did not get the treatment. Every method here is a way of building that comparison honestly: a randomised lift test when the platform offers one, a geographic holdout when people cannot be identified or sales are offline, a mix model when many channels must be read together over time. None of them is "the" truth; each is a calibration point against which platform numbers are corrected. This chapter extends the short treatment in [ch06](ch06-paid-advertising-and-measuring-return.md) 6.12 and [ch13](ch13-budget-break-even-and-scaling-paid-spend.md) 13.8. Tool set-up, event design and consent belong to `digital-analytics-and-tracking`; campaign mechanics belong to `paid-media-management`.

## 20.1 Decide first, then test
- **Principle**: Data-driven marketing is a way of deciding, not a volume of reports: a measurable question and a test move budget. If no decision depends on the result, do not run the test.
- **How it works / sequence**: Fix five things before starting: the decision the result will trigger (move budget, switch off, confirm), the unit of randomisation (people or geographic areas), the expected volume, the duration and the decision criterion. Write the hypothesis and the metric first; a test defined after the results will always find something. Choose metrics linked to profit, not to activity, and accept that a test may show the current belief was wrong.
- **Moves**: Turn opinions about audiences ("this platform reaches young people", "that channel only catches people who had already decided") into a question about **total results**: what do total sales do when the channel is switched off in some areas? That sidesteps the credit dispute between platforms. Such a test says how much a channel is worth in those areas and that period, not who its audience is; use first-party data for the audience.
- **Evidence**: general.
- **Does not hold when**: Volume is so small that no design can separate the effect from noise; then keep the question and read directional signals only (20.2).

## 20.2 The noise floor: what a test can see
- **Principle**: A test can only detect effects larger than the normal noise of the business. If weekly results swing by a large share of their level on their own, a small true effect will not show.
- **How it works**: Estimate the **minimum detectable effect** before launching: replay the design on past periods in which nothing changed (placebo tests) and see how large an apparent "effect" appears by chance. If the campaign is expected to add far less than that, the test cannot answer the question as designed.
- **Moves**: Concentrate the spend, lengthen the test, or pick more comparable units before reading anything; if the design still cannot reach the size you expect, redesign it rather than launch it. With few areas or little volume, report the interval: a wide interval means too little power, not "no effect". A practitioner reports weekly swings of fifteen to twenty percent in some accounts as a reason a five-percent effect would stay invisible; the size is business-specific.
- **Evidence**: practitioner for the swing figures (orientation only); general for the placebo method.
- **Trade-off**: A powerful design costs more (more spend withheld, longer wait); a cheap one often returns a result nobody can use.

## 20.3 Randomised lift tests and holdouts
- **Principle**: A lift test splits eligible people at random into a test group (allowed to see the ads) and a control group (not eligible); the difference in conversions is the lift caused by the ads. Random assignment removes the selection bias of audiences the platform picked.
- **How it works**: Compare **everyone who was eligible**, including people in the test group who never saw an ad (an intent-to-treat comparison); this keeps the groups comparable and avoids overstating the effect. Computing results from a post-test conversion window without a maintained control group raises the variance of the estimate and hides the uncertainty: use the randomised control as the comparison and report the interval around it. A platform states that conversion sources that depend less on the browser help the measurement; availability, minimum volume and spend requirements are platform-specific and dated, so check the current ones before planning.
- **Reading the output**: Incremental conversions, relative lift, incremental cost per action and incremental return on ad spend. Check that these are available for your account before building a plan around them.
- **Moves**: Use it when the platform offers a lift study for the channel you must decide on. A simpler version works for owned audiences: pilot a campaign on a reduced segment and compare it with a **randomly chosen control group that receives nothing**, kept untouched for the whole period. Without a random control you cannot tell whether the segment responded to the campaign or was already the best segment. The sample must be large enough for the difference to be read.
- **Evidence**: platform-statement for the design and the metrics; general for the owned-audience pilot.
- **Does not hold when**: Volume is below the platform's requirements; very small budgets only support directional reads.

## 20.4 Switch-off tests on one campaign
- **Principle**: To test whether a bottom-funnel or brand campaign adds conversions, compare **total results with and without it**, not only the conversions it reports.
- **Moves**: Pause the questioned campaign in comparable areas for a few weeks, keep the rest on the normal setup, and compare total conversions and total cost per lead across the account in the same period. If branded conversions fall while a generic campaign is paused, that campaign was creating demand that the brand campaign then collected. Adapt the duration to account volume: short tests on low volume are noisy.
- **Evidence**: practitioner; one practitioner's method, not a protocol.
- **Risk**: Comparing one market before and after a change gives no clean control, because seasonality and other changes move the numbers too. *Safe alternative*: keep comparable areas on the normal setup and compare with them in the same period; a before-and-after reading still gives a direction, not a measured effect.

## 20.5 Geographic tests and synthetic controls
- **Principle**: A geo test splits by **area** rather than by person: some areas receive the ads and others do not, and sales trends are compared. It works without identifying individuals, so it copes with missing cookies and can include offline sales.
- **How it works / sequence**: (1) choose comparable areas; (2) estimate the smallest effect the design can detect (20.2); (3) run for a set time without changing anything else; (4) compare the test areas with a **synthetic control**, a weighted combination of other areas that reproduces the trend of the treated area before the test. Pick candidate control areas by correlation in the pre-test period and check the fit before the campaign starts. If the areas did not move together before the test, the result measures the areas, not the campaign.
- **Reading the output**: Incremental conversions, incremental value, incremental cost and incremental return on ad spend. If the test needs a fifteen-percent effect to be seen and the campaign promises three, redesign it before launch. With few areas, a wide interval means too little power.
- **Evidence**: platform-statement for the description of geo studies; general for the synthetic-control method (as described by a third-party reimplementation of an open-source package: check the current features of the tool you use).
- **Does not hold when**: Areas cannot be kept separate (national media, spill-over between neighbouring areas) or the number of areas is too small to build a control.

## 20.6 Marketing mix models
- **Principle**: A mix model estimates how marketing activity affects sales over time, usually by regression on time series. It splits sales into a **baseline** (what would happen anyway) and the part attributable to each lever, gives contribution and efficiency per channel and supports what-if scenarios for reallocating budget. It uses no personal data.
- **How it works**: Inputs are a sales series as the outcome and explanatory variables: spend per channel, promotions, price, distribution and external factors. Two transformations shape the channel effects: **adstock** (the lingering effect of past advertising) and **saturation** (diminishing returns), with one curve per channel. When channels always rise and fall together their separate effects are unstable; regularised regression is a common remedy, but the honest reading is to distrust the individual contributions and add an experiment that separates them.
- **Structural limits**: Mix models rest on correlations and cannot prove causality alone; they mostly capture short-term effects and can underweight brand activity; they favour media tied to a specific moment; national or regional models can hide effects in specific groups; new products with little history give unstable estimates; omitted variables and correlated spend distort results; a model with no experimental anchor can overstate impact. Check which limits apply before reading contributions and plan experiments for what the model cannot see.
- **Evidence**: general (summary-level description; quality depends on the data history and the specification). One practitioner view: directionally useful, not much more.
- **Hand-off**: Building and validating a model belongs to `digital-analytics-and-tracking`.

## 20.7 Choosing a method and combining them
- **Principle**: Choose by the question and the data, not by which method is "best".
- **Moves**:
  - A lift test fits a channel decision when the platform offers it and volume is enough; a geo test fits a territory, offline sales or missing identifiers; a mix model fits the whole mix over time and needs calibration with upstream tests.
  - Measure each channel with **more than one method**: platform reports, first-party sales records, at least one incrementality test and, where data allows, a mix model. Where they disagree, study the gap instead of picking the most flattering number.
  - Treat a test as a **calibration point**, not a yes-or-no verdict: use the measured lift to correct platform-attributed numbers (for example through the ratio between incremental and attributed return) and keep a small permanent holdout as a trend line. The correction ratio is a practitioner idea, not a validated protocol.
  - Pick two or three strategic questions a year (is retargeting incremental, how much does branded search add), design a test for each, document hypothesis and result, and repeat when something important changes (creative, price, a large budget shift). Lasting advantage comes from learning faster, not from more reports.
- **Evidence**: general; practitioner for the calibration and the yearly question list.

## 20.8 Presenting the result and the cutting threshold
- **Principle**: A high return on ad spend does not justify a budget on its own, because the sale might have happened anyway. An incrementality result is defensible when it shows the hypothesis stated in advance, the design, the result **with its uncertainty** and the decision that follows.
- **Moves**:
  - The threshold for cutting a channel is the incremental return needed to break even for that business ([ch13](ch13-budget-break-even-and-scaling-paid-spend.md) 13.2), set from its own margins and customer value **before** the test; compare the result with it afterwards.
  - If a test shows low incrementality, propose the budget move yourself: it builds trust and is worth more than a polished platform report.
  - Geographic holdouts at normal budgets often cannot separate small differences, and retargeting is often credited with far more than it returns; both are practitioner reminders to test, not rules.
  - Case results published by vendors or agencies show selected metrics, often without baseline spend, period or control group: use them to choose ideas to test, never to forecast ([ch08](ch08-mistakes-risky-practices-and-limits.md) 8.3). Ask for baseline, spend, period and control.
  - Check feasibility before proposing a test: minimum volume and budget requirements of the platform, and whether the two groups can really be kept apart.
- **Evidence**: general; practitioner for the retargeting and holdout remarks.
- **Risk**: Promising a multiple of sales from a published case. *Safe alternative*: state the test you would run and the result you would accept as evidence.
- **Regulated topic** (tracking, consent and data protection for measurement, Italy/EU, snapshot 2026-12-04): holdouts and geo tests use less personal data, but any identifiers or server-side event sending need a legal basis; verify the current text.

## Common Mistakes
- Running a test with no decision attached, or defining it after seeing the data.
- Reading the post-test conversion window instead of comparing with the control group.
- Launching a design that cannot detect the effect the campaign promises.
- Using a single measurement source, usually the platform report.
- Comparing one market before and after and calling it a control.
- Trusting per-channel contributions of a model when channels move together.
- Quoting a vendor case as a forecast.

## Checklist
- [ ] Decision, randomisation unit, volume, duration and decision criterion written first
- [ ] Hypothesis and metric written before reading numbers
- [ ] Minimum detectable effect estimated (placebo run) against the expected effect
- [ ] Control group fixed for the whole period; eligible group compared as a whole
- [ ] Geo test: comparable areas, pre-test fit checked, nothing else changed
- [ ] Break-even incremental return set from the business's own margins before the test
- [ ] At least two methods per important channel; the gap is explained
- [ ] Result reported with its interval and the decision that follows

## Connects To
- [ch06](ch06-paid-advertising-and-measuring-return.md) 6.6 and 6.12 for attribution and retargeting; [ch10](ch10-experiment-design-and-statistics.md) for test statistics; [ch13](ch13-budget-break-even-and-scaling-paid-spend.md) for break-even and scaling; [ch19](ch19-testing-beyond-the-page-email-outreach-offers-and-prices.md) 19.5 for pop-up incrementality.
- `digital-analytics-and-tracking` for incrementality tooling, mix-model building and consent; `paid-media-management` for platform studies and campaign structure; `scientific-thinking` for causal inference and small samples.
