# Chapter 7: Attribution, Incrementality and Mix Modelling

## Purpose
How to separate what a platform credits from what advertising caused. The chapter covers the core distinction, models and windows, blended measures, holdouts, the reference source, diagnosis of a drop and self-reported source. Promotion periods are in 14.5; test design is in chapter 12.

## 7.1 Platform credit is not cause

**Principle.** A discovery or prospecting campaign should not be judged by cost per acquisition alone, because platform attribution can credit conversions that would have happened anyway. How it will be judged is declared before launch.

**How it works.** Attribution divides credit among touchpoints of a conversion already observed; it does not say what the ad caused. A holdout test, in which the campaign is switched off in some regions for a period while total sales are watched, answers the causal question. Assisted conversions over a fixed window and new customers from the customer system are complementary measures. Figures from analytics, ad platforms and the business system will not match because models, windows, consent and processing differ (see 2.9).

**Moves.**
- Choose the measures before launch: assisted conversions over a fixed window, new customers from the CRM, and a holdout design.
- Compare total business results, not only platform-attributed ones.
- Compare the same period, time zone and window across tools; trends before absolute values.

**Evidence.** practitioner. Sources disagree: practitioners disagree on whether view-based conversions are meaningful, and one reports that incrementality tools gave no clear result. Check on your own data.

**Trade-off.** A holdout costs short-term sales in the held-out area and gives a cleaner answer than any report.

**Does not hold when.** Volume is too low for a holdout to show a difference; then use longer windows and indirect indicators, and say the result is uncertain.

## 7.2 Attribution models and windows change the numbers, not the facts

**Principle.** Every platform and analytics tool divides credit with its own model and window, so a figure is comparable only under the same model and the same window, and two reports can disagree without either being wrong.

**How it works.** Last-click gives all credit to the final touch and undervalues channels that appear early; data-driven models spread credit over measured interactions. A channel that often appears early and rarely last is a creation channel: last-click will always undervalue it, and a discovery campaign that loses credit under last-click but gains it under data-driven probably assists rather than closes. Attribution still divides credit among measured interactions; it does not show how many sales would have happened anyway. A longer click window reports more sales; windows overlap, so counts under different windows must not be added. View-through conversions (people who saw but did not click) are reported separately by platforms; practitioners warn that they can inflate results, above all in retargeting. Platforms have a stake in what they report, so their default models can credit the same sale in different ways, and none sees every channel. Recent conversions are always under-reported because of processing and conversion lag, and some models revise recent credit for several days. Platforms also withdraw models and windows over time (platform statements describe fixed-rule models and some windows being retired, with historic conversions moved to the default model; re-check).

**Moves.**
- Before comparing periods or campaigns, confirm which model and windows are active; if you change them, annotate the date and do not read the before/after difference as performance.
- Compare last-click and data-driven credit side by side for the same period; the gap shows how much assisting channels contribute.
- Compare the same conversions under a short click window, a longer click window and view-through; a large gap shows how long decisions take and how much credit depends on the window. Choose the window from the buying behaviour of the goal (quick actions need a short window, long purchase cycles a longer one) and treat any specific window recommendation from a practitioner as a starting point, not a rule.
- Put a click-based column beside a view-based column, and compare ads only within the same window; for retargeting of recent visitors consider reading click-only.
- Where repeat purchases count as separate conversions, read a first-conversion metric to approximate unique buyers.
- Trend on closed periods (ended at least a week ago); measure the delay on your own history, for example the share of conversions that appear in the first three days, and treat a dip in the last days as possible lag.
- A customer-journey report sees only tagged sessions and key events: it models part of the path and misses offline sales, impressions without clicks and word of mouth.

**Evidence.** platform-statement (models, windows, retired options, view-through reported separately; snapshot 2026-12-04); general; practitioner (inflation by view-based credit, window recommendations). Sources disagree: sources differ on which windows an account still shows, and on whether view-based credit is meaningful at all; check what your own account returns.

**Trade-off.** A short window is closer to direct impact and understates long cycles; a long window captures cycles and credits more sales that would have happened anyway.

**Does not hold when.** The purchase is instant and the cycle is shorter than the shortest window; then windows barely change the result.

**Risks and safe alternatives.**
- Reading a higher view-based result as proof of performance: check against a click-only figure or a holdout.
- Changing model, window or conversion definition mid-campaign without a note: log it (6.6).

## 7.3 Blended measures: one revenue figure, one spend figure

**Principle.** Platforms claim the same sale independently, so adding channel attributions double counts; a blended ratio built from one revenue figure and one spend figure is the cross-check, and its scope must be fixed.

**How it works.** The blended marketing efficiency ratio (MER) is total revenue divided by total marketing spend (illustration: revenue 200,000 and spend 50,000 gives 4). It does not show which campaign produced a sale and can hide channel waste, and it can fall temporarily during a spend increase because of lag. If channels together claim far more revenue than the blended figure supports, platforms are claiming sales that would have happened anyway. A high channel ROAS can coexist with a blended ratio below break-even. A halo effect (one campaign lifting search or email) is a hypothesis that only incrementality tests can confirm. A single channel is judged on its platform metrics; a multichannel system is judged with aggregate metrics and periodic tests in which a channel is paused or held out. Overlap between platforms is real but its size is not established: measure it.

**Moves.**
- Decide once whether revenue is gross or net and whether spend is media only or includes tools and agency fees; do not change the scope inside a period.
- Compare platform figures, the blended ratio and back-office sales side by side; a wide divergence is usually attribution or reporting lag, to be investigated before changing budget.
- Use platform ROAS for campaign-level decisions and MER for the business trend; compare the two over the same period.
- Do not scale on click-through rate alone.

**Evidence.** platform-statement (definition of the ratio in a commerce-platform guide); general; vendor-benchmark (published target values disagree, one source citing roughly 3 to 5 and another about 5 or more, both depending on margin and stage; context only). Sources disagree on any "good" level: read it against margin, growth stage and mix.

**Trade-off.** Blended figures avoid double counting and lose channel detail.

**Does not hold when.** The business sells through channels outside the revenue figure (marketplaces, retail) that the spend also drives; scope the ratio explicitly.

## 7.4 Incrementality: holdouts, brand pauses and lift

**Principle.** Incrementality, meaning the sales the ads actually caused, is measured with a randomly chosen group that is not exposed; attributed and incremental return answer different questions and are read together.

**How it works.** Hold out a random group from the campaign audience (or pause a channel in some regions), run the campaign on the rest and compare total outcomes; the test needs enough volume to reach significance and platform lift tools have minimum spend and conversion requirements and access limits. Attributed ROAS says how much the platform credits; incremental ROAS from a lift study says how much the ads caused; the two can differ in both directions (a vendor benchmark of several hundred direct-to-consumer brands reports a large gap for branded search and higher-than-reported value for some other channels, with internal inconsistencies in its tables: indication only). Judging top-of-funnel and retargeting with the same last-click ROAS favours retargeting, which reaches people already interested: it often shows the best platform ROAS with the smallest incremental impact, a practitioner hypothesis to test against a holdout. Prospecting is judged on the incremental cost of a new customer against that customer's lifetime value, not on last-click ROAS. Brand search often captures demand that would have arrived anyway, so a controlled pause on brand terms, comparing total sales and not channel conversions, tests whether its value is close to zero; practitioner views differ, and geographic holdouts are harder to set up than they look. In sale periods retargeted buyers who would have bought anyway inflate platform return: compare total efficiency and the share of new customers with the same period of the previous year. Moving budget to the channel with the lowest reported cost per acquisition can reward conversions that would have happened anyway.

**Moves.**
- Before reallocating large sums, compare with overall sales growth and, where possible, run a holdout or pause.
- Before cutting a channel with low measured incrementality, find out why: targeting too narrow, capture of demand that already existed, diminishing returns or weak creative; in a competitive market a defensive role can show as low lift.
- For awareness, test with exposed and control groups drawn at random from the same audience and surveyed on recall and awareness; read the difference, not the raw survey score (access is platform- and account-specific).
- Derive a correction factor from a test (measured effect half of reported gives 0.5), apply it to platform ROAS for everyday decisions and recalibrate each quarter: a crude practitioner method, not a validated one.
- Read discovery channels through indirect indicators (branded searches, direct traffic, blended ratio against spend), which suggest a contribution but do not prove it.
- Judge search on assisted conversions across channels, not by last click only.
- Add a "how did you hear about us" question at checkout and compare answers with attributed sources: a cross-check, not a validated method.

**Evidence.** general; platform-statement (lift-test requirements, brand-lift design); practitioner (retargeting, brand pause, correction factor, checkout question); vendor-benchmark (the cross-brand gap). Sources disagree on whether a brand pause is conclusive; keep both views.

**Trade-off.** A test costs short-term sales or budget in the held-out group and gives a cleaner answer than any report.

**Does not hold when.** Volume is too low for significance; then use longer windows and indirect indicators and say the result is uncertain.

## 7.5 One reference source per decision

**Principle.** Platform figures will not match analytics or sales records, so each decision relies on one reference source chosen for its purpose, and the trend is compared across sources instead of the level.

**How it works.** Use the platform for in-channel changes, owned sales or CRM data for budget allocation across channels, experiments for causal claims. Platform incremental estimates are still estimates and do not replace holdouts or geographic tests. When platform conversions differ widely from your own customer records, the records are the reference and the platform figure is a directional signal. Platform conversion counts can include orders from other channels, so reconcile them with your own orders for the same period and time zone before cutting or scaling. No sourced acceptable-gap threshold between platform and analytics was found; do not use a fixed percentage without a source.

**Moves.**
- Check whether the trend agrees across sources, not whether the numbers are equal; explain any difference before acting.
- State in the report which source decided each figure.

**Evidence.** practitioner (one account about a consent-related gap and one about cross-channel counting); general.

**Does not hold when.** Never as an excuse for a large unexplained gap (2.9).

## 7.6 Diagnosing a drop from the measurement system outward

**Principle.** When results fall, check the data first, then the channel, the funnel phase, the page and the offer, changing one thing at a time and logging each change.

**How it works.** First the data: tags, events, consent, whether real orders match platform counts, duplicate events that can distort attribution. Second the channel: compare CPM, CTR, CPC and conversion rate with the previous period. Third the funnel phase: a creation channel that declines reduces retargeting audiences some weeks later. Fourth the page and offer. A non-converting campaign is diagnosed in the order data, traffic, offer before any change to targeting or budget; during the learning phase avoid cutting early. Redirects can strip click identifiers so conversions vanish from reports while sales stay the same (6.7). Averages hide weak parts: read by channel, compare two comparable periods allowing for conversion lag, and watch volume shifting between automated and parallel campaigns, which can reveal overlap.

**Moves.**
- Insight loop: read, form one hypothesis, change one thing, wait enough conversion time, compare with the same period before the change.
- Log each change in a tracker; changing several things at once makes the cause unknowable.

**Evidence.** general; practitioner (diagnostic order is practice, not an official rule).

**Trade-off.** One change at a time is slow; it is the only way to learn.

**Does not hold when.** An outage or release is already known to have broken tracking; fix that first.

## 7.7 Self-reported source and signals the platform cannot see

**Principle.** Walk-ins, phone calls and word of mouth are hard to see in platform data, so ask people directly how they found you and record the answer next to the platform numbers.

**How it works.** A simple question at the counter, at booking or at first contact ("how did you find us?") gives a measure of social or video impact; a dedicated phone number, a code or keyword mentioned in a video, or a tracked link gives a second trail. Platforms cannot see the real business impact of a video or a post, so the link to outcomes is built by you. The answers are self-reported and do not prove which post caused the visit; a video and a sale happening together do not show that one caused the other, so compare periods with and without the video before claiming an effect.

**Moves.**
- Record the answer per new customer in the customer system; review the split monthly beside tagged-link results (2.10).
- Use a code or keyword as one signal; read it with the caveats in 2.10.
- Compare periods with and without the activity before drawing conclusions.

**Evidence.** practitioner (one suggestion, not verified at scale); general.

**Trade-off.** Cheap and rough: it adds a view, not a measurement.

**Does not hold when.** Customers cannot recall the source (long cycles, several touches); use it as a hint only.

## 7.8 Attribution model families and why credit is not cause

**Principle.** Attribution divides credit among touchpoints of a conversion already observed; incrementality asks how many conversions happened only because of the advertising. The first describes the path, the second needs an experiment.

**How it works.** Three families exist: single-source (first or last touch), fractional (credit split among touchpoints) and algorithmic or probabilistic (statistics or machine learning on converting and non-converting paths). Rule-based models split credit by a fixed rule (last click, linear, time decay, position-based), so results reflect the rule, not the customer data; last click ignores every other contact. Algorithmic models estimate each touchpoint's contribution from the account's own data by comparing the actual path with a scenario in which that touchpoint is absent; they work per advertiser and per conversion event, and depend on data-sharing settings. The Shapley value divides a total result among channels by each channel's average marginal contribution across all orders in which channels can join (it satisfies efficiency, symmetry, linearity and null-player properties); the number of combinations grows quickly, so approximations are used, and it shares credit fairly without measuring causality. Branded search and retargeting often take the sale on last click even when the buyer had already decided. A comparison of people who saw an ad with people who did not overstates the effect when platforms show ads to people already likely to buy: the exposed group is selected from the start, and statistical adjustment of existing observational data alone usually does not remove that bias. Randomised assignment with an eligible but unshown control group makes the groups comparable; survey respondents and newsletter subscribers are already-engaged samples, not the whole market.

**Moves.**
- Identify which model a report uses before reading any channel figure; compare channel results across at least two families.
- Learn the rule-based names so old reports can be read; prefer data-driven or experiment-based views for decisions.
- Use algorithmic credit to allocate attention, an experiment for the causal question.
- Expect holdouts to cost reach and say so.

**Evidence.** platform-statement (definitions and algorithmic description from help pages: names, defaults and supported models change, re-check); general (families, Shapley, selection bias). Classification comes from a reference work; tools may name models differently.

**Trade-off.** Experiments answer single questions slowly; attribution answers every day with less certainty.

**Does not hold when.** Volume is too low for a control group to differ; then use indirect indicators and mark the result uncertain (7.4).

## 7.9 Carryover, mix modelling and a shared calibration layer

**Principle.** Advertising keeps influencing sales after exposure, and aggregate modelling can estimate base versus incremental effect without personal data, but it is a model anchored by experiments, not a measurement.

**How it works.** Carryover (adstock) means same-day attribution misses part of the effect: allow a lag window before reading a campaign and use longer tests for long-term brand effects; its length is a model concept that differs by product and medium. Marketing mix modelling uses regression on time series of sales and spend, splits baseline sales (demand, seasonality, price, promotions, distribution, brand) from marketing-driven sales, models adstock and saturation (diminishing returns), simulates budget splits and is calibrated with controlled experiments before money moves. It needs no cookies or personal data because it works on totals over time (by category or area when privacy limits individual tracking), but it captures mainly short-term effects, may undervalue brand, favours channels with precise timing, is sensitive to omitted variables and to spend that moves together with other factors, and is unstable for new products with little history. Attribution serves daily tactical optimisation and is not the truth about channel value; experiments answer single causal questions; a mix model redistributes budget strategically, anchored by experiments. Keep the three in one shared calibration layer so they feed each other, and when attribution and the model disagree let an experiment decide; teams sometimes own them separately, which is why a shared layer helps. For a small business, testing comes before a complex model: change spend in one area, compare with a control and set the objective as profit, not clicks. Out-of-home and similar media do not fit a digital attribution model: estimate how many incremental customers break even, compare exposed and control areas, watch brand searches, direct traffic and store visits, and use a dedicated URL or phone number as one response signal (practitioner method; a geographic comparison needs enough zones and time). For bookings or seasonal sales the right metric is incremental bookings, not clicks: compare with a control, time ads near travel dates, and remember price and availability also move results.

**Moves.**
- Build the chain in order: consent and first-party data, one customer profile, clear events, then attribution, then a model check calibrated by experiments; the last link is the most fragile.
- Compare results with the same season last year (10.3), not only with the previous month.
- Move budget only where the test evidence justifies it, keeping a control.

**Evidence.** general (adstock, saturation, limits, roles); platform-statement (aggregate modelling needs no personal data: the package publisher's own statement); practitioner (out-of-home method).

**Trade-off.** A mix model is slow and coarse but survives tracking loss; attribution is fast and fragile.

**Does not hold when.** There is too little history, spend or variation in spend for a model to separate effects (new product, flat budget).

## 7.10 Inputs of a mix model and generalising tested lift

**Principle.** The inputs of a mix model (a sales series as the outcome, spend per channel, promotions, price, distribution and season) and the adstock and saturation curves, usually one pair per channel, are in 7.9. Here only the generalisation step: randomised tests on a sample of tactics can train a lift prediction model that carries measured lift to campaigns never tested, provided its predictions are checked.

**How it works.** Run randomised experiments on a sample of tactics, fit a model that predicts lift from campaign features, then compare its predictions with new tests.

**Moves.**
- Before fitting, confirm the input set and the per-channel curves from 7.9.
- Treat the lift-prediction model as a hypothesis until new tests confirm it; do not use it for untested campaigns before that.

**Evidence.** general (inputs and transformations); the generalisation method comes from a secondary reference, not verified in a primary source, and needs validation.

**Trade-off.** More inputs fit history better and need more data to stay stable.

**Does not hold when.** There is too little history or variation in spend (7.9), or tested tactics differ too much from untested ones.

## Handoffs
- Signals feeding the platform: chapter 6. Reconciliation: chapter 2.9. Paid-media economics: chapter 8; `paid-media-management`, `conversion-and-paid-growth`.
