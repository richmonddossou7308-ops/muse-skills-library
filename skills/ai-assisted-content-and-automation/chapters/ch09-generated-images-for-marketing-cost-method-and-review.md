# Chapter 9: Generated Images for Marketing: Concept, Method, Cost and Review

## Core Idea
Ch06 covers consent, rights and phased approval for avatars, voice and video. This chapter covers the working method for **still images and edits** in marketing: start from a concept with a reason, compare methods on real material, count cost per approved image (not per attempt), keep text and real products out of the model's hands, and review at enlargement. Model-specific prompt syntax stays in `image-gen-prompts`.

## 9.1 Concept first, then prompt
- **Principle**: A prompt is the last step. First decide what is seen, what message it carries and for whom; then write the prompt.
- **How it works**: Ask for three concept options, each with its reason, and let a person choose. This is the cheapest point at which human judgement adds most.
- **Moves**: Use the same prompt fields every time so prompts stay comparable: subject, environment, light, composition, style, palette, things to avoid, format. Choose the aspect ratio from the channel where the image will appear. For a layout with copy, say where the empty space for the headline goes. Describe the subject, the setting, the light and the framing, not only the noun.
- **Evidence**: general; the field list is a practitioner template to validate on real material.
- **Trade-off**: A fixed template can make a whole series look alike; vary one field on purpose.
- **Does not hold when**: The image solves one narrow technical problem (remove a background or an object): then the concept step is skipped but the review step stays.

## 9.2 Choose a method on a grid, with real material
- **Principle**: Judge generation methods on a fixed grid, on a small batch of the client's real creatives, before adopting one. Demo prompts flatter every method.
- **Grid**: brand fidelity, product fidelity, text legibility, artefacts, time, cost per approved image.
- **Moves**: Score each sample against the grid; keep the scores in a table so the next project can reuse them. Re-check which features your plan actually includes before promising a deliverable, and keep a dated note of the features you rely on.
- **Evidence**: general.
- **Does not hold when**: The method is imposed by the client or the tool already in use; then the grid becomes a list of known weaknesses to design around.

## 9.3 Cost per approved output
- **Principle**: Many generation services bill per output unit and charge for each retry, so attempts multiply cost. Compare methods by **total spend including failed attempts divided by the images that pass review**.
- **Moves**: Make a price check a required step in the agent's or workflow's instructions before any generation starts. Log the cost of each generation, review usage regularly and set a spending limit at the provider (ch07). Budget the agent or workflow platform and the generation service separately: they are usually billed separately. For bulk work on many rows, estimate cost as units per row times rows, and test on a small sample first.
- **Evidence**: platform-statement (billing per unit and per retry); the cost-per-approved convention is a didactic one and does not measure quality over time.
- **Trade-off**: A cheap model that needs many retries can cost more than a dearer one that succeeds at once; the reverse holds for simple tasks. Measure on your own samples.
- **Does not hold when**: Prices change; re-read the current price page before any estimate.

## 9.4 Packaged products: do not let the model redraw them
- **Principle**: For products with labels, logos or text, a generator tends to distort the packaging. Generate an **empty scene** and place the real product on top.
- **How it works**: Generate the background without text at an angle and light matching the product photo. Mask the real product photo, add a soft contact shadow, set titles and callouts on separate text layers. Compare the export with the original at the size it will be published.
- **Evidence**: vendor-benchmark (a vendor study reports logo and text distortion as the most frequent error in generated product edits) plus practitioner consensus for the method; not tested in a controlled way here.
- **Risk**: Publishing altered labels, which viewers notice when they zoom in. Safe alternative: real packaging, checked at display size.
- **Does not hold when**: The product has no text or brand marks and fidelity is not a concern; or a real shot is available and cheaper.

## 9.5 Text goes in an editor
- **Principle**: Generated text inside images is often misspelled, because the model treats letters as shapes and does not check spelling (practitioner explanation).
- **Moves**: Generate the composition without text; set titles, logos and calls to action on separate layers in a design tool. For large batches, script the overlay. If text must be generated, ask for a few words only and read the result letter by letter.
- **Evidence**: practitioner.

## 9.6 Feedback loop and review
- **Moves**:
  - Give **specific, visible** feedback ("move the subject left", "warmer light", "remove the cup") instead of "make it nicer". Change one thing at a time in an edit; use a precise selection and a specific instruction (a named object and material). Generous selections often work better than thin ones.
  - After two or three rounds without improvement, change method or go back to the concept.
  - Look at every suggested variant at full size and discard those with deformed hands or text. Some subjects (celebrities, well-known brands) may be blocked by the tool.
  - Zoom in on hands, edges and text. For a series, put the images side by side and compare proportions: consistency must be designed with shared references, not assumed.
  - A person approves each image before it goes out.
- **Automated judge, human last**: A rubric-based judge (one prompt returning a score and pass or fail against written criteria) is a reasonable way to drop the weakest outputs; one reported multi-agent research system found a single-prompt rubric judge the most consistent setup, but that was not measured on images, and people still catch issues the judge misses. Keep the person at the end.
- **Evidence**: primary-source (for the judge, as a report on a research system); practitioner for the rest.

## 9.7 Variation and reproducibility
- **Fact**: Diffusion-based image models start from random noise and refine it under text guidance, so the same prompt gives different images each time. To reproduce a result, fix both the seed and the prompt (how seeds behave depends on the tool). Generate several variants and compare before choosing.

## 9.8 Use AI images for one problem, not for the visual direction
- Use them to solve a specific problem (background or object removal, an illustration) and not to replace the client's direction. For a local business, prefer real photos of products and places and use AI to refine them. Output of an AI design or writing feature is a draft that the designer checks for facts, edges and rights; a promotional review of an AI tool is not evidence, so test the tool on your own files.
- **Evidence**: general / practitioner.

## 9.9 Drafting and layout as two steps
- **Position**: A two-step workflow separates drafting from layout: a general-purpose text model drafts structure, headline variants and slide copy with lengths fitted to the boxes; a design tool sets the layout with the brand assets loaded first; a person finishes by hand. Check contrast and legibility before publishing. Details: `presentation-design`, `graphic-designer`.
- **Evidence**: general; a proposed method, not a tested result.

## 9.10 Dependence on one generation model
- **Principle**: A project that depends on one generation model inherits its limits and its end-of-life dates.
- **Moves**: Record the model name and version in the brief, note the maximum clip or output length it supports, and keep the model choice in **one configuration line** so it can be swapped without redoing the workflow.
- **Evidence**: platform-statement (vendor documentation states that preview versions can be closed on a published date). Names, limits and availability are a snapshot of 2026-12-04: re-check.

## 9.11 Prompt anatomy and style strength
- **Principle**: A good image prompt names the subject, the medium, the style, the light, the colours and the texture. Early text-to-image models handle negation poorly, so describe what you want rather than what you do not want.
- **Moves**: Start with a simple prompt as a baseline, then add one element at a time. Generate many simple variants before refining one.
- **Style strength**: A style-strength setting trades fidelity to the text against the generator's own aesthetic: low values follow the prompt closely, high values look more stylised. For client work with a precise brief start low; raise it only to explore.
- **Evidence**: general.
- **Does not hold when**: Behaviour depends on the model and its version, and parameter names and ranges are version-specific. Re-test on the one you use and check its current documentation.

## Common Mistakes
- Prompting before there is a concept.
- Comparing methods on demo prompts.
- Counting cost per attempt.
- Letting a model redraw labels and logos.
- Approving at thumbnail size.

## Checklist
- [ ] Concept with its reason chosen by a person
- [ ] Prompt fields filled the same way every time; format chosen for the channel
- [ ] Method scored on the grid with real material
- [ ] Price check, cost log and provider limit in place
- [ ] Real product placed over an empty scene; text on separate layers
- [ ] Checked at enlargement and side by side across the series
- [ ] A person approved each image

## Connects To
- ch04 (approval gates), ch05 (cost and spend caps), ch06 (consent, rights, safe zones, alt text), ch07 (limits and keys).
- `image-gen-prompts` for model prompts; `art-director`, `graphic-designer` for visual direction and layout; `photocraft-expert` for editing craft.
