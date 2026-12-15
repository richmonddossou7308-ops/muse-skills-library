# Chapter 54: Visual Hierarchy Checks, Grouping and Readable Measure

## Purpose
Quick tests for whether the eye lands where you intended, how grouping and restraint build hierarchy, and how to treat the several published ranges for line length. Hierarchy basics are in ch18, typography laws in ch21, palette roles in ch22 and ch46, typographic accessibility in ch43.

## 54.1 The squint test
**Principle.** Blur the page, or view it as a thumbnail, so only large shapes and masses remain; if the element you meant to emphasise is what stands out, the hierarchy works.
**How it works.** At low detail the eye reads contrast, size and position, not words.
**Moves.**
- Run it on desktop and on mobile: hierarchy can change between sizes.
- Run it with real content, not the template, because strong images or colours can override the planned hierarchy.
- Use the same blurred view to check what the eye groups (54.2).
**Evidence.** practitioner.
**Trade-off.** Fast and free; it judges visual priority only, so contrast and readability need separate checks (ch43).
**Does not hold when.** The page is meant to be read, not glanced at (long-form text).

## 54.2 Hierarchy levers and grouping
**Principle.** Visual hierarchy depends on three levers: contrast (value and saturation, not colour alone), scale (larger means more important) and grouping (proximity, space, borders or backgrounds). Define the content hierarchy first, then the visual one, then test with users.
**How it works.** The eye groups elements that are close together, and proximity can override colour or shape; other cues (similarity, closure, common region) matter, but spacing is usually the strongest.
**Moves.**
- Rank the content first, design the visual hierarchy to match, then check that the most important element is still the most prominent with real content.
- Keep designs simple: at most two primary and two secondary colours, warm strong colours reserved for errors and warnings, about three contrast treatments and three text sizes (practitioner guidelines, not laws).
- Give the most important element more white space and put headings closer to their own content than to unrelated items; in forms group related fields into logical blocks.
- Use a colour for the same meaning everywhere, add functional colours for error, success, warning and disabled states, and build the palette at the start (ch22).
- Do not assume colours have universal meanings: research on colour symbolism is limited and interpretation varies across cultures. Test meanings with the actual audience when they matter, and never rely on symbolism as the only signal (ch43.2).
**Evidence.** practitioner (levers, restraint numbers, colour symbolism).
**Trade-off.** Restraint makes complex products harder to differentiate; they may need more levels.
**Does not hold when.** The design is intentionally dense, such as a data dashboard with many equal items (ch34).

## 54.3 Spacing from one unit
**Principle.** Spacing should follow a scale based on one base unit so margins, gutters and gaps stay consistent; developers ask for a coherent scale, not arbitrary values.
**Moves.**
- Choose a base unit (commonly 8) and use its multiples; start from about 12 columns on desktop and about 4 on mobile as common practice, then adapt to content (ch46.2 for the rule-based version).
- Name a few elevation levels for shadows (low, medium, high) instead of ad hoc shadows, and name type styles by function (title, subtitle, body, caption, button label) rather than by size.
**Evidence.** general (column counts are common practice); practitioner (naming).
**Trade-off.** A scale removes local freedom; document when a deviation is allowed.
**Does not hold when.** The content needs a bespoke layout; record the exception.

## 54.4 Line length: ranges, not a number
**Principle.** Comfortable line length is a range, not a single rule, and published guidance differs.
**How it works.** One typography guideline suggests 45-90 characters per line including spaces, a web platform document suggests about 70-80, and ch21 gives 45-75 and ch43 about 60ch. All are intervals, not measured thresholds.
**Moves.**
- Cap the width of text blocks so lines stay inside the chosen range, and avoid very long lines that make it hard to find the next line.
- Treat minimum body size as a convention and test on real devices.
**Evidence.** practitioner (ranges); platform-statement (the web range).
**Sources disagree:** 45-90 versus 70-80 versus the 45-75 of ch21; keep the overlapping band (about 70) as a starting point and test with the real font and content.
**Trade-off.** Narrow measures raise line-break frequency; wide ones lose the next line.
**Does not hold when.** A short caption or a table cell has its own width logic.

## 54.5 Test text and layouts with real content
**Principle.** Test with real content and real people completing a task; qualitative tests come before quantitative ones, and an A/B test is useful only to compare versions that already make sense.
**Moves.**
- Ask a few people to explain aloud what they understand from a short piece of text or a screen, using real copy instead of placeholder text; about five people is common practice, not a statistical number.
- Run A/B tests afterwards to compare the two best options (conversion experiments belong to `conversion-and-paid-growth`).
**Evidence.** practitioner.
**Trade-off.** Small tests are fast and cannot size an effect (ch50.4).
**Does not hold when.** Traffic is high and the options are already validated; an experiment may come first.

## Checklist
- [ ] Squint test on desktop and mobile with real content.
- [ ] Content ranked before visual hierarchy.
- [ ] Grouping by spacing checked blurred.
- [ ] One base unit, named elevations and type roles.
- [ ] Line length inside a tested range.

## Connects To
ch18 (hierarchy, shadows), ch21 (laws), ch22 (colour), ch34 (audit), ch43 (accessibility), ch46 (foundations), ch50 (testing).
