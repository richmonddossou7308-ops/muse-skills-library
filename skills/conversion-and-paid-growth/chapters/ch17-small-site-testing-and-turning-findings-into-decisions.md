# Chapter 17: Small-Site Testing and Turning Findings into Decisions

## Core Idea
Conversion optimisation is a **series of small decisions, not a taste contest**: observe where visitors stall, write a hypothesis, change one thing, measure, repeat. On a small site the traffic often cannot decide small changes, so the discipline is to diagnose first, test large changes or upstream surfaces, and close every analysis with an action and the number that would prove it wrong. This chapter adds practice to the statistics of [ch10](ch10-experiment-design-and-statistics.md) and the test basics of [ch03](ch03-calls-to-action-forms-trust-and-testing.md).

## 17.1 Diagnose before testing
- **Principle**: Separate traffic, offer and friction before changing the page. If traffic is the real problem, no headline test fixes it.
- **Moves**: Find test ideas from observation: session recordings, scroll maps, recurring support questions. Score each idea by impact, confidence and effort and start with high-impact, low-effort ones ([ch10](ch10-experiment-design-and-statistics.md) 10.10).
- **Evidence**: general; a common scoring habit, not a measured method.
- **Hand-off**: The audit order is [ch01](ch01-diagnosing-a-site-that-does-not-convert.md).

## 17.2 Which elements usually weigh most
- **Principle**: Elements differ in expected impact on conversions, so test the heavy ones first.
- **How it works**: A rough order, highest to lowest: value proposition and headline; offer and price; proof and where it sits; call-to-action text, position and number; length and structure; number of form fields; images and video; speed (main content loaded within the public 2.5-second standard noted in [ch01](ch01-diagnosing-a-site-that-does-not-convert.md) 1.8).
- **Evidence**: general. A general ordering, not universal; check it against your own data.

## 17.3 One variable, a written hypothesis, a stable assignment
- **Principle**: Change one variable per test unless traffic supports a multivariate test; otherwise a winner cannot be attributed. A test is a source of learning as well as a decision.
- **Moves**: Write "if I change X, metric Y will rise, because Z". Pick a primary metric (for example form conversion) and a control metric (lead quality or revenue). Split traffic at random and in a stable way so each user always sees the same variant, and log every assignment. A test compares a control with a variant, with one element changed, a stated hypothesis and goal, and a significance check at the end; very small segments produce false positives. Do not change the page while the test runs, and avoid anomalous peaks such as sales or newsletter days.
- **Evidence**: platform-statement for the method as one experimentation vendor documents it; general.

## 17.4 When traffic is low
- **Principle**: Sample size depends on the baseline rate, the smallest effect you want to detect, power and significance; the smaller the effect, the more data.
- **How it works**: The rule of thumb n = 16 x p x (1 - p) / d^2 per variant (see [ch10](ch10-experiment-design-and-statistics.md) 10.5) gives, for a 50% baseline and a 5-point effect, about 1,600 observations. Use a proper calculator with your own inputs for real plans; one public calculator example with a 10% baseline needed about 2,500 per variant for a given effect, entirely dependent on inputs.
- **Moves**:
  - Compute the sample before starting and compare it with the traffic you have. One practitioner estimated six to eight weeks to detect an improvement below 20% on a small page; calculate yours.
  - If the test would take many weeks, fix the obvious problems and measure before and after, with caution about seasonality.
  - Test strong changes rather than micro-variants; test further upstream, on ad text or email subject lines where volumes are higher; use qualitative research, showing the page to a few target users.
  - For small-budget tests of offers or hooks, declare thresholds first and expect too few purchases to name a winner when the price is high or the budget small. Compare the purchase count reported by the ad platform with the analytics tool (they will not match); the checkout check with consent refused and on mobile is in [ch13](ch13-budget-break-even-and-scaling-paid-spend.md) 13.8.
- **Evidence**: primary-source for the sample-size rule; practitioner for the duration estimate (traffic-dependent).
- **Regulated topic** (consent and tracking, Italy/EU, snapshot 2026-12-04): verify the current text.

## 17.5 Running and reading, additions to ch10
- **Moves**:
  - Decide the end point in advance and analyse once at the end. Stopping at the first significant look inflates false wins (about 26% instead of 5% in the worked example in [ch10](ch10-experiment-design-and-statistics.md) 10.5). *Safe alternative*: pre-set the sample.
  - Run in full cycles of at least one to two weeks so every weekday is included; document each test (hypothesis, dates, result, decision).
  - At the end check that the planned sample was reached, then read the size of the effect, not only who won. A variant can be significant and worth a few tenths of a point; an interval that includes zero means no clear difference. Interpreting intervals needs basic statistics: ask someone who knows them when the decision matters.
  - Plan segments (device, source, new versus returning) before the test; segments checked after the fact are a source of false findings. A variant can win on desktop and lose on mobile. Judge quality too: more leads that close less often are not a win. Allow time for conversions to be reported before deciding.
  - An inconclusive test is information: the element does not weigh enough to be distinguished at this traffic level. Record it and try a stronger hypothesis. Implement a winner only if the gain justifies the effort and re-check after some weeks that it holds. A log of tests with hypothesis, result and learning is worth more than a single win.
- **Evidence**: primary-source for the stopping illustration and interval reading; general for the rest.

## 17.6 From insight to action
- **Principle**: An insight is worth something only if it changes a decision. The chain is: data, interpretation, action, verification metric.
- **How it works**: Example pattern: most revenue comes from a few products (data); the others have low margin (interpretation); concentrate budget on the strong products and use the others in bundles (action); check contribution per session after two weeks (verification).
- **Moves**: Close every analysis with three lines: what I will do, when I will recheck it, and which number would show I was wrong. Typical links: break-even above current ratio: 13.2; if cohort value falls, look at audience and offer; if payback is longer than available cash, cut budget or move the offer toward a second purchase ([ch13](ch13-budget-break-even-and-scaling-paid-spend.md)). (weekly decision: 16.9)
- **Evidence**: general. Rules of thumb; the right action depends on the business.

## 17.7 When a result is not a result
- **Principle**: A single metric moving is not a finding until the chain behind it is checked.
- **Moves**: Diagnose which link broke first: revenue is traffic x conversion rate x average order value (x repeat purchase where customers come back). Decide on a campaign change only after that. The split is a convention, not a law.
- **Evidence**: general.

## Common Mistakes
- Testing before diagnosing traffic, offer and friction.
- Several changes in one variant.
- Stopping at the first favourable peak.
- Choosing segments after seeing the data.
- Treating an inconclusive test as a failure and not logging it.
- Analyses that end in a chart, not an action.

## Checklist
- [ ] Traffic, offer, friction separated before any test
- [ ] Ideas scored; heavy elements first
- [ ] Hypothesis, primary and control metric, stable assignment
- [ ] Sample computed against available traffic; upstream or qualitative route if too slow
- [ ] End point, whole weeks and segments fixed in advance
- [ ] Effect size and interval read; inconclusive results logged
- [ ] Each analysis closed with action, recheck date and falsifying number

## Connects To
- [ch10](ch10-experiment-design-and-statistics.md), [ch03](ch03-calls-to-action-forms-trust-and-testing.md), [ch14](ch14-single-action-landing-pages.md), [ch13](ch13-budget-break-even-and-scaling-paid-spend.md).
- `scientific-thinking` for small samples and evidence; `digital-analytics-and-tracking` for event design.
