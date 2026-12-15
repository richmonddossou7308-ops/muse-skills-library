---
name: advertorial-specialist
description: The system for building advertorial landing pages — native-editorial presell pages that warm cold, skeptical, problem-aware traffic and hand it off to a quiz, PDP, or checkout. Use whenever the task is to write, structure, brief, diagnose, or score an advertorial, a listicle / buyer's guide, a comparison or "reasons-why" page, or any editorial-styled landing page that is not a standard shop page. Covers choosing the editorial identity (storytelling, authority/expert, listicle/buyer's-guide, case study, reasons-why, comparison, breaking-news/discovery, warning/fear, whistleblower/scandal, local-relatable), running the foundational research before a word is written, building the page on the proven 10-part skeleton, naming the mechanism, stacking the three proof layers, placing CTAs, and shipping it on the Lumen Next.js scaffold. Triggers on write an advertorial, build a listicle, build a buyer's guide, presell this offer, what advertorial type should I use, name the mechanism for this page, why isn't this landing page converting, score this advertorial, make this read like an article. Pairs with lumen-product for the mechanism, claims register, offer, and personas; direct-response-copy for the Copy Blocks engine and long-form formats; meta-creative-playbook for awareness stages, personas, and the ad-to-page bridge; yehonatan-voice for editorial tone and anti-AI prose; lumen-creative-director for the on-page image specs.
---

# Advertorial Specialist

## When to use this skill

Use when the request matches: The system for building advertorial landing pages — native-editorial presell pages that warm cold, skeptical, problem-aware traffic and hand it off to a quiz, PDP, or checkout. Use whenever the task is to write, structure, brief, diagnose, or score an advertorial, a listicle / buyer's guide, a compa

## When NOT to use this skill

Not for buying or managing paid campaigns in Ads Manager, and not for unrelated organic content, product packshots, or generic copywriting outside direct-response advertising.

An advertorial is an ad wearing an editorial's clothes. It exists to take a cold reader who would bounce off a product page, lower their sales-defense by looking like the article they were already reading, walk them through a self-directed paradigm shift, and hand them — pre-sold and solution-aware — to the next step (for Lumen, the quiz). It is the single highest-leverage asset for the audiences Lumen can actually scale: the unaware and problem-aware women who do not yet believe a device is the answer.

This skill governs the *structure and craft* of that page. It does not own the product facts or the prose:

- **`lumen-product`** owns the mechanism, the claims register (what we can and cannot say), the offer, and the five personas. Every mechanism name, stat, and price on the page comes from there. Never invent one.
- **`direct-response-copy`** owns the Copy Blocks engine (Pain, Promise, Proof, Constraints, Curiosity, Conditions) and the long-form format spine. The advertorial is one of its formats; this skill is the Lumen-specific, page-level expansion of it.
- **`yehonatan-voice`** owns the prose: no em-dashes, first person, no hype, specifics over adjectives. It wins any tie on wording.
- **`meta-creative-playbook`** owns awareness stages, personas, and the bridge from the ad that delivered the click.
- **`lumen-creative-director`** owns the image specs the page renders (device-locked, on-image text baked).

## The one idea underneath it

A product page assumes intent; an advertorial *creates* it. People do not bounce because the price is wrong — they bounce because they do not yet have enough desire or belief to care about the price. So an advertorial never opens by selling. It opens by being interesting, mirrors a pain the reader already feels, blames an invisible structural villain (not the reader's willpower), names the one thing that was never measured, proves it three ways, and only then — once the reader has re-decided what their problem even is — points at the next step. If the page reads like a sales letter, it has already failed; the reader's shield went back up on line one.

Two rules are not negotiable, both inherited and reinforced here:

1. **Never fabricate proof.** No invented stats, studies, testimonials, or stock-avatar "patients." For an advertorial this is doubly load-bearing: fake comment threads, fake doctors, and fake countdowns are exactly the tells that snap a skeptical reader out of the editorial frame, and they are a compliance landmine on a paid account. Use only the proof in `lumen-product`'s claims register.
2. **Match the awareness level.** Advertorials win for unaware and problem-aware cold traffic. For product-aware and most-aware buyers, send them to the product page instead — they do not need the story, they need the discount. Picking the wrong altitude wastes the whole page.

## The pipeline (how to build one end to end)

Work it in order. Most failures are skipped steps, not bad sentences.

1. **Research foundation first.** Before writing, build the foundational docs — research, avatar, offer brief, and the (max six) necessary beliefs the reader must hold to act. For Lumen these are *pulled from the research brain, not imagined.* See `references/research-and-foundation.md`.
2. **Pick the persona and the obstacle.** One persona (from `lumen-product`), and the single biggest thing standing between them and belief. The obstacle picks the format.
3. **Pick the editorial identity.** Choose one of the ten types by obstacle and awareness — the page must commit to one identity and wear it the whole way down. See `references/advertorial-types.md`.
4. **Name the mechanism and the villain.** Reframe blame onto a specific, visual, *named* mechanism drawn from `lumen-product`. Concrete metaphor, not abstract jargon. See `references/proof-and-claims.md`.
5. **Draft on the 10-part skeleton.** Native-news disguise → pattern-interrupt headline → empathy open → "not your fault" reframe → named mechanism → question-headed body → product graveyard → verified proof → risk reversal → quiz link. Write in blocks, not paragraphs. See `references/page-skeleton.md`.
6. **Stack three proof layers** — mechanism, social, demonstration — using only approved proof. See `references/proof-and-claims.md`.
7. **Place the CTAs** (≈4: after hook, after mechanism, after proof, after risk reversal; plus the sticky mobile rail) and write them soft — "find your burner type," not "buy now."
8. **Chief it.** Edit for flow and strip the AI tells (staccato fragments, wall-of-pain openings, grade-12 words). See `references/copy-system.md`.
9. **Score and ship.** Run `scripts/score_advertorial.py`, fix the flags, then build on the scaffold. See `references/build-and-ship.md`.

## Choosing the identity in 60 seconds

The reader's #1 obstacle picks the format. Full table and worked competitor examples in `references/advertorial-types.md`; the short version:

| The reader's obstacle | Identity to reach for |
|---|---|
| Low trust in the product / "seen it all" | Storytelling or case study (proof early), or buyer's guide / comparison |
| Needs permission to act | Authority / expert |
| Too many options, can't choose | Comparison or reasons-why (discredit the rest, leave yours) |
| "Will this work for someone like me?" | Case study or local-relatable matched to the persona |
| Skeptical, scientifically literate | Buyer's guide or breaking-news/discovery with honest caveats |
| Doesn't know they have the problem (unaware) | Breaking-news/discovery or warning/fear (open a new problem) |

## What this skill is not

It is not a swipe-and-rewrite shortcut. The losing move — paste a competitor's page into a model and say "rewrite this for Lumen" — skips the research that makes any of it convert, and it is explicitly what this skill replaces. It does not invent proof, write medical or disease claims (`lumen-product` draws that line), use fake scarcity or staged comment threads, or chase a clever headline at the cost of clarity. It governs how to build the page; the product truth, the prose, and the images live in the skills it pairs with.

## Using this skill

Pull the reference for the task instead of loading everything:

- Choosing the editorial identity, or studying how live winners are built → `references/advertorial-types.md`
- Drafting or auditing the page structure, section by section → `references/page-skeleton.md`
- Doing the research before writing, and wiring it to Lumen's research brain → `references/research-and-foundation.md`
- Writing the actual copy — Copy Blocks at page scale, headlines, sub-headlines, anti-AI craft, reading level → `references/copy-system.md`
- Naming the mechanism, stacking proof, and staying inside the claims register → `references/proof-and-claims.md`
- Building it on the Next.js scaffold, placing CTAs, hitting the KPIs, and deploying → `references/build-and-ship.md`
- Scoring a finished page → `scripts/score_advertorial.py`


## Enriched from YouTube research (2026-06-24)
A few field notes that sit across the whole pipeline:

- **Hold funnel congruence end to end.** The promise and identity in the ad must match the headline, angle, and offer on the page, and the page must match the quiz it hands off to. Misaligned pages cannot be fixed by better creative, so validate ad-to-page relevance before you test anything else (per Sweat Equity, Blue Sense Digital, Alessio Cordeddu) (corroborated).
- **One page per angle, not one page for everything.** Build a custom advertorial for each positioning or persona angle rather than routing every ad to a generic homepage, so the page opens on the exact problem the ad raised (per Blue Sense Digital, Greg Isenberg) (corroborated).
- **Don't fear the long quiz at the handoff.** Intentional friction — a long, specific quiz — raises intent and psychological commitment instead of killing it; completion is itself a high-intent signal, so the page should sell the quiz as worth doing, not apologize for it (per Sweat Equity, Austin Marchese) (corroborated).
