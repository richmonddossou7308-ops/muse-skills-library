# 05 Growth Loops

Phase 8 of the Audience Growth Engine. Outputs `growth-os/Growth-Loops.md`.

Content fills the funnel by effort. A loop fills it by mechanism. A loop is a system where the output of one cycle becomes the input of the next. This reference defines referral, viral, and retention loops, with the loop-math that says whether a loop actually loops.

---

## §A. The Loop Principle

A launch spikes then decays. A loop compounds. The difference is whether each new customer or follower produces the next one without new effort.

```
Launch:  effort -> spike -> decay -> effort again (linear, exhausting)
Loop:    cohort N -> mechanism -> cohort N+1 -> mechanism -> cohort N+2 (compounding)
```

The metric that decides if a loop loops is the **k-factor**: how many new users each existing user brings. A k-factor above 0.5 means the audience grows itself meaningfully. Above 1.0 means pure viral growth (rare, hard to sustain).

### The three loop types

| Loop | Mechanism | Best when |
|---|---|---|
| **Referral** | Existing customer invites a peer for a reward | The product has a clear individual benefit to sharing |
| **Viral** | The product is more useful when shared (network effect) | Using it naturally exposes others to it |
| **Retention** | Keeping users long enough that they compound via word of mouth | High churn is killing growth despite good acquisition |

The skill picks the loop that fits the offer and the ICP, not all three. One working loop beats three half-built ones.

---

## §B. The Loop-Math

Two numbers decide a loop's power: the k-factor and the cycle time.

### The k-factor

```
Formula:  k = (invites sent per user) * (conversion rate of invites)
Example:  each user sends 4 invites, 25% convert = k = 4 * 0.25 = 1.0
          each user sends 2 invites, 15% convert = k = 2 * 0.15 = 0.3
```

| k-factor | Meaning |
|---|---|
| under 0.1 | The loop does not loop. It is a feature, not a growth engine. Rework or drop it. |
| 0.1 to 0.5 | A real amplifier. Each cohort meaningfully boosts the next. Worth running. |
| 0.5 to 1.0 | Strong loop. Acquisition cost drops as the loop carries more of the load. |
| over 1.0 | Viral. Each cohort is larger than the last without spend. Rare. Watch for saturation. |

### The cycle time

```
Cycle time = the days between a user joining and them bringing the next user.
Short cycle (days):   compounds fast. A referral that fires on day 1 beats one on day 30.
Long cycle (months):  compounds slow. Even a good k-factor barely moves if the cycle is 90 days.
```

The combined effect: growth rate scales with k-factor AND inversely with cycle time. A k of 0.4 with a 7-day cycle outpaces a k of 0.7 with a 90-day cycle. The skill optimizes both, not just k.

### Loop Falsification (the gate)

> Is the measured k-factor above 0.1, and is the cycle time short enough to compound this quarter?

If k is under 0.1, the loop is decoration. Drop it and put the effort into the funnel. If the cycle time is 6 months, the loop will not show results in a 90-day window, set expectations accordingly. A loop that fails both is not a loop.

---

## §C. Referral Loops

The customer invites a peer for a reward. The most common loop for a paid offer.

```
Referral loop design:
  Trigger:     when does the ask happen? (after first value, not at signup)
  Incentive:   what does the referrer get? (discount, free month, upsell, cash)
  Incentive:   what does the referred get? (lowers friction to accept)
  Friction:    how many clicks to refer? (1-2 max, or the loop dies)
  Tracking:    how is the referral attributed? (unique link / code)
```

### The referral incentive math

```
Cost of incentive per referral:  $___ (e.g. $30 free upsell)
Customers won per referral:      ___ (the conversion of invites)
Effective referral CAC:          incentive cost / referrals that convert
Compare to:                      paid CAC and organic CAC
```

A referral CAC below the paid CAC means the loop is cheaper than ads. The worked example from the SKILL demo: each buyer gets 1 free upsell ($30 cost) for 1 referral, target k-factor 0.3. If 30% of buyers refer and those convert at 25%, the loop adds customers at $30 CAC versus $181 organic.

### Why the trigger timing matters

Asking for a referral at signup, before any value, converts near 0%. Asking after the customer gets the result converts 5-10x higher. The skill places the ask at the moment of realized value, not at the moment of payment.

---

## §D. Viral Loops

The product is more useful when shared. The using exposes others. No incentive needed because the value is the share.

```
Viral loop design:
  Exposure surface:  how does using it show it to others? (a shared doc, a watermark, a public profile)
  Pull motive:       why does the exposed person want in? (they see the value in use)
  Onboarding:        how fast can the new person get value? (the cycle time)
```

### When viral works and when it does not

Viral loops fit products with a network effect or a natural sharing surface. A collaboration tool spreads because using it invites collaborators. A solo Notion template does not spread by use, so it needs a referral loop, not a viral one. The skill does not force a viral loop onto a product with no sharing surface.

The metric: viral loops with a built-in exposure surface hit k-factors of 0.3-0.7 without spend. Forced viral loops on solo products hit k under 0.05 and waste build time.

---

## §E. Retention Loops

Keeping users long enough that they compound. The most underrated loop. Acquisition fills a leaking bucket if retention is bad.

```
Retention loop design:
  The leak:         what % churns per month? (the number to attack)
  The habit:        what behavior, repeated, makes them stay?
  The trigger:      what brings them back? (email, notification, milestone)
  The compounding:  long-retained users refer more (word of mouth rises with tenure)
```

### Why retention is a growth loop

A customer retained 14 months instead of 4 months has 3.5x the LTV. Higher LTV raises the LTV:CAC ratio, which unlocks more acquisition spend. And long-tenured customers refer at higher rates. Retention feeds both economics and the referral loop.

```
Retention math:
  Monthly churn:        ___ %
  Average months retained = 1 / monthly churn rate
  Example: 7% churn = 1 / 0.07 = 14.3 months retained
  Cut churn from 7% to 5% = retention rises from 14 to 20 months = +43% LTV
```

The skill treats a churn fix as a growth lever, not just a support task. Lowering churn raises LTV, which raises LTV:CAC, which lets the operator spend more on acquisition. The loop closes.

---

## §F. The Growth-Loops.md Output

```
# Growth Loops

## Chosen Loop
Type: referral | viral | retention
Why this loop fits the offer + ICP: ___

## Loop Design
[the relevant design block from §C, §D, or §E]

## Loop-Math
k-factor:        ___ (target > 0.1, ideally > 0.3)
  invites/user:  ___
  invite conv:   ___ %
Cycle time:      ___ days
Effective loop CAC: $___ (compare to organic CAC ___ and paid CAC ___)

## Instrumentation
How k-factor is measured: ___
How cycle time is measured: ___
Review cadence: weekly with the dashboard

## Falsification
Is measured k > 0.1 with a cycle time short enough to compound this quarter?
If no, drop the loop and reinvest in the funnel.
```

---

## §G. The One-Loop Rule

The operator builds ONE loop at a time. Three half-built loops produce three k-factors under 0.1. One well-built loop produces a k-factor that moves. The skill refuses to ship Growth-Loops.md with three simultaneous loops under construction.

```
Build order:
1. If churn is killing growth -> retention loop first.
2. If the product has a sharing surface -> viral loop.
3. Otherwise (most paid offers) -> referral loop.
Pick one. Measure it. Add the next only after the first hits k > 0.1.
```

---

## Anti-Patterns Refused

| Anti-pattern | Why refused |
|---|---|
| Launch treated as a growth strategy | A launch spikes then decays. A loop compounds. Build the loop. |
| Referral ask at signup | Before value, referral converts near 0%. Ask after the result. |
| Forced viral loop on a solo product | No sharing surface = k under 0.05. Use a referral loop. |
| Ignoring churn while scaling acquisition | Acquisition fills a leaking bucket. Fix retention first. |
| Three loops at once | Three k-factors under 0.1. Build one, measure, then add. |
| Loop shipped with no k-factor measurement | A loop you cannot measure is a guess. Instrument it. |

---

## Hand-off to Phase 9

With one loop designed and instrumented, Phase 9 builds the experiment backlog and the 6 output templates. Read `references/06-experiments-and-templates.md`. The loop and the funnel both have unknowns. The experiment backlog tests them in ICE-scored order, and the dashboard tracks every result weekly.
