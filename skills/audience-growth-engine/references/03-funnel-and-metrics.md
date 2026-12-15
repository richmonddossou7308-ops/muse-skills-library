# 03 Funnel and Metrics

Phases 4 and 5 of the Audience Growth Engine. Outputs `growth-os/Audience-Funnel.md` and feeds `growth-os/Metrics-Dashboard.md`.

A funnel is a number chain. Awareness, follow, email, customer. Each stage has a conversion rate. This reference defines every metric and gives the funnel-math worksheet.

---

## §A. The Audience Funnel (Phase 4)

Four stages. Each stage loses people. The rate of loss at each stage is the conversion rate. The funnel is fixed one stage at a time, starting with the worst rate.

```
Stage 1: AWARENESS   -> impressions / views / reach     (top of funnel)
              | conversion: visit rate
Stage 2: FOLLOW      -> followers / subscribers on channel
              | conversion: email-capture rate
Stage 3: EMAIL       -> email list (the owned audience)
              | conversion: customer rate
Stage 4: CUSTOMER    -> paying customer                  (bottom of funnel)
```

### Why email is the load-bearing stage

Followers are rented. The platform owns them and can throttle reach overnight. Email is owned. A 1000-person email list reaches 1000 people every send, at a 30-40% open rate, regardless of any algorithm. The funnel exists to move rented attention to owned attention, then to revenue.

The metric: an email subscriber is worth 5-10x a follower in conversion terms. The funnel optimizes for email capture, not follower count.

### The funnel as a worked number chain

```
AWARENESS:  20000 impressions/week
   x visit rate 2.5%            = 500 profile/link visits
FOLLOW:     500 visits
   x follow rate 4%            = 20 new followers/week
   (cumulative followers grow; this is the weekly add)
EMAIL:      20 new followers/week
   x email-capture 8%/month on follower base
   + lead magnet capturing visits directly
                                = ~30 new email signups/week (blended)
CUSTOMER:   30 email signups/week
   x customer rate 2%          = 0.6 customers/week from new signups
   + existing list nurture     = 2-3 customers/week blended
```

Each rate is measured weekly. The skill finds the stage with the worst rate versus its target range, then fixes that stage first. Fixing a 0.5% visit rate returns more than polishing a 3% customer rate.

### The bottleneck rule

The funnel's throughput is capped by its worst stage relative to target. If awareness is strong but email-capture is 1% (target 8%), more awareness just wastes traffic. Fix the email stage first. The skill identifies the single worst stage and refuses to optimize any other stage until it is fixed.

### Funnel Falsification (Phase 4)

> Is every stage rate a measured number, or an assumed one?

Assumed rates produce a fantasy funnel. If the operator has not measured email-capture, the funnel marks it `_(not yet measured)_` and the first week's job is to instrument it. A funnel built on assumptions is a hypothesis, not a plan.

---

## §B. The Metric Stack (Phase 5)

Seven metrics. Each with a formula and a target range. These populate `Metrics-Dashboard.md`.

### 1. CAC (Customer Acquisition Cost)

```
Formula:  CAC = (ad spend + (operator hours * hourly rate) + tools) / customers won
Example:  ($200 ads + 24 h * $50 + $50 tools) / 8 customers = $1450 / 8 = $181 CAC
Target:   below LTV / 3. For a $300 offer with $316 LTV, CAC must stay under $105.
```

CAC includes time. "Organic is free" is the most expensive lie in growth. An operator's hours have an opportunity cost. Count them or the CAC is fiction.

### 2. LTV (Lifetime Value)

```
Formula:  LTV = average revenue per customer across the full relationship
One-time: LTV = price + (upsell price * upsell take rate) - refunds
Recurring: LTV = monthly price * average months retained
Example:  $300 + ($90 * 0.18) - refunds = $316 (one-time)
          $50/mo * 14 months = $700 (recurring)
Target:   the lever to raise. Upsells, retention, and price all lift LTV.
```

### 3. LTV:CAC (the ratio)

```
Formula:  LTV:CAC = LTV / CAC
Example:  $316 / $181 = 1.75:1
Target:   3:1 minimum to scale. The single most important growth number.
```

| LTV:CAC | Verdict |
|---|---|
| under 1:1 | Losing money per customer. Stop spending. Fix the funnel or the offer. |
| 1:1 to 3:1 | Surviving, not scaling. Fix the worst funnel stage before any paid spend. |
| 3:1 to 5:1 | Healthy. Green to scale the winning channel. |
| over 5:1 | Under-investing. The funnel can absorb more spend. Increase the budget. |

### 4. CTR (Click-Through Rate)

```
Formula:  CTR = clicks / impressions
Example:  150 clicks / 10000 impressions = 1.5%
Target:   organic post 1-3%, cold ad 0.5-2%, email 2-5%.
```

CTR measures the hook. Below range means the hook is weak. The fix is the first line, the thumbnail, or the subject line, not more impressions.

### 5. Conversion % (per stage)

```
Formula:  stage conversion = people who advanced / people at the stage
Targets:
  visit to follow:     2-5%
  follow to email:     5-10% (monthly on follower base, blended with lead magnet)
  email to customer:   1-3%
```

Each stage has its own target. The skill compares actual to target per stage and ranks the gaps. The biggest gap is the first fix.

### 6. $/signup (cost per email signup)

```
Formula:  $/signup = total spend / new email signups
Example:  $250 spend / 80 signups = $3.13 per signup
Target:   organic $0-3, paid $1-10 depending on niche.
```

This is the leading cash metric. It moves weeks before revenue moves. A rising $/signup is an early warning the funnel is degrading.

### 7. Payback Period

```
Formula:  payback = CAC / (revenue per customer per month)
One-time: payback is instant if LTV at purchase >= CAC.
Recurring: payback = CAC / monthly price
Example:  $181 CAC / $50 monthly = 3.6 months
Target:   under 12 months for most, under 3 months for fast-scaling.
```

Payback decides how fast the operator can reinvest. A 3-month payback recycles cash 4x/year. A 14-month payback starves growth.

---

## §C. The Funnel-Math Worksheet

Fill this once, update weekly. It is the spine of the dashboard.

```
# Funnel Math Worksheet

## Inputs (measured this week)
Impressions / reach:        ___
Profile / link visits:      ___
New followers:              ___
New email signups:          ___
New customers:              ___
Revenue:                    $___
Ad spend:                   $___
Operator hours:             ___
Hourly opportunity cost:    $___

## Computed rates
Visit rate (visits/impressions):        ___ %  (target 2-5%)
Follow rate (followers/visits):         ___ %  (target 2-5%)
Email rate (signups/followers, blended): ___ % (target 5-10%)
Customer rate (customers/signups):      ___ %  (target 1-3%)

## Computed economics
CAC:        $___   (target < LTV/3)
LTV:        $___
LTV:CAC:    ___:1  (target >= 3:1)
$/signup:   $___   (target $0-3 organic, $1-10 paid)
Payback:    ___ months  (target < 12)

## The worst stage this week
Stage: ___  | actual ___% vs target ___%  | gap ___ points
Fix this week: ___
```

---

## §D. The Dashboard Cadence

The dashboard is reviewed weekly, not when the operator feels like it. A weekly cadence catches a degrading funnel in 7 days, not 30.

```
Weekly review (30 min):
1. Fill the worksheet with this week's measured numbers.
2. Compute the 7 metrics.
3. Find the worst stage versus target.
4. Write one fix for that stage.
5. Compare LTV:CAC to last week. Trending up or down?
6. If LTV:CAC < 3:1, no paid spend this week.
```

The metric that moves first is $/signup. Watch it as the early indicator. Revenue lags it by 2-4 weeks.

---

## Anti-Patterns Refused

| Anti-pattern | Why refused |
|---|---|
| "Organic is free" (CAC excludes time) | Time has an opportunity cost. A CAC without it is fiction. |
| Optimizing a stage that is not the bottleneck | Throughput is capped by the worst stage. Fix that first. |
| Scaling spend at LTV:CAC under 3:1 | Pouring cash into a leak. Fix the funnel, then scale. |
| Tracking followers as the funnel goal | Followers are rented. Email is owned. Optimize email. |
| Assumed conversion rates | A funnel on assumptions is a guess. Measure, then plan. |
| Reviewing metrics monthly | A degrading funnel hides for 30 days. Review weekly. |

---

## Hand-off to Phase 6

With the funnel mapped and the 7 metrics defined, Phase 6 builds the content cadence that feeds the awareness stage. Read `references/04-content-distribution.md`. The funnel tells the content how many impressions it needs. The cadence delivers them, consistently, with receipts in public.
