# Chapter 12: Experiments and Qualitative Evidence

## Purpose
How quantitative data, behavioural tools and direct listening fit together, and how to avoid reading tests too early. Sample size, stopping rules, heatmaps and baselines are in 12.4 to 12.7.

## 12.1 One tool is not enough

**Principle.** No single tool answers every question; a small, consistent set covers quantitative, behavioural and direct-listening needs.

**How it works.** A funnel report shows where users drop; a session-recording or heatmap tool shows how they behave; surveys, chat logs, support tickets and interviews show why. Practitioners observe that how a tool is used matters more than which is chosen. Before testing, inventory existing sources and check that they are consistent and free of errors; a single source can mislead. Support tickets are rich in customers' own phrasing but are an indication, not tested data.

**Moves.**
- Use numbers for how many and how much; use recordings, surveys, tickets and interviews for why.
- Re-check tool capabilities and terms before relying on them.

**Evidence.** practitioner (individual testimonies); general.

**Trade-off.** More sources give richer evidence and more inconsistencies to reconcile.

**Does not hold when.** Traffic is too low for recordings or heatmaps to show patterns.

## 12.2 Small samples and early reading

**Principle.** A test result is read only when the sample is large enough for the size of effect expected; differences of a point or two in a rate need many observations.

**Moves.**
- Compare with your own history; change one thing at a time; write the next test with its single variable and minimum sample (1.4, 1.6).
- Treat segment winners as hypotheses.

**Evidence.** general.

## 12.3 Controlled tests for advertising and content

**Principle.** Causal claims about ads or content need a control group or a one-variable change; attributed results and early winners are provisional.

**How it works.** Holdouts, brand-search pauses, geographic tests and brand-lift studies are described in 7.4; they need volume and a stated metric. One-variable tests on posts and creatives are in 9.7 and 8.5. An early winner can reverse with more data and no official minimum was given in the sources. Qualitative signals count beside the numbers (9.7).

**Moves.** Write the single variable, the measure, the period and the minimum volume before the test starts; log the change (6.6).

**Evidence.** general; practitioner.

**Does not hold when.** Volume is too small; then use longer windows and say the result is uncertain.

## 12.4 Fix sample size and duration before the test

**Principle.** An A/B test measures behaviour reliably only if the minimum effect, sample size and duration are fixed before it starts; stopping at the first moment the result looks significant inflates false positives.

**How it works.** Set the smallest effect worth detecting and the sample size in advance. For a conversion rate, a rule of thumb is n = 16 x p(1 - p) / delta squared per group, where p is the base rate and delta the minimum detectable difference. With repeated checks, false positives rise sharply: a 5 percent threshold checked after every look can reach roughly a quarter of tests (primary-source; the size depends on base rate and number of looks). If you must stop early, choose a sequential design with pre-set checks, or a Bayesian method, before the start. Measuring an ad's effect needs a hypothesis, a main metric, the minimum effect and an analysis plan, all fixed before launch; track click-through rate, cost per click, conversion rate, cost per acquisition and, where possible, incremental sales and brand recall. A proper power calculation is preferable when the stakes are high. Conversions can be reported late and consent or blockers can stop tags, so let the data mature, and check a campaign at one day and seven days while judging the result after the test period, not after the first day; change one variable at a time.

**Moves.**
- Write minimum effect, sample size, duration and stopping rule in the test brief.
- Compare the result with the prediction.

**Evidence.** primary-source (rule of thumb and the repeated-check effect); practitioner (ad-test design); general.

**Trade-off.** Waiting for the planned sample delays a possible winner.

**Does not hold when.** Traffic is too low to reach the sample: use qualitative methods or longer windows and say the result is uncertain.

## 12.5 What an A/B test can and cannot say

**Principle.** An A/B test shows which version performs better on real behaviour, not why; it works for one clear measurable goal and for designs already implemented.

**How it works.** It can detect small differences when traffic is high. Use qualitative methods first to form the hypothesis, then the test to compare versions; define the metric before the test, change one variable (headline, button label, text length) and keep the text scannable in both versions. The test tends to favour short-term results, so combine it with qualitative research. For email, split the list at random into equal groups, send one variant per group, choose the winner on the metric set in advance and send it to the rest (15.2).

**Evidence.** practitioner; general.

**Does not hold when.** The question is which direction to take: the test confirms a choice, it does not generate ideas.

## 12.6 Heatmaps and session recordings

**Principle.** Heatmaps aggregate clicks, scrolling and attention and show where to look; recordings show the single path behind a number; neither shows why or whether a fix works.

**How it works.** Choose one question per page, check the scroll map (what share reaches the key section), then the click map (clicks on elements that are not links suggest people expected a link), then cursor-movement maps; keep a separate view per device. Use recordings of that area for the likely reason, write a variant and test it. Small samples can look convincing while misleading: a vendor guide suggests roughly 2,000 to 3,000 views before drawing conclusions, a rule of thumb; low-traffic pages may not support valid tests, and interviews serve better. Keep heatmaps from before a redesign as a baseline.

**Moves.**
- Treat every finding as a hypothesis and verify it with a test.
- Add recordings or heatmaps only when traffic is high enough to read them (4.5).

**Evidence.** platform-statement (what a heatmap shows; features differ between tools); practitioner (consensus, baseline advice); vendor-benchmark (the views threshold).

**Does not hold when.** Traffic is too low: use interviews.

## 12.7 Measure the current product before a redesign

**Principle.** Before a redesign, measure the current version, so later versions are compared with a baseline.

**How it works.** Run a benchmark and collect analytics on the existing version; keep the baseline and compare the new version against it after launch. The guidance is method-level and gives no figures.

**Evidence.** primary-source (a usability research guide).

## 12.8 Test hygiene: split check, URL tests, segments and copy changes

**Principle.** Before reading a test, verify that the traffic split matches the plan and that tracking and variants work; segment results are hypotheses; and a change in results is not credited to copy without a control.

**How it works.** If the actual traffic split differs from the planned one (for example 50/50), the assignment or tracking has a problem and results may not be reliable; compare the share each variant received with the plan, and if the gap is statistically significant investigate before trusting the outcome (the check detects problems, it does not fix them). Before launch check that each variant renders and each goal fires. For tests on separate URLs, point the variant's canonical tag to the original page and use temporary (302) redirects, not permanent ones, which can pass the signal of the test to the wrong page (one vendor's SEO guidance; check current search guidelines). Decide the few segments that matter in advance (device, new versus returning, traffic source): analysing many segments makes something look significant by chance, some engines correct for multiple comparisons or apply minimum data thresholds (methods differ), and lost tests are reviewed too since a losing variant can win for one group. Sources disagree on interim looks: one says sequential or Bayesian designs permit stopping at any point, another warns that stopping early can still raise false positives even with a Bayesian engine; fix the sample size and end date in advance (12.4) and use the engine's design only as documented. A change in campaign results should not be attributed to copy alone unless a controlled test shows it: check tracking and campaign structure first.

**Moves.**
- Add a split check and a goal-fires check to the launch checklist.
- Pre-register the segments to read; mark any other segment finding "to confirm in a later test".
- Test copy against a fixed comparison with one variable changed (8.5, 9.7).

**Evidence.** platform-statement (split check, segment corrections); practitioner (copy attribution, one agency view on a forum, not a measurement).

**Risk and safe alternative.** Permanent redirects on test URLs: use temporary redirects. Crediting a change to new copy without a control: run a controlled test.

**Does not hold when.** Volume is too low for any split to be read; use qualitative methods (12.6).

## Handoffs
- Statistics and experimental design: `scientific-thinking`, `behavior-and-decision-science`.
- Page and funnel improvement: `conversion-and-paid-growth`.
