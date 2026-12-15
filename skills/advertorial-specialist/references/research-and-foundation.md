# Research and foundation — do this before you write

The difference between an advertorial that prints and one that dies is almost never the sentences. It is whether the page was built on real research about the product, the reader, and the offer, or whether someone pasted a swipe into a model and said "rewrite this for us." The losing move skips the research; this skill replaces it. The output quality is directly proportional to the input quality — so the foundation is built once, then reused for every variant.

## The four foundational docs

Build these four before drafting. They are the inputs every section of the page draws from.

1. **Research doc** — the deep voice-of-customer and market picture: the pains, the failed attempts, the objections, the desires, the exact language the reader uses, the level of awareness, and the "why now" in the world that makes the problem urgent. For Lumen this is *pulled from the research brain* (below), not invented.
2. **Avatar sheet** — one specific persona (from `lumen-product`'s five), written so concretely you could draft the first three lines of the page from it alone: their situation, the real block, what they have already tried and why it failed, their deepest fear or desire, and 4–8 verbatim lines in their own words.
3. **Offer brief** — the funnel architecture (advertorial → quiz → shop), the awareness stage and sophistication, the unique mechanism, the proof inventory, and the program to lead. Offer facts come from `lumen-product`.
4. **Necessary beliefs** — the maximum six beliefs the reader must hold to act. This is the spine of persuasion: marketing is belief change. List the six, then make every section of the page install or reinforce one of them. If a paragraph doesn't move a necessary belief, cut it.

Example necessary-belief set for the menopause-plateau persona: (1) my metabolism is not permanently broken; (2) the real reason the scale stuck is a measurable fuel-partition shift, not my willpower; (3) the one variable that changed was never being measured; (4) a breath reading can make it visible day to day; (5) the things I already tried could not have worked, by design; (6) the risk of trying is near zero (30-day guarantee). The page exists to install those six.

## The big idea = product × market × prospect

Before naming the mechanism, find the big idea at the intersection of three things:
- **Product** — what is genuinely unique. Stack the features and find the one (or the unique combination) you can defend. For Lumen: a breath-measured, real-time fat-vs-carb reading — the fuel-partition signal a CGM (glucose only) and ketone strips (ketosis only) cannot show.
- **Market** — where belief currently sits and what the live debate is. Don't get so far ahead of the reader that the idea sounds esoteric, or so far behind that it bores them. Aim at the emerging-but-credible idea.
- **Prospect** — which persona and which obstacle you are solving for.

The big idea is the solution that satisfies all three at once. It is the main work; the copy is downstream of it.

## Intermediaries — how to open new markets

A **mechanism** is unique to the product; an **intermediary** is the familiar concept that is one step before it. Naming the intermediary lets you find adjacent, urgent pain points the same mechanism can address — which is how you scale beyond the obvious market. For Lumen the core mechanism is the breath-read fuel partition; the intermediary is *metabolic flexibility / fat-adaptation*. From that intermediary you can reach adjacent problems the same reading speaks to (energy crashes, afternoon cravings, post-GLP-1 regain, plateau after a deficit) and write unaware-stage angles into them — as long as every claim stays inside `lumen-product`'s register and never crosses into disease treatment.

## "Why now" — surf the zeitgeist

The strongest advertorials answer "why is this a problem *right now*." Tie the mechanism to something moving through the culture that the reader already half-believes (the way microplastics and seed oils carry other health advertorials). For Lumen the honest, on-register "why now" hooks are: the menopause-metabolism conversation finally going mainstream; the GLP-1 wave and the looming question of what happens after the taper; and the broader shift from tracking inputs (calories) to measuring outputs. Pick the one that matches the persona. Do not borrow a scare (microplastics) that Lumen cannot substantiate.

## Wiring it to the Lumen research brain

For Lumen, the research doc and avatar sheet are populated from real data, not guesses. The dashboard already stores voice-of-customer in the `research_snippets` table and surfaces it through `Dashboard/lib/ai/brief-context.ts` (`loadBriefContext({ clientId })`), the same loader the brief and creative-spec generators use. Pull from it by the fields that map to the page:

| Page input | research_snippets source |
|---|---|
| Empathy open + verbatim pull-quotes | `snippet_type = 'pain'` and `'language_gem'`, filtered by `persona` + `awareness_stage`, sorted by `confidence`; `verbatim_hook` for headline candidates |
| "Not your fault" reframe | `snippet_type = 'pain'` themes (`pain_theme`) the reframe must name |
| Question-headed sections + objection handling | `snippet_type = 'objection'` |
| Risk-reversal framing | objections about cost/trust/return policy |
| Product graveyard | `competitor_complaint` snippets + the `competitor_ads` table (what they tried and abandoned) |
| Identity / "why now" | `awareness_stage` distribution for the persona; `trigger_event` snippets |

`loadBriefContext()` returns `pains`, `objections`, `desires`, `languageGems`, `trustpilot`, `winners` (own top ads), and `competitors` (AI-tagged). It fails soft — if the DB is unavailable, fall back to `lumen-product`'s persona file (`references/persona-product-fit.md`) and the copy bank (`Ad Account Management/copy-bank/`), and flag that the page was built without live VoC so it gets a research pass before scaling. Never fabricate a "verbatim" quote to fill a gap; mark it `[FLAG: REAL_VOC_NEEDED]`.

## Then, and only then, swipe

Once the foundation exists, study a winning competitor page for *structure* (which identity, where the proof sits, how the CTA is framed) — never to copy its words. The swipe gives you the skeleton; the foundation gives you the substance. Combine them on the 10-part spine.
