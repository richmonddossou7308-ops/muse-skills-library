# 06 Experiments and Templates

Phase 9 of the Audience Growth Engine. Generates the 6 `growth-os/` output files and the experiment backlog.

Growth is not a one-time setup. It is a weekly loop of testing the funnel's unknowns in priority order. This reference defines the ICE-scored experiment backlog, the 6 output templates, and the weekly review ritual.

---

## §A. The Growth Experiment Backlog

Every funnel has unknowns: which hook converts, which lead magnet wins, which referral incentive fires. The backlog tests them, scored by ICE, run one at a time.

### ICE scoring

```
Impact     /10  :: if this works, how much does the bottleneck metric move?
Confidence /10  :: how sure are we it will work? (past data, not hope)
Ease       /10  :: how fast and cheap to run? (10 = ship today, 1 = weeks of build)
ICE score = (Impact + Confidence + Ease) / 3
```

Run the highest ICE experiment first. A high-impact, high-confidence, easy test beats a moonshot every week.

### The backlog table

```
Experiment                          | I  | C  | E  | ICE | Status
------------------------------------|----|----|----|----|---------
Test 3 lead magnet hooks            | 8  | 7  | 8  | 7.7| running
Move referral ask to post-purchase  | 7  | 8  | 9  | 8.0| next
Add a receipt CTA to bio            | 6  | 8  | 9  | 7.7| done +12% email
Test cold ad to top lead magnet     | 8  | 4  | 5  | 5.7| parked (organic first)
Shorten email opt-in form to 1 field| 5  | 8  | 9  | 7.3| backlog
```

### The one-experiment rule

Run ONE experiment at a time per funnel stage. Running five at once means no clean attribution: if email signups rise, which test caused it? One test, one week, one clean read.

The metric: a disciplined one-at-a-time backlog finds 1-2 winning changes per month, each worth 10-30% on a stage rate. Five-at-once finds noise.

### Experiment Falsification

> Did the experiment move the target metric by a measurable amount, attributable to this change alone?

If the metric moved but five things changed that week, the read is contaminated. If the metric did not move, the experiment failed cleanly, log it and move to the next ICE. A "we think it helped" with no number is not a result.

---

## §B. The 6 Output Templates

These are the six files the skill writes to `growth-os/`. Each is filled progressively as phases complete.

### Template 1: Growth-Thesis.md

```
# Growth Thesis

## The One-Line Thesis
[Brand] reaches [ICP] on [primary channel] and converts them through
[funnel] at [target signups/week] and [target CAC], compounding via
[loop type].

## The ICP
[one-page ICP from ref 02 §A]

## The Channels
Primary: ___ | Backup: ___ | Killed: ___, ___, ___

## The Funnel Math (target)
Awareness ___ -> follow ___% -> email ___% -> customer ___%
CAC target: $___ | LTV: $___ | LTV:CAC: ___:1

## The 90-Day Target
Signups/week: ___ | Followers: ___ | Customers: ___ | Receipts shipped: 3

## Falsification
At day 90: did signups/week hit target at target CAC with LTV:CAC >= 3:1?
```

### Template 2: Channel-Strategy.md

```
# Channel Strategy
[the full output from ref 02 §C: ICP, scoring matrix /60, the pick,
killed channels with scores, the 90-day commitment, the falsification]
```

### Template 3: Audience-Funnel.md

```
# Audience Funnel

## The Number Chain
AWARENESS  ___ impressions/week
  | visit rate ___%
FOLLOW     ___ new followers/week
  | email rate ___%
EMAIL      ___ new signups/week
  | customer rate ___%
CUSTOMER   ___ customers/week

## Per-Stage Economics
[CAC, LTV, $/signup, conversion % per stage, from ref 03]

## The Bottleneck
Worst stage this period: ___ (actual ___% vs target ___%)
Fix in progress: ___

## Falsification
Is every rate measured, not assumed?
```

### Template 4: Content-Distribution-Plan.md

```
# Content Distribution Plan
[the full output from ref 04 §E: pillars + ratio, cadence,
1 to N repurposing flow, receipts schedule, the 90-day week-by-week plan,
the falsification]
```

### Template 5: Growth-Loops.md

```
# Growth Loops
[the full output from ref 05 §F: chosen loop, design,
loop-math (k-factor + cycle time + effective loop CAC),
instrumentation, the falsification]
```

### Template 6: Metrics-Dashboard.md

```
# Metrics Dashboard

## The 7-Metric Stack
Metric        | Current | Target      | Trend (vs last wk)
--------------|---------|-------------|-------------------
CAC           | $___    | < LTV/3     | ___
LTV           | $___    | (the lever) | ___
LTV:CAC       | ___:1   | >= 3:1      | ___
CTR           | ___%    | 1-3% org    | ___
Conversion %  | ___%    | per stage   | ___
$/signup      | $___    | $0-3 org    | ___
Payback       | ___ mo  | < 12 mo     | ___

## This Week's Worksheet
[the funnel-math worksheet from ref 03 §C, filled]

## The Worst Stage
Stage: ___ | gap: ___ points | fix: ___

## The Running Experiment
[top ICE experiment, status, result if done]

## Decision This Week
LTV:CAC >= 3:1? ___ (if no, no paid spend)
```

---

## §C. The Weekly Review Ritual

The dashboard is reviewed every week, same day, 30 minutes. This is where the engine runs. Skip it and the funnel degrades unseen.

```
Weekly Review (30 min, same day each week):

1. Fill the funnel-math worksheet with measured numbers. (10 min)
2. Compute the 7 metrics. Update the dashboard trend column. (5 min)
3. Find the worst stage versus target. (2 min)
4. Read the running experiment's result. Did it move the metric? (3 min)
5. Pick the next ICE experiment for next week. (5 min)
6. Check LTV:CAC. If under 3:1, no paid spend this week. (1 min)
7. Confirm the content cadence held. If a post was missed, why? (4 min)
```

The leading indicator is $/signup. It moves 2-4 weeks before revenue. A rising $/signup is the early warning to act before revenue drops.

### The Monthly Zoom-Out (1 hour)

```
Monthly (1 hour):
1. Is the primary channel still the right one? (re-score if reach is dropping)
2. Did the loop hit its k-factor target? (if k under 0.1, rework or drop)
3. Which experiments won this month? Bank the changes.
4. Is LTV:CAC trending toward 3:1, or away? (the survival question)
5. Plan next month's top 3 experiments.
```

### The Quarterly Decision (2 hours)

```
Quarterly (2 hours):
1. Did the funnel hit the 90-day signups/week target at the target CAC?
2. Scale decision: if LTV:CAC > 3:1 and a channel is proven, add paid or channel 2.
3. Kill decision: if a channel or loop never moved, kill it, write the lesson.
4. Refresh the Growth-Thesis with the real numbers from the quarter.
```

---

## §D. The Receipts Ledger (discipline)

Receipts shipped in public are the highest-converting content. Track them so the cadence does not drift back to opinion posts.

```
Receipt Ledger:
Date    | Receipt (result + numbers)        | Channel | Email lift after
--------|-----------------------------------|---------|------------------
___     | client saved 6 h/wk, $X recovered | ___     | +___% signups
```

The floor is 3 receipts per 90 days. An operator who ships 0 receipts in a quarter has drifted to opinion content, which grows followers but not email. The ledger makes the drift visible.

---

## §E. The Engine Falsification (Phase 9, final)

The whole skill is falsified by one question, re-asked every 90 days:

> Did the funnel add N email signups per week at a measured CAC, with LTV:CAC at or above 3:1?

```
If YES:
  - The engine works. Scale the winning channel.
  - Consider paid amplification (LTV:CAC headroom allows it).
  - Add channel 2 if the four expansion gates pass.

If signups/week did NOT move:
  - The channel, the ICP, or the offer is wrong.
  - Redo Phase 2-4 with the real numbers.
  - Do not add channels or spend. Fix the leak first.

If signups grew but LTV:CAC stayed under 3:1:
  - The funnel converts but the economics are upside down.
  - Raise LTV (upsell, retention, price) or lower CAC.
  - Hand off to offer-and-revenue-architect if the offer caps LTV.
```

---

## Anti-Patterns Refused

| Anti-pattern | Why refused |
|---|---|
| Five experiments at once | No clean attribution. One test, one week, one read. |
| Experiments without ICE scoring | Effort goes to moonshots, not the highest-return test. |
| Skipping the weekly review | The funnel degrades unseen. 30 minutes a week catches it. |
| Dashboard with no trend column | A snapshot hides direction. The trend is the signal. |
| 0 receipts in a quarter | Drift to opinion content. Followers grow, email does not. |
| "We think it helped" results | Not a result. A result has a number attributable to the change. |

---

## Hand-off (the skill closes here)

With the 6 files written and the weekly review scheduled, the engine runs. The operator returns at the weekly review with real numbers. The skill diagnoses the worst stage, picks the next experiment, and the loop repeats. When the funnel converts but the offer caps LTV, hand off to `offer-and-revenue-architect`. When content production needs a system, hand off to `creator-media-engine`. When the data says the whole bet is wrong, hand off to `ideation-and-vision-architect`. The engine is a habit, not a document. The weekly review IS the engine.
