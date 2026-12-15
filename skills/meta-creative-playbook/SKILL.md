---
name: meta-creative-playbook
description: The creative-strategy operating system for Meta ads. Use whenever the task involves Meta, Facebook, or Instagram ad creative. That includes ideating concepts, writing or briefing ads, naming a persona, picking an angle, writing or fixing a hook, choosing a format, scripting across awareness stages, deciding how many ads to make, diagnosing why an account or ad stopped working, planning creative against the calendar, or setting up the testing loop. Triggers on requests like give me ad concepts, write a Meta ad, fix this hook, why did this ad die, how many ads should I make, what angle should I use, brief a UGC creator, what is my volume target, diagnose this account, and on terms like concept, persona, angle, hook, bridge, awareness stage, creative fatigue, hit rate, hook rate. Portable to any DTC, health, supplement, fashion, fintech, or B2B SaaS account. Pairs with direct-response-copy for copy, yehonatan-voice for tone, ecommerce-finance-engine for unit-economics math, and meta-account-structure for structure.
---

# Meta Creative Playbook

## When to use this skill

Use when the request matches: The creative-strategy operating system for Meta ads. Use whenever the task involves Meta, Facebook, or Instagram ad creative. That includes ideating concepts, writing or briefing ads, naming a persona, picking an angle, writing or fixing a hook, choosing a format, scripting across awareness stages, 

## When NOT to use this skill

Not for buying or managing paid campaigns in Ads Manager, and not for unrelated organic content, product packshots, or generic copywriting outside direct-response advertising.

The advantage on Meta moved from media buying to creative. The platform automates targeting; the creative is now the targeting. This skill encodes the operating model for making creative that scales: how to think about an ad, how to brief it, how to structure the account around it, how to test it, and how to diagnose it when it breaks.

Voice rules from `yehonatan-voice` bind on all written output: no em-dashes, first person "I", no hype, specifics over adjectives. This skill governs creative *decisions*; the voice skill governs the *prose*.

## The one idea underneath all of it

Creative is a portfolio, not a bet. Three ads holding $1,000/day at a blended 4x beats one ad holding $1,000/day at 4x, every time. When the single ad dies, the business falls off a cliff; when one of three tires, the others carry while you ship the next batch. Every decision in this skill serves portfolio depth: enough diverse, above-the-bar concepts running that no single point of failure can sink the account.

The three mistakes this guards against: confusing activity for strategy (volume without a sharp angle is expensive noise), misdiagnosing the bottleneck (adding ads when the angle is wrong), and treating creative as a cost to minimize (the ad drives the revenue; starving production starves growth).

## The concept framework (the spine)

A **concept** is the unit. Four levers. Change one, new concept. Keep all four, duplicate.

- **Persona** — who it's for. A specific archetype, not a demographic. ("Women 25-45" is not a persona.)
- **Angle** — the argument you make to that person.
- **Offer** — what you sell and how the value is framed.
- **Format** — how the ad is made and shown.

**Test priority when something isn't working: Angle > Offer > Persona > Format.** Angle is the biggest unlock; format is the smallest. The most common mistake is reaching for format first ("let's try UGC"). UGC isn't what works; the script inside it works. Start at angle, always.

**One concept per ad set.** This is the structural rule that makes the framework operational. The ad set is where Meta does the targeting and the level where performance numbers start to mean something. Mix concepts in one ad set and you can't tell which one works or double down when one wins.

## How Meta serves ads (the three mechanics that drive every rule)

1. **Creative is the targeting.** Meta reads the ad and decides who to match it to. What's inside the ad decides who sees it. Different ads must talk to different people, or the platform has nowhere to expand and frequency climbs.
2. **Similarity bundling.** Ads that look/sound alike get grouped and served to one pool. Three similar ads ≠ three ads. Concept diversity is what lets the account scale without burning the audience.
3. **Sequencing.** People convert after seeing several ads in order. Meta counts only the last click, so top-of-funnel ads look weak and bottom-of-funnel ads look strong. **If an ad set hits its target, do not turn off individual ads inside it based on ad-level return.** The numbers under the hood are misleading.

This is why **amount spent is the most reliable ad-level signal**, not ROAS. If Meta puts $1,000/day behind one ad and $200 behind another, the optimizer (which sees the whole journey) has decided the first does more work. Sort creatives by spend first.

## Using this skill

Pull the right reference for the task instead of loading everything:

- Building/ideating concepts, finding or sharpening a persona → `references/personas.md`
- Choosing or stacking the argument → `references/angles.md` (the 14-angle library + the highest-leverage pairs)
- Framing the offer, or when the offer (not the creative) is the bottleneck → `references/operating-system.md` section 1
- Writing or fixing the first 3 seconds → `references/hooks.md` (12 archetypes, the 5 quality dimensions, hook testing logic)
- Choosing how to show the ad → `references/formats.md` (statics, UGC, VSL, partnership, DPA caveats, newer formats)
- Scripting and matching to the buyer's state, the volume mix across stages, and running statics cold → `references/awareness-and-bridges.md` (the 5 stages, the ~80/10/10 volume split + the Andromeda scaling law, statics-at-every-stage, descend-or-hammer, the retention-curve trap, the 8 bridge patterns)
- Account architecture, testing loop, fatigue, production team, calendar, spend-tier operating models → `references/operating-system.md`
- Any number (volume target, frequency check, hook/hold rate, production ROI, hit-rate-to-ad-count) → run `scripts/creative_math.py` rather than doing arithmetic by hand

For a full "build me the ads for this offer" request, work the pipeline in order: persona → angle → offer → format → hook → bridge → awareness check → volume target → name per convention → pre-launch checklist. For a single task ("fix this hook", "diagnose this"), go straight to the relevant reference or the diagnostic table below.

## The diagnostic decision tree

When an account or ad breaks, most teams panic and cut budget or change targeting. Usually wrong. Match the symptom:

| Symptom | Most likely cause | First fix |
|---|---|---|
| Return dropping, frequency rising | Concept fatigue, too little diversity | Launch new concepts at the **angle** level |
| High CTR, low conversion | Clickbait, or wrong offer for the persona | Tighten persona; test new offer |
| High hook rate, low hold rate | Bridge or early body broken | Re-edit the first 15 seconds |
| Low hook rate | Weak hook, wrong promise | Test 10-20 new hooks on the same body |
| DPA return looks great, scaling fails | Last-click inflating DPA credit | Apply incremental attribution; reallocate up-funnel |
| Ad set return great, individual ads low | Sequencing is working | Leave it alone; increase the ad set's budget |
| Account return drops after a hot month | Pareto trap, spend concentrated on now-fatiguing winners | New concepts at the angle level; reduce CBO |
| New ads spending nothing | Below the quality bar, or too similar to existing ad sets | Audit against the bar; move to a distinct-concept ad set |
| Spend rising, new-customer revenue flat | Reach saturation in existing personas | Add new **personas**, not new ads under the same ones |
| CPC rising, everything else stable | Auction competition (often seasonal) | Not necessarily broken; watch 2-3 weeks |

**Before blaming the account, check whether the business changed:** landing page, offer, product quality/shipping, real TAM saturation, a competitor launch. If any is true, fixing the ads won't fix the business. See the "is the account or the business broken?" check in `references/operating-system.md`.

## The two rules people most often get wrong

- **The 20-ad rule.** Hit rate is ~5% (3-7%). One in twenty ads becomes a real winner. Three ads with no winner is not a failed concept, it's an untested one. Build 10-20 ads under a brand-new concept before judging it.
- **Nobody can pick winners.** The best strategists can't predict which of five well-made ads will spend the most, above chance. So stop trying. Set a quality bar (7+/10 on execution) and launch everything that clears it. Volume above the bar wins.

## Quality bar (what 7+/10 means)

A launchable ad has: a specific named persona, an angle that takes a position (not a feature list), a hook scoring 7+ on at least two of the five dimensions, a bridge that doesn't jump straight to the product, a format matched to the awareness stage, and clean production (audio, captions, image). Miss two or more and it's below the bar. Rework or kill it in the brief, don't launch it.

## What this skill is not

It does not set up Ads Manager, install pixels, or configure tracking. It does not promise a hack. The lift comes from steady work on the model, not a trick. And it never fabricates proof stats: made-up numbers get the ad rejected and the account flagged. Use approved stats only.


## Enriched from YouTube research (2026-06-24)
Three things that have hardened since this skill was first written:
- **Volume is the primary lever, not quality.** Within the same budget tier, the accounts that launch materially more ads get roughly 2x the winners. You can't out-think low volume (corroborated). This sharpens the "nobody can pick winners" rule: the org goal is "make as many above-the-bar ads as fast as possible to learn from," not "craft the perfect ad."
- **Mid-tier ads are the floor.** Winners drive growth, mid-spenders stabilize like bonds in a portfolio, losers are the cost of exploration (~50% are dead on arrival, not marginal). Cutting mid-tier ads to "clean up" the account removes the floor and makes performance volatile (per Motion).
- **Effort signals now matter.** As AI makes creation trivial, formats that visibly took human time and intention stand out and pre-empt "is this AI?" skepticism: behind-the-scenes process, manufacturing footage, physical builds, print, product-form demos. Invest in things AI can't cheaply fake (per Motion).
- **Anchor strategy in a one-to-two-sentence diagnosis** of what's actually wrong for this brand. Without it you have week-to-week testing, not strategy (per Motion).

Three more mechanics that came in with Andromeda:

4. **Minor variations get bundled as one entity.** Post-Andromeda, a hook swap on the same footage or a color filter no longer registers as a distinct ad. Variations must be visually or narratively different to count (corroborated). Identical text overlays on generic footage are one ad, not ten.
5. **Frequency math.** After about 2 impressions of an identical creative, purchase probability drops sharply. The novel creative needs to be the 3rd or 4th impression, which is why concept and hook diversity carries the account (per Blue Sense Digital). Ask your Meta rep for the **creative similarity score** to catch ads that are too alike before they bundle.
6. **The hook targets the audience, not just the scroll.** A hook's job is to grab the *right* person, not anyone. Over-hooking (broad intrigue that stops everyone) trains the optimizer on the wrong audience and tanks down-funnel performance (per Blue Sense Digital, Alessio Cordeddu).
| Cold ad set frequency above 2 | Too little creative diversity/volume | Increase production now; freq >2 on cold is a red flag (per Blue Sense Digital) |
| Performance collapsed overnight, ad strategy unchanged | Best-selling sizes/SKUs out of stock | Check inventory before touching the ads (per Blue Sense Digital) |
| Whole top portfolio is solution-aware or lower | Funnel starved at the top | Add top-of-funnel content; refilling the top also lifts lower-funnel (per Motion) |
| Winner suddenly fading, competitors using your angle | Messaging saturation | Pivot to a new angle before the market dilutes it further (per Motion) |


Three points on how to use the four levers in practice:
- **Diversity lives at the stream level**, not the execution level. A stream is an audience-angle combination. Cosmetic variations on the same message are not diversity (per Alessio Cordeddu). Use the **3A frame**: Audience (identity, motivation, buying context, not demographics), Angle, Ad. Once audience-angle locks, Ad and awareness stage are multipliers on a validated base.
- **Go deep before wide.** Iterate many angles on one audience before expanding to new audiences; it compounds faster (per Alessio Cordeddu).
- **Organic performance predicts paid.** Test formats organically first; port the winners into paid (corroborated).

Production and craft rules that hold across formats:
- **Pace fast.** Cut roughly every 3 seconds, jump cuts, punch-ins, movement. Static layouts lose retention (corroborated).
- **Deliver the primary benefit in 0-2 seconds**, open mid-action with no intro, and target 25-35 seconds. Heavy 15-second problem-agitation intros are outdated (per Alessio Cordeddu).
- **The hook has three independent levers**: visual, copy/overlay text, and audio. Changing one can double the hook rate even when the others are fine (per Blue Sense Digital, Motion).
- **Shoot modular.** Capture 30 hook variations and 10 bodies separately, then recombine. Clone a winning hook's first 3 seconds onto many bodies to multiply winners without rebuilding (per Alessio Cordeddu, Blue Sense Digital).
- **Refresh fatigued winners, don't rebuild.** Shoot new hooks with a different person (EGC) over the same proven body (CGC); build an ad family around the concept with new talent, formats, personas, and narratives (per Blue Sense Digital, Motion).
- **80%+ of a winning account's results come from 2-3 proven structures** (often PAS). Commit to a structure far longer than feels comfortable before cycling (per Alessio Cordeddu).
- **Statics can carry full conversion**: structure eye movement as curiosity-gap, then close the gap with the product, then social proof. Complex products do not require video (per Blue Sense Digital).
- **Test three UGC types against each other** rather than assuming one wins: low-fi yapper (talking points not a script, one-take phone, soft CTA), problem-solution (memorized script delivered naturally), and high-fi (per Motion).
- **Use offer-only hooks during buy
