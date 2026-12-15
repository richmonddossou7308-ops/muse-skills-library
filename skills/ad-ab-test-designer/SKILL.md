---
name: ad-ab-test-designer
description: Designs a valid paid ad experiment with one isolated variable, budget allocation, run duration, and a pre-committed decision rule. Triggers on "design an ad A/B test", "test my ad creative", "how do I know which ad performs better", "ad experiment plan", or "split test [ad element]".
license: MIT
metadata:
  category: marketing
  subcategory: paid-ads
  tags: [a-b-testing, ad-testing, experimentation, paid-ads, cro]
  author: Mehul Jain (https://www.jainmehul.com)
  source: original
  version: 1.0.0
---

# Ad A/B Test Designer

> Ad platforms will tell you a winner — your job is to design the test so the result is actually true.

## When to use this skill
- Designing a controlled ad experiment before running it (creative, copy, audience, format, landing page).
- Auditing a past "test" where the result was ambiguous or misleading.
- Choosing which single variable to test when multiple hypotheses compete.
- **Not** for email A/B testing — use `email-ab-test-planner`; not for general analytics experimentation.

## Instructions
1. **State the hypothesis first:**
   *"Changing [variable] will improve [metric] because [reason based on evidence or insight]."*
   If there's no "because," the team is guessing, not testing.
2. **Isolate one variable.** Everything else — audience, budget, bidding strategy, landing page, schedule — must be identical between variants. Flag and reject any proposed test with multiple simultaneous changes.
3. **Choose the right primary metric** (see Metric table). Secondary metrics are for context, not the decision.
4. **Determine the budget and run duration** using the guidance below — do not cut a test short because one variant looks better early.
5. **Write the decision rule before the test launches** — document significance threshold, MDE, and what action follows each outcome (launch winner, retest, abandon hypothesis).
6. **Choose the right testing mechanism** for the platform (see Platform Setup table).
7. **Document the result** — positive, negative, inconclusive — to build institutional knowledge.

## What to Test (Priority Order)

| Variable | Metric affected | Minimum impressions/variant | Notes |
|---|---|---|---|
| Ad creative (image/video) | CTR, CVR | 5,000–10,000 | Highest leverage; test frequently |
| Primary text / hook | CTR, scroll-stop | 5,000+ | Test one copy angle vs. another |
| Headline / CTA copy | CTR | 5,000+ | Smaller lever than creative |
| Offer (10% off vs. free trial) | CVR | 10,000+ | Highest business impact; needs more data |
| Landing page | CVR | 1,000+ clicks | Often most impactful; outside ad platform |
| Audience segment | CPM, CPA | 5,000+ per segment | Define segments clearly before testing |
| Ad format (static vs. video) | CTR, VTR, CVR | 10,000+ | Formats serve different intent states |

## Budget and Duration Guidance

| Campaign scale | Recommended test duration | Minimum spend/variant |
|---|---|---|
| < $1,000/month | 14 days minimum; treat as directional only | $200+ per variant |
| $1,000–$10,000/month | 7–14 days; wait for 100+ conversions | 20% of monthly budget per variant |
| > $10,000/month | 7 days; statistical significance achievable | Allocate equally; use platform experiment tool |

Rule: never end a test before both variants have reached the minimum impression threshold AND run for at least one full week to account for day-of-week effects.

## Platform Testing Mechanisms

| Platform | Recommended approach | Avoid |
|---|---|---|
| Meta | Ads Manager Experiments (A/B test feature) — ensures clean split | Manual duplicate campaigns — audiences overlap |
| Google Ads | Campaign Drafts & Experiments tool | Running two separate campaigns without holdout |
| LinkedIn | Campaign Manager A/B test feature | Same; avoid manual campaign duplication |
| TikTok | Split Test in Ads Manager | Manual duplication; no holdout guarantee |

## Decision Rule Template (fill before launching)

- **Primary metric:** [open rate / CTR / CPL / CPA / ROAS]
- **Current baseline:** [X]
- **Minimum detectable effect (MDE):** [% relative improvement worth acting on]
- **Significance threshold:** 95% confidence (p < 0.05)
- **Test window:** [start date] → [end date, minimum 7 days]
- **Winner declared if:** variant beats control by ≥ MDE at ≥ 95% confidence
- **Inconclusive if:** neither threshold met at end of window
- **Action on win:** roll winner to full budget; document learning
- **Action on inconclusive:** do not re-test same variable without changing hypothesis

## Guardrails
- Do not declare a winner based on early data — peeking and stopping early dramatically inflates false-positive rates; this is the most common ad testing mistake.
- Do not run the same test twice and call the second run "confirmation" if both were underpowered.
- Platform-reported "winner" badges often use 80% confidence — override this to 95% for decisions that affect budget allocation.
- Statistical significance is not business significance: a 0.5% CPA improvement on a $500/month budget is not worth the operational overhead of a test.
- Do not test creative on audiences that haven't been warmed up — new cold audiences have different response patterns than established warm audiences; compare like for like.

## Output format
A one-page test brief with: (1) Hypothesis, (2) Variable and both variants described precisely, (3) Primary metric + baseline, (4) Budget per variant + run duration, (5) Platform setup instructions, (6) Completed decision rule template, (7) Owner and readout date. Plain structured blocks, not a spreadsheet.

## Adaptation
For small accounts under $2,000/month, reframe all tests as directional learning — communicate this framing to stakeholders so no one acts on inconclusive results as if they were significant. For high-spend accounts, push MDE down to 5–10% relative improvement for actionable signal. For creative-heavy teams running 6+ creative variants simultaneously, use a multi-arm test via platform Experiments rather than individual A/B tests. Always align test duration with the platform's learning phase — Meta typically needs 7+ days to exit the learning phase, so a 5-day test starts before the algorithm stabilizes.
