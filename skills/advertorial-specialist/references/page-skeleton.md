# The 10-part skeleton — section by section

This is the proven spine for a Lumen advertorial, drawn from the analysis of high-scale live advertorials in `Lumen Advertorial/Build files/reference-analysis.md` and validated against the six competitor breakdowns in `advertorial-types.md`. Every page runs these ten parts in order. The editorial *identity* (storytelling, authority, etc.) changes the costume on each part; it does not change the sequence.

Each part below: the psychological job, the execution rule, and the React component on the Lumen scaffold that renders it (see `build-and-ship.md` for the component map).

## 1. The native-news disguise
- **Job:** drop the sales shield by matching the look of the article the reader just left.
- **Rule:** clean editorial layout — publication masthead, an "ADVERTISEMENT" / "ADVERTORIAL" label in small matted-gray caps (compliance + un-polished news feel), author byline, date (current year), and a read-time. Author is a contributor persona, not the brand.
- **Component:** `EditorialMasthead` + `TopBar`, then the byline fields on `NarrativeHeader`.

## 2. The pattern-interrupt headline
- **Job:** intercept the reader by naming a hidden, frustrating daily reality in plain language — no brand taglines, no hype.
- **Rule:** lead with a high-friction, contrarian, or investigative statement. The headline carries the Curiosity block and is worth ~90% of the test; write 10+ and pick. Sub-headline can pose problem (head) → hint of solution (sub).
- **Component:** `NarrativeHeader` (`headline`, `subhead`, `kicker`).

## 3. The first-person / peer empathy open
- **Job:** mirror the reader's private struggle so they think "this person understands my life."
- **Rule:** a raw, relatable baseline — the exact frustration of doing everything right and getting nothing. Get *permission* before pain (see `copy-system.md`): "maybe you've…" and first/third-person softeners. Do not open with a wall of pain; weave curiosity and proof in.
- **Component:** `ProtectedImageSlot` (camera-roll-style hero), `Prose`, `PullQuote`.

## 4. The "it's not your fault" reframe
- **Job:** lift the shame, transfer blame from willpower to a hidden structural villain.
- **Rule:** introduce the specific physiological reason the old rules stopped working. For Lumen this is the fuel-partition shift (menopause / GLP-1 taper / efficiency adaptation) — *flying blind* is the villain, not the reader and not even the hormone. Pull the exact mechanism from `lumen-product`.
- **Component:** `QuestionHeader` + `Prose` + `PullQuote`.

## 5. A named, branded mechanism
- **Job:** create a new diagnostic category in the reader's mind — turn a generic product into a precise, metric-driven reality.
- **Rule:** name the indicator clearly, no fake sci-fi jargon. For Lumen: the morning fuel-utilization reading (the breath-measured fat-vs-carb signal), the Lumen Level. Visual, concrete metaphor (a fuel gauge you can finally read), never an abstract one. See `proof-and-claims.md` for naming and the device-image slot.
- **Component:** `QuestionHeader` + `Prose`, then a `ProtectedImageSlot` for the device + app reading.

## 6. Question-headed body sections
- **Job:** validate skepticism by phrasing headers as the exact cynical questions the reader is asking the screen.
- **Rule:** organize the core copy around 2–4 direct questions — "Why isn't what I'm doing working?", "What actually changed under the surface?", "How is this different from the apps/scales/CGM I already use?" Each answer advances the inputs-vs-outputs argument.
- **Component:** repeated `QuestionHeader` + `Prose`.

## 7. The product graveyard
- **Job:** bury every alternative the reader already tried so they cannot file Lumen under an old, dismissed category.
- **Rule:** call out the popular alternatives by name and break each on a *structural* limitation (not "ours is better"). For Lumen: calorie/macro apps (track inputs), keto/long fasts (spike cortisol), the bathroom scale (one blunt number), CGMs (glucose only, needle). End with the one line Lumen does that none can.
- **Component:** `ProductGraveyard` (`items[]` of name/tracks/blindSpot + `lumenLine`).

## 8. The verified proof block (+ honest timeline)
- **Job:** give the analytical brain an unshakeable wall of credibility after the emotional arc.
- **Rule:** blend hard parameters with consumer-scale data. **Zero fabricated testimonials or stock avatars.** Use only the approved register (300k+ members, 80M+ breaths, TIME Best Inventions 2023, the 2,607-person study with stated limits, ~20-second reading, previously lab-only). Pair with an honest week-by-week timeline (Visibility → Flip → Fat adaptation → Flexibility) as the demonstration layer. Real Trustpilot panels only; placeholder reviews must be flagged for replacement before launch.
- **Component:** `LongitudinalDiary` (timeline) + `AnalyticalProofBand` (stats) + `Reviews` (real or clearly `[FLAG: REAL_REVIEWS]`).

## 9. Structural risk reversal
- **Job:** take the financial risk off the reader and put it on the brand — the friction remover, not the lead.
- **Rule:** present the offer plainly *after* belief is built: the three bundles from `lumen-product` (60-day $199, 12-month $299, lifetime $379), device included in each, FSA/HSA eligible, needle-free, 30-day money-back guarantee. Lead the program that fits the persona's fear (lifetime for "it must last"). No price reveal up top; no fake countdowns or "only 3 left."
- **Component:** `QuestionHeader` + `Prose` (the offer lines).

## 10. The direct quiz link (the CTA)
- **Job:** convert the momentum into a low-commitment diagnostic step, not a checkout.
- **Rule:** frame the next action as a free 60-second metabolic assessment that maps the reader and shows their burner type — "don't buy a device today; first find out if you're stuck in the loop." Bridge into the quiz's own opening line ("Every diet told you what to eat. None measured what your body did with it.") and pre-qualify the Step-12 frustration ("I eat less and less but the scale won't move").
- **Component:** `CoreCTA` (primary) + `StickyCTA` (mobile rail) + `ComplianceFooter` (disclaimer last).

## CTA placement across the page

Four placements, all soft ("find your burner type / take the 60-second assessment," never "buy now"):
1. **After the hook** (part 3) — catch the already-convinced.
2. **After the mechanism / graveyard** (parts 5–7) — catch the newly-reframed.
3. **After the proof** (part 8) — catch the analytical holdouts.
4. **After risk reversal** (part 9) — the primary CTA.
Plus the persistent `StickyCTA` mobile rail. All point to the same quiz URL.

## Visual rhythm rules (from reference-analysis.md)

- One high-contrast inline image per ~250–300 words. Camera-roll evidence, not glossy stock.
- Paragraphs ≤ 3 sentences / 4 lines, then a structural break. Never a wall of text.
- Headline 32–36px desktop / 24–28px mobile, tight line-height; body 16–18px, 1.5–1.6; 660px max reading column.
- Sub-headlines should tell the story on their own when read in sequence.

## Compliance boundaries (reject list)

From `reference-analysis.md` Section 3 and `lumen-product`'s claims register: no fake countdown timers, no staged social-comment threads or stock-avatar Q&A, no illegal disease claims (no "cures/reverses/treats"), no hard impulse cart-dumps. Do instead: verified case studies, honest metabolic-flexibility science, route to the intake quiz. The "this is an advertisement" disclaimer sits at the bottom, never the top.
