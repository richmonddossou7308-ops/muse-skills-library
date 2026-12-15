---
name: yt-test
description: >-
  Design and read a YouTube title/thumbnail A/B test properly: what to vary,
  the stop rule, and whether the result is a real winner or noise, using a
  two-proportion significance test on impressions and clicks. Use for "A/B
  test my thumbnail", "test and compare", "which thumbnail won", "is this
  result real" or a pasted test result. Not for writing titles or designing
  thumbnails themselves.
license: MIT
---

# yt-test

Source: gladosAagman/youtube-agent-skill, `yt-test` (2026), recovered as
text only. The upstream calculator script is not bundled; compute the
two-proportion test directly and show the numbers.

## When to use / when NOT to use

- Use before launching a Test & Compare (or trial-Reel / variant test) and
  when reading its result, on YouTube or by analogy on Reels/TikTok
  variants where impressions and clicks/holds are countable.
- Not for guessing winners from percentages without counts.

## Principle

A thumbnail test on a small channel is usually decided by noise, then
believed. 40 clicks against 52 feels like a winner. It is not one. This
skill says whether it is.

## Designing the test

- **Change one thing.** Face, or text, or colour. Two changes at once and
  the result cannot say which one did it.
- **Variants genuinely different.** Near-identical variants produce a test
  that cannot be called at any realistic sample.
- **Stop rule decided first**: impressions per arm, or a date. Stopping
  when it looks good is how noise becomes a winner (peeking).
- **Honest variants only**: both must be true to the video. A winning
  over-promise that tanks retention is a loss (see below).
- Never invent a number. Percentages without counts cannot be tested;
  say what they can and cannot tell you.

## Reading the result (two-proportion z-test)

For control A (n1 impressions, x1 clicks) and challenger B (n2, x2):
p1=x1/n1, p2=x2/n2, pooled p=(x1+x2)/(n1+n2),
SE=sqrt(p(1-p)(1/n1+1/n2)), z=(p2-p1)/SE. |z|>=1.96 is significant at
5% two-sided. With three variants, split the bar (Bonferroni: use
z>=2.39 per comparison) — a three-way test is not three chances to fool
yourself.

| Verdict | Means |
|---|---|
| WINNER | Significant, and both arms have 1,000+ impressions |
| LOSER | Challenger reliably worse than control |
| NOT YET | Gap might be real; estimate impressions still needed |
| NO CALL | Too close at any realistic sample; keep the variant that fits the video better |

Sample-size estimate for NOT YET: to detect a CTR gap d around base rate
p with 80% power, n per arm is roughly
`(1.96+0.84)^2 * 2p(1-p) / d^2`. If that number exceeds what the video
will ever get, the honest verdict is NO CALL now, not "keep testing".

Worked example: A 12,400 impressions / 496 clicks (4.00%) vs B 11,900 /
571 (4.80%): pooled p=4.39%, SE=0.26%, z=3.05 — a real winner, if the
stop rule was set before peeking.

## YouTube's own Test & Compare

Studio picks its winner on **watch-time share**, not click-through, and
shows percentages without counts. A percentage alone cannot be tested for
significance. Use Studio's verdict for Studio's test and say "Studio
judged this on watch time"; do not re-label it a CTR result.

## CTR is the click, not the watch

A thumbnail that wins CTR and loses average view duration over-promised.
Check both before keeping the winner. If retention dropped, the fix is
the opening, not another thumbnail. For Shorts/Reels variants, the
analogous pair is hold-at-3s/completion plus sends per reach; a variant
that wins taps and loses completion should not ship.

## Output and gate

```
TEST  <video>  stop rule: <impressions/arm or date>
A control    n=12,400  clicks=496  CTR 4.00%
B challenger n=11,900  clicks=571  CTR 4.80%  z=3.05
VERDICT: WINNER (B) - retention check: AVD <up/down/flat>
```

Nothing here publishes or swaps anything. This skill reads and the user
decides. Last line of every run: **ship it, or change it?**
