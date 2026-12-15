# 02 Channel Strategy and ICP

Phases 2 and 3 of the Audience Growth Engine. Outputs `growth-os/Channel-Strategy.md`.

This is where 80% of growth dies. The operator picks 6 channels, defines no ICP, and spreads thin. This reference forces one ICP and one to two channels, scored.

---

## §A. ICP Definition (Phase 2)

The Ideal Customer Profile is one person, not a demographic bracket. "Women 25-45 interested in wellness" is not an ICP. It is a census category. An ICP is specific enough to find on a platform and sell to in a DM.

### The ICP one-page

```
ICP name (a real archetype):  ___
Their job / role:             ___
Years into it:                ___
The one acute pain:           ___ (10 = burning hair, 1 = mild curiosity)
What they already pay for:    ___ (tools, courses, services)
Where they spend time online: ___ (specific: which channel, which creators, which subreddits)
Words they use for the pain:  ___ (verbatim, from §5 of intake)
Who they trust:               ___ (the people whose recommendation moves them)
The trigger to buy:           ___ (the moment the pain becomes urgent)
Budget they control:          $___ (can they buy without approval?)
```

### Why one ICP and not three

Each ICP needs a different channel, a different hook, a different funnel. Three ICPs means three funnels, which an operator with 6 h/week cannot run. One ICP concentrates the 6 hours into one funnel that converts.

The metric: an operator targeting 1 ICP converts visit-to-email at 5-10%. An operator targeting "everyone" converts at 0.5-2%. The narrower the ICP, the higher the rate, because the message fits.

### The pain-intensity gate

If the ICP's pain scores below 6/10, the funnel will leak no matter how good the channel. People do not change behavior for a 3/10 itch. The skill flags low-pain ICPs: "This audience is curious, not desperate. Conversion will be slow. Consider a sharper pain or a different ICP."

### ICP Falsification (Phase 2)

> Can the operator name 3 real people who match this ICP and could buy this week?

If yes, the ICP is grounded. If the operator can only describe a hypothetical, the ICP is a guess. Mark it. Validate by finding 3 real matches before scaling spend.

---

## §B. Channel Pick (Phase 3)

One primary channel. One backup at most. The other channels are killed, in writing, with a score.

### The ICP-Fit Scoring Matrix

Score each candidate channel on 6 dimensions, 1-10. The channel where the ICP already lives and already buys wins.

```
1. ICP presence /10        :: does the ICP spend time here daily? (10 = primary platform, 1 = never)
2. ICP buying intent /10   :: do people buy from content here? (10 = LinkedIn for B2B, 2 = TikTok for enterprise)
3. Operator fit /10        :: can the operator produce native content here without burning out?
4. Organic reach /10       :: does the algorithm still give organic reach? (10 = LinkedIn/X 2026, 3 = Instagram feed)
5. Content half-life /10    :: how long does a post keep working? (10 = YouTube/SEO months, 3 = X hours)
6. Proof of past result /10 :: did this channel produce signups for the operator before? (from channels-tried audit)
```

Weighted total /60. The highest score is the primary channel. The second highest, if within 10 points, is the backup. Everything else is killed.

### Worked example

```
Channel      | ICP pres | Buy intent | Op fit | Organic | Half-life | Past | Total /60
-------------|----------|------------|--------|---------|-----------|------|----------
LinkedIn     | 9        | 9          | 7      | 8       | 6         | 7    | 46  <- primary
X            | 7        | 6          | 8      | 7       | 4         | 5    | 37  <- backup
YouTube      | 5        | 7          | 4      | 6       | 9         | 2    | 33
Newsletter   | 6        | 8          | 6      | 9       | 7         | 4    | 40  <- note
Instagram    | 4        | 4          | 5      | 3       | 4         | 3    | 23  <- killed
TikTok       | 2        | 2          | 4      | 6       | 3         | 1    | 18  <- killed
```

Note: a newsletter is not a discovery channel, it is the funnel's email stage. Score it as a destination, not a primary acquisition channel. The primary channel feeds the newsletter. Here LinkedIn feeds the newsletter, X amplifies.

### The 1-2 channel rule, defended

| Channels run | Typical outcome at 6 h/week |
|---|---|
| 1 channel | 1500-3000 followers in 90 days, a working funnel, 3 receipts shipped |
| 2 channels | 800-1500 on primary, 300-600 on backup, funnel works |
| 4 channels | 200-400 per channel, no funnel, no receipts, operator exhausted |
| 6 channels | under 200 per channel, 0 conversion, the 80% failure pattern |

The math: 6 h/week split across 6 channels is 1 h per channel. One hour cannot produce native, consistent content that the algorithm rewards. Concentrated, the same 6 hours dominates one channel.

### Why 6 channels fail (the mechanism)

1. **Algorithm starvation.** Every platform rewards consistency. Posting 1x/week on 6 platforms beats nothing on each. Posting 5x/week on 1 platform compounds.
2. **Context-switching tax.** Each platform has a native format. Switching between 6 formats burns 30-40% of creation time on re-formatting, not creating.
3. **No feedback loop.** With 6 channels, no single channel gets enough data to optimize. One channel with 5 posts/week generates the data to find what converts.
4. **Operator burnout.** 6 channels feels like 6 jobs. Burnout kills consistency. The dead channel produces 0.

### Channel Pick Falsification (Phase 3)

> Is the primary channel the one where the ICP already buys, or the one the operator personally enjoys?

These are often different. An operator who loves TikTok but whose ICP buys on LinkedIn should pick LinkedIn. Enjoyment sustains effort, but the ICP decides the channel. If they conflict, the ICP wins and the operator builds the enjoyment habit. If the operator truly cannot sustain the ICP's channel, that is a real constraint, surface it and pick the best sustainable option.

---

## §C. The Channel-Strategy.md Output

```
# Channel Strategy

## ICP (one page)
[the ICP one-page from §A]

## Channel Scoring Matrix
[the table from §B with all candidate channels scored /60]

## The Pick
Primary channel:  ___ (score __ /60)
Backup channel:   ___ (score __ /60, within 10 points)
Killed channels:  ___, ___, ___ (with scores + 1-line reason each)

## Why the Primary
[3 sentences: ICP presence + buying intent + operator sustainability]

## The 90-Day Commitment
On the primary channel, the operator commits to:
  - posts/week:        ___
  - content pillars:   ___ (from Phase 6)
  - first receipt by:  week ___

## Falsification
At day 90, did the primary channel produce N signups/week at the target CAC?
If not, was it the channel, the ICP, or the content? Diagnose before switching.
```

---

## §D. When to Add a Channel (the expansion rule)

The operator does not add channel 2 until channel 1 hits a measured threshold. Adding early splits focus before the first channel pays off.

```
Add the backup channel ONLY when the primary channel has:
  - reached 1000+ engaged followers, AND
  - a funnel converting visit-to-email at 5%+, AND
  - 3 receipts shipped in public, AND
  - a repurposing system that makes channel 2 near-free (1 to N)
```

If all four hold, channel 2 is amplification, not a second job. If any fails, fixing channel 1 returns more than starting channel 2.

---

## Anti-Patterns Refused

| Anti-pattern | Why refused |
|---|---|
| 6 channels at once | The 80% failure. 1 hour per channel cannot compound. Pick 1-2. |
| ICP = a demographic bracket | "Women 25-45" is a census category, not a sellable ICP. Name one archetype. |
| Channel chosen by operator preference, ICP ignored | The ICP buys somewhere specific. Go there. |
| Adding channel 2 before channel 1 converts | Splits focus before the first payoff. Hit the threshold first. |
| Treating the newsletter as a discovery channel | The newsletter is the email stage. A discovery channel feeds it. |
| Three ICPs to "not miss anyone" | Three funnels an operator cannot run. One ICP, one funnel. |

---

## Hand-off to Phase 4

With one ICP and one to two channels chosen, Phase 4 builds the funnel as a number chain. Read `references/03-funnel-and-metrics.md` §A. The channel decides the awareness stage. The ICP decides the conversion rates. Now the funnel gets its math.
