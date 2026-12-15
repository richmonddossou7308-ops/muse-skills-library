# 01 Required Inputs

Phase 1 of the Audience Growth Engine. Maps everything before picking a single channel.

If `personal-os/` and `media-os/` exist, intake collapses from 60 min to 20 min. The skill reads the ICP and the channels instead of re-asking.

---

## 1. The Two Opening Questions (mandatory)

```
Q1. What do you need MOST right now?
   - go from 0 to 1000 (no audience yet)
   - audit an existing audience (followers but no conversion)
   - pick the right channel (spreading too thin)
   - fix a leaking funnel (traffic but no signups)
   - design a growth loop (growth that compounds)
   (Pick 1 dominant. 1 secondary optional.)

Q2. What is the growth target?
   - newsletter | community | product users | paid customers | inbound leads | full audience-to-revenue system
```

Q1 selects the mode. Q2 sets the funnel endpoint. A newsletter funnel ends at a confirmed subscriber. A paid-customer funnel ends at a charge. The endpoint decides which conversion rate matters most.

---

## 2. Reading Upstream Artefacts

The skill scans these paths before asking new questions. It reuses what is there.

| File | What to extract |
|---|---|
| `personal-os/00-brand-core/Worldview.md` | The positioning that makes content distinct |
| `personal-os/01-positioning/ICP.md` | The ideal customer, if already defined |
| `personal-os/02-worldbuilding/Signature-Ideas.md` | The hooks the operator already defends |
| `personal-os/03-content-engine/Content-Pillars.md` | Pillars already chosen, avoid pillar drift |
| `media-os/Channels.md` | Channels active + follower count per channel |
| `media-os/Repurposing-System.md` | The 1 to N flow, if it exists |
| `media-os/Posting-Cadence.md` | Current cadence + what is sustainable |
| `vision-os/Execution-Bridges.md` | The chosen bet this growth serves |
| `aesthetic-os/Visual-Signature.md` | The look that makes content recognizable |
| `life-atlas/04-time-and-energy/Energy-Map.md` | Hours per week the operator can realistically post |

Tag every reused element with `source: <path>`. If a path is absent, mark it and move to the intake below.

---

## 3. The Audience Snapshot (mandatory, 10 min)

The current state in raw numbers. No estimates rounded up to feel better.

```
Channel 1: ___    followers: ___    posts/week now: ___    avg reach/post: ___
Channel 2: ___    followers: ___    posts/week now: ___    avg reach/post: ___
Channel 3: ___    followers: ___    posts/week now: ___    avg reach/post: ___
(list every channel currently used)

Email list size:           ___ subscribers
Email open rate:           ___ %
Email click rate:          ___ %
Paying customers (total):  ___
Sales last 30 days:        ___
Revenue last 30 days:      $___
```

Why raw numbers matter: the funnel math in Phase 4 is only as honest as this snapshot. An operator who reports "a few thousand followers" cannot compute a conversion rate. 2300 can.

---

## 4. The Channels-Tried Audit (mandatory)

Every channel the operator has tried, with the result. This kills wishful thinking about channels that already failed.

```
Channel tried       | Months active | Peak followers | Result (signups/sales) | Why stopped or stalled
--------------------|---------------|----------------|------------------------|------------------------
___                 | ___           | ___            | ___                    | ___
```

A channel tried for 8 months with 200 followers and 0 signups is data, not a coin flip. The skill weighs this in Phase 3 channel scoring. A channel never tried gets scored on ICP-fit, not on a hunch.

---

## 5. The ICP Signals (mandatory, feeds Phase 2)

```
Who pays you NOW (describe the last 3 buyers):  ___
What pain did they have before buying:           ___
Where did they find you:                         ___
What do they already pay for (tools, courses):   ___
What words do they use to describe their pain:   ___
Who do they follow / trust:                      ___
What would make them refer you to a peer:        ___
```

If the operator has zero buyers yet, probe the closest proxy: who asks questions, who replies to posts, who joins the email list. The ICP is grounded in real behavior, not a demographic guess.

---

## 6. Budget and Time (mandatory)

The two hard constraints that bound every plan.

```
Budget for growth:           $___ /month
  - ad spend ceiling:        $___
  - tools / software:        $___
  - contractors / help:      $___

Time the operator can spend: ___ h/week
  - content creation:        ___ h
  - distribution / replies:  ___ h
  - analysis / review:       ___ h

Opportunity cost of operator time: $___ /h
  (use this to compute organic CAC: time spent * hourly rate / customers won)
```

Why opportunity cost matters: "organic is free" is false. An operator billing $200/h who spends 10 h/week on content spends $2000/week. If that produces 4 customers, organic CAC is $500. The skill makes this visible so organic and paid compete on the same axis.

---

## 7. The Offer Behind the Funnel (mandatory)

A funnel sells something. Without the offer's numbers, LTV is a guess.

```
What does the funnel ultimately sell:  ___
Price point:                           $___
One-time or recurring:                 ___
If recurring: average months retained: ___
Upsell / cross-sell exists:            yes / no
  - upsell price:                      $___
  - % of buyers who take it:           ___ %
Refund rate:                           ___ %
```

LTV is computed from these in Phase 5. A $50/mo subscription retained 14 months has an LTV of $700, not $50. The skill needs the retention number to size the channel budget correctly.

---

## 8. The Growth-Thesis.md Header (Phase 1 output)

```
# Growth OS :: Thesis Header

Operator: ___
Brand: ___
Date: ___
Mode: zero-to-1k | audience-audit | channel-pick | funnel-fix | loop-design

Need (Q1):     ___
Target (Q2):   ___

Current state:
  Total followers (all channels): ___
  Email list:                     ___
  Paying customers:               ___
  Revenue last 30 days:           $___

Constraints:
  Budget:          $___ /month
  Time:            ___ h/week
  Opportunity cost: $___ /h

ICP (one line, from §5):  ___
Offer + price (from §7):  $___

Upstream artefacts:
  personal-os/   [present / absent]
  media-os/      [present / absent]
  vision-os/     [present / absent]
  aesthetic-os/  [present / absent]
  life-atlas/    [present / absent]

Started: ___
```

This header anchors every later phase. Channel scoring reads the budget. Funnel math reads the offer price. The loop design reads the time constraint.

---

## 9. The Bootstrap Path (if personal-os/ is absent)

If no `personal-os/` exists, the skill runs a 20-minute ICP + positioning intake before any channel pick. It does not invent an audience.

```
Bootstrap intake (20 min):
1. Describe your last 3 paying customers in one sentence each.
2. What single pain do all three share?
3. What is the one outcome you deliver, in their words?
4. Who would your best customer refer you to?
5. What do you say in DMs that makes people buy?
```

The output is a one-paragraph ICP and a one-sentence positioning. The skill flags: "For a full brand layer, run personal-os-builder. This bootstrap is enough to pick a channel, not enough to scale a category."

---

## 10. Phase 1 Falsification

Before Phase 2:

> Read the snapshot back. Ask: "Are these the real numbers, or the numbers I wish I had?"

If the operator reported "around 2000 followers" but the dashboard says 1240, the funnel math built on 2000 will lie. Round down, not up. The Growth Engine designs for measured reality, not aspirational reach.

If the operator cannot name the last 3 buyers, the ICP is a guess. Mark it. The channel pick will be weaker until 3 real buyers exist to ground it.

---

## Anti-Patterns Refused

| Anti-pattern | Why refused |
|---|---|
| "I have a few thousand followers" (no number) | A conversion rate needs a denominator. Get the exact count. |
| Skipping the channels-tried audit | A failed channel is data. Skipping it repeats the failure. |
| ICP = "anyone who needs this" | Targeting everyone converts no one. One ICP or the funnel leaks. |
| "Organic is free" framing | Time has a cost. Compute organic CAC with opportunity cost. |
| Reporting revenue without the offer price | LTV cannot be computed without the price + retention. |
| Aspirational follower counts | Funnel math on inflated inputs produces inflated conclusions. |

---

## Hand-off to Phase 2

With the snapshot, the channels-tried audit, the ICP signals, the budget, and the offer numbers captured, Phase 2 defines the single ICP. Read `references/02-channel-strategy-and-icp.md` §A. The ICP grounds the channel pick. A vague ICP produces a vague channel choice, which produces a vague funnel.
