# Chapter 10: Experiment Design and Statistics

## Core Idea
An experiment is a controlled way to learn whether one change caused one outcome. Conversion work is a loop: measure where value is lost, explain why with qualitative evidence, test a hypothesis, record the lesson, repeat. The method matters more than any single winner: decide the question, the metric, the sample and the stopping rule **before** the data arrives, and read the result as a range, not as a headline. This chapter extends the test basics of [ch03](ch03-calls-to-action-forms-trust-and-testing.md).

## 10.1 The testing process
- **Principle**: An effective programme is a repeatable sequence.
- **How it works / sequence**: Find opportunities in the data -> set goals and metrics -> write and prioritise a hypothesis -> verify tracking on every variant -> run with random assignment -> analyse -> document. Before testing at all: make sure key actions are tracked as events, fix evident usability errors, then test, then review periodically. A test on a broken funnel gives distorted results.
- **Moves**: Keep a shared log (hypothesis, metric, dates, owner, result, decision, lesson), a fixed review cadence and a written rule on who decides. Keep one loop of backlog -> prioritisation -> short sprint -> test -> analysis -> record. Prefer initiatives that compound over one-off spikes.
- **Evidence**: general; a starting point for small teams.
- **Does not hold when**: The funnel is not tracked or has obvious friction; fix that first and remove it from the test list.

## 10.2 A hypothesis that can be wrong
- **Principle**: Start from evidence, not opinion, and write the hypothesis so that data can refute it.
- **Moves**: Template: "Because [evidence], we believe [change] will produce [effect] for [segment], measured by [metric]." A shorter form: "if I change X, metric Y will rise, because Z". If the evidence part cannot be filled in, return to the data or to interviews. Qualitative findings suggest causes; only a controlled test shows whether a change works.
- **Evidence**: general; a practical template, not a standard.
- **Does not hold when**: The change is a plain bug fix (a form that errors out); fix it and compare before and after with care, without a test.

## 10.3 Metrics: one to decide, guardrails to protect
- **Principle**: Each experiment has one primary decision metric chosen before launch, secondary metrics, and guardrail metrics that must not get worse.
- **How it works**: Guardrails are things like script errors, support contacts and page load time; a guardrail regression is a reason to stop or investigate. With many metrics and no real effect, a false "significant" result becomes likely: with 25 independent metrics at the 95% level, at least one is expected to look significant by chance in most runs.
- **Moves**: Decide with one metric and treat the rest as exploratory. If teams care about conflicting metrics, agree the decision criterion in advance, for example a weighted combination tied to long-term goals. Judge ads and pages by cost per purchase or per qualified lead, not by click-through alone.
- **Evidence**: primary-source for the paper-based method and the arithmetic.
- **Does not hold when**: The primary metric is too slow to observe; then use a validated early proxy and say so.

## 10.4 Choosing the test type
- **Principle**: The question decides the design. One variable: an A/B test. Several variants of one element: plan a correction for multiple comparisons. A redesign: a split-URL test. Interest in a feature that does not exist yet: a fake-door test (a visible entry point that measures intent before building it, with an honest message afterwards).
- **Moves**: Choose the simplest design that answers the question. With several variants the chance of at least one false positive grows with the number of comparisons. Split-URL set-up: 10.13.
- **Evidence**: general.
- **Does not hold when**: A fake door would mislead customers about availability; show a clear notice or use an interview instead.

## 10.5 Sample size, duration and the stopping rule
- **Principle**: Sample size depends on the baseline rate, the minimum detectable effect, the significance level and the power, and is calculated before the test.
- **How it works**: A common setting is 80% power. A rough rule for conversion rates is about 16 x p x (1 - p) / d^2 users per variant (d = absolute minimum effect), and about 21 instead of 16 for 90% power. Illustration: a 10% baseline and a 1-point minimum effect gives roughly 14,400 users per variant; use a proper calculator for real decisions. Fix the duration from the calculation, round up to whole weeks so weekdays and weekends are covered, add margin for a monthly cycle, and avoid holiday periods that do not generalise.
- **Moves**:
  - Stopping at the first significant result before the planned sample inflates false positives far above the nominal 5%; in one published worked example, stopping at the first 5% significance made the chance of declaring a winner for a variant that changes nothing about 26% instead of 5% (roughly a quarter under repeated looks); the exact rate depends on the design. Fix the stopping rule (by user count or date) in advance. If you must look early, use sequential boundaries set before the test.
  - Vendor minimums (a week or two, a few hundred conversions per variant) are rules of thumb from one provider, not universal.
  - Very long tests can see the same visitor in both variants when browsers expire client-side first-party identifiers; check current browser behaviour.
  - With low traffic, extend collection rather than close early, or switch to larger changes and qualitative methods. A DIY test that only assigns variants gives no reliable statistics; compute the required sample from your current rate before starting and compare over fixed periods rather than before and after.
  - Small tests detect only large differences; if weekly results swing by a large share of the base, a small effect is invisible.
- **Evidence**: practitioner for the rule and the illustrations; primary-source for the stopping and duration principles.
- **Trade-off**: A longer test delays decisions and exposes more traffic to a loser; sequential designs shorten tests only when the effect is large.

## 10.6 Overlapping tests
- **Principle**: Several independent experiments, each splitting users half control and half test, are generally better than dividing the whole population into several small groups. Interactions between experiments are usually weaker than main effects.
- **Moves**: Run independent tests in parallel with random assignment. Abandon parallel testing only when you have a clear reason to suspect an interaction (two changes to the same element).
- **Evidence**: primary-source.
- **Sources disagree:** an earlier section of this skill ([ch03](ch03-calls-to-action-forms-trust-and-testing.md), 3.5) advises avoiding several simultaneous tests on overlapping pages, which is the safer rule for small sites with little traffic and shared pages. The experimentation literature supports parallel independent tests when assignment is random and traffic is large. Decision rule: parallel tests need independent random assignment and enough traffic per test; otherwise run them in sequence.

## 10.7 Quality checks before reading a result
- **Sample ratio mismatch**: If the observed split between variants differs from the plan, the assignment is broken (for example client and server disagree). Run a chi-square check on assignment counts with a strict threshold and investigate before reading anything. Start with a small traffic share, run an A/A check, then raise the share.
- **Too good to be true**: A surprisingly good result is far more often an error than a finding. Re-check instrumentation, data joins and calculations. A result that survives is still not proof.
- **Bots and outliers**: Check the share of automated traffic and look for outliers before believing a win; check logs before reporting.
- **Novelty and habituation**: Early results can mislead; read the trend over time, not only the cumulative number. Judge on long-term metrics where possible, since a short-term metric can reward confusing designs.
- **Segments**: Segment results by device, source and new versus returning visitors; a variant can win on one and lose on another, and a segment can reverse the total.
- **Evidence**: primary-source for these checks as published by large experimentation programmes; the share of tests with a mismatch and of bot traffic is platform-specific, so measure your own.

## 10.8 Reading the result
- **Principle**: Read a result as a range. An improvement whose confidence interval crosses zero is promising but not conclusive.
- **Moves**: Compute the difference, its standard error and an interval; if the interval includes zero, keep running to the planned sample. Choose the statistic by data type (a test for means, an exact test for small-count rates such as clicks, chi-square for counts) and check for underpowered tests and slow pages that distort one variant. A statistically significant result is not automatically worth acting on: compare the effect size with the cost of keeping the change. A null result is still information: it lets you choose freely between variants. A result does not transfer automatically to another page or season.
- **Evidence**: general; the numeric method uses a normal approximation, so check it on your data.
- **Does not hold when**: Data are very sparse; use an exact method or more data.

## 10.9 Most tests do not win
- **Principle**: Most experiments do not produce a winner, so plan a series and value what each test teaches.
- **Moves**: Log every hypothesis, result and lesson, including losers. Budget for many tests and report results as tested evidence, not as promised uplift. A testing vendor reports that only a minority of tests win; the figure is self-interested, so use it only as a reminder.
- **Evidence**: vendor-benchmark.
- **Risk**: Planning a fixed sales uplift from one test. *Safe alternative*: budget for a series of tests.

## 10.10 Prioritising ideas
- **Principle**: Rank ideas by expected impact and effort, cheapest high-impact first, one main change at a time.
- **How it works**: ICE scores Impact, Confidence and Ease (1 to 10; averaged or multiplied) and opens a discussion; RICE adds a reach factor when audiences differ. Define Impact against one metric common to all ideas, define Ease precisely (for example as the inverse of person-weeks), and write beside every Confidence score the evidence that justifies it; with no evidence, the score is low.
- **Moves**: Alternative: sort ideas into three confidence funnels: low-confidence ideas are validated cheaply first, medium-confidence ideas are tested, high-confidence ideas are delivered. Test one segment-channel-action combination at a time so each effect stays visible, with objective, metric, control segment and duration written.
- **Evidence**: practitioner. Scores are subjective and skewed by group anchoring.
- **Risk**: Inflated Confidence turns the ranking into opinion. *Safe alternative*: weight confidence by type of evidence and give opinions little weight.

## 10.11 Testing incentives and behaviour pushes
- **Principle**: To test whether pushing customers to repeat a high-value behaviour raises their value, split them into an incentive group and a control group and compare purchases and customer value after a set period.
- **Moves**: Set the success threshold and duration before launch; compare by cohort; check that the gain is profitable (a generous incentive raises revenue and lowers margin); repeat the measurement months later, since lifetime value changes when retention changes.
- **Evidence**: general.

## 10.12 Idea quality, multiple variants and small teams
- **Principle**: A test can only pick the best of the variants you give it, so idea quality limits the result; a test needs enough conversions and time, and the thresholds quoted by different sources are inconsistent.
- **Moves**: Start from user research and a clear hypothesis, fix obvious usability problems, then test one change at a time with traffic split evenly. Set threshold and run length before starting and do not call a winner earlier; for the arithmetic of several variants, the correction of the threshold and the procedure for reading a result see [ch19](ch19-testing-beyond-the-page-email-outreach-offers-and-prices.md) 19.1-19.2. For a small team with few contacts per week a formal test is often not significant: rough sequential tests and interviews are the alternative, and an inconclusive test still cost time. Multiple tests per page, email, outreach, pop-up and price tests are in ch19.
- **Evidence**: primary-source for the principle; platform-statement for one suggested threshold.
- **Sources disagree:** a platform guide suggests about a thousand visitors per variant, a high confidence level and full weeks; a practitioner thread suggests about a hundred conversions per variant and at least a week, as experience, not a standard. Check your own statistics before calling a winner.

## 10.13 A test as a controlled sequence, with a pre-launch record
- **Principle**: An A/B test is a randomised controlled experiment: traffic is split at random between a control and a variant and the outcomes are compared. It establishes a causal link between one change and an outcome, not merely a change in numbers, and a losing test still teaches something.
- **How it works / sequence**: One goal, one element (headline, image, call to action or price), a fixed split, a fixed period; then, if the variant wins against the planned criteria, send all traffic to it and make it the new control. Verify tracking before the start and watch for problems while it runs. The primary metric matters: a different metric can change which variant wins, and a click metric can disagree with purchases, so follow the outcome down to the final sale where possible. The aim is fewer wrong decisions, not a higher percentage in itself.
- **Moves**:
  - Duration: run at least one, preferably two, full business cycles (often two to four weeks, in whole weeks). To estimate it, multiply the sample needed per variant by the number of variants and divide by average daily visitors; set the baseline and a realistic target from your own history (one, three and six months). Do not extend a test only to gather more sample: deleted cookies and device switching pollute long tests, and seasonality can distort very long ones. **Sources disagree:** 10.5 advises extending collection when traffic is low; the two fit together as follows: extend within the planned cycles, and if the sample is still not reached, switch to a larger change or qualitative methods rather than letting the test drift.
  - Recurring design errors to check before launch: several variables changed together; samples too small; stopping early or peeking; slicing results into many segments until one looks significant; ignoring a bad traffic split.
  - Pre-launch record: one primary metric, a calculated sample, a fixed end date, verified tracking and split, and no other change running on the same page. During the test do not read results early. Afterwards write the hypothesis, screenshots of control and variant, the result, the decision **and the reason for it**, and what was learned, even if the variant lost; review this log before proposing a new test so none is repeated. A shared spreadsheet is enough. Date every insight and note the page and traffic source: results change with seasons and sources.
  - A test on a small list may not support a firm conclusion: label the result indicative and repeat it at the next occasion.
  - Variants on separate URLs: keep the original as the canonical page and use a temporary (302) redirect, the standard search-safe set-up (check current guidance). Keep each tested population large enough; isolating every test reduces statistical power, which one practitioner uses as a reason not to isolate all of them.
  - Parallel tests: give each test its own random allocation, keep overlapping tests on independent elements of the page or message, and where two treatments together could produce a poor experience, run them in separate lanes; check the groups where both tests apply and where neither does to see whether effects add up. The position that overlapping is the default is debated: see 10.6.
  - Build a test-and-learn routine: management support, tests built into the workflow, neutral results kept visible. Extend a winner to similar pages only after checking that the context is similar.
- **Evidence**: platform-statement for the sequence, record and cycle advice; general for the rest.
- **Risk**: Honest variants only. A/B testing is lawful, and titles, images, colours and section order can be tested freely, but price, offer and scarcity shown in any variant must be true. *Safe alternative*: test copy and layout, or disclose the difference.
- **Regulated topic** (price display and commercial practices, Italy/EU, snapshot 2026-12-04): verify the current text.

## 10.14 Reading a complex test; choosing what to test
- **Principle**: A complex test is read on three things together: statistical significance, the practical size of the improvement, and whether the other metrics agree. Each extra look, variant, metric or segment raises the chance of a false positive.
- **Moves**:
  - Compare the gain with the cost of the change and with the secondary metrics. Decide the segments before the test and analyse them only when each has enough traffic; treat results from many segments as hypotheses to test. The more often a test is checked, the stricter the threshold must be: decide the number of looks in advance and adjust, or check only at the end ([ch19](ch19-testing-beyond-the-page-email-outreach-offers-and-prices.md) 19.1).
  - A variant can win overall and lose on one segment, such as mobile. Compare the segment's share of traffic and its value per order with the overall result, then decide whether to keep the variant, change it for that segment, or run a second test on that segment only.
  - Tests of **positioning** change the promise ("fastest" versus "simplest", or two audiences), not cosmetic details such as button colour. A test shows which written variant wins, not why; ideas judged from one weak implementation can be discarded, and variants built only from internal opinion may never include the best option.
  - Scoring grids: ICE/RICE basics in 10.10; PIE swaps confidence for potential; PXL replaces the subjective scores with yes/no questions scored 1 or 0, which reduces opinion. RICE multiplies reach, impact and confidence and divides by effort (person-months); one published scale scores impact 3, 2, 1, 0.5 or 0.25 and confidence 100%, 80% or 50%. Label reach and impact as estimates for a new business and update them with real data. Sort ideas into implement (obvious fixes), investigate, and test (data-based). Prerequisites for other work may need to go first.
  - Remove obvious friction (hidden shipping or tax costs, a long checkout, a slow page) before fine-grained tests. Why optimise at all: with traffic constant, a higher conversion rate raises orders in proportion (for example 10,000 monthly visits moving from 1% to 1.5% gives 50% more orders), which is often cheaper than buying the same orders as traffic; compare the two routes.
  - Instrument each step with events (scroll, form start, submit), remove exit links that scatter traffic and check repeat visits: many conversions come on the second or third visit.
- **Evidence**: platform-statement for the reading method and scoring conventions; general for the rest. Scores still need consistent raters.
- **Does not hold when**: Traffic is very low; use interviews and observation first ([ch17](ch17-small-site-testing-and-turning-findings-into-decisions.md)).

## Common Mistakes
- Peeking daily and stopping at the first favourable peak.
- Many metrics, one of them "significant".
- Several variants with no correction and no sample plan.
- Reading before checking assignment counts.
- Treating a neutral test as a failure and not logging it.
- Running tests on a funnel with unfixed errors.
- Transferring one test's result to another page unchanged.

## Checklist
- [ ] Hypothesis with evidence, change, segment, metric
- [ ] Primary metric, secondaries and guardrails written
- [ ] Sample size, duration (whole weeks) and stopping rule fixed
- [ ] Tracking verified on every variant; assignment counts checked
- [ ] Result read as an interval; effect size compared with cost
- [ ] Test, result and lesson logged

## Connects To
- [ch01](ch01-diagnosing-a-site-that-does-not-convert.md) for locating the loss; [ch03](ch03-calls-to-action-forms-trust-and-testing.md) for CTA and user tests; [ch09](ch09-growth-models-loops-and-metrics.md) for the model that sets the metric.
- `scientific-thinking` for statistics and small samples; `digital-analytics-and-tracking` for event design and testing tools; `paid-media-management` for ad-creative testing inside a platform.
