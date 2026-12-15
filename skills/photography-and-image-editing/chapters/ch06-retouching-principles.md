# Chapter 6: Retouching Principles

## Purpose
The order, restraint and reversibility that make retouching look natural: global-to-local sequence, non-destructive structure, masks, dodge and burn, skin and portrait work, detail (sharpening, noise, texture), geometry and blur. Tool operation is out of scope. Evidence labels: **general**, **practitioner**, **platform-statement**.

## 6.1 Global to local, in a fixed order
- **Principle**: Work in a fixed order so each step sees the image the next step will change: evaluate composition, crop and straighten, white balance, exposure and tones, curves, colour, detail and noise, local masks, finishing, export.
- **How it works**: Geometry depends on the crop, tone on the white balance, local work on global tone. Sharpening comes last because its amount depends on the final output size and destination.
- **Moves**: Develop the raw first (global exposure, colour, noise, detail), then do pixel work (cutouts, composites, cleanup). Edit one photo fully, copy settings to similar photos and correct only exposure there. A brief version for design use: crop, exposure, contrast, white balance, moderate saturation, and apply the same corrections to every image in a series; mismatched temperatures make a good layout look messy.
- **Evidence**: general (a convention, not a standard); platform-statement (one editor's tutorial order).
- **Trade-off**: A fixed order is efficient but can hide that a problem belongs earlier.
- **Does not hold when**: if the sliders end far from zero, the problem may have been in capture rather than in editing. Sources disagree on dehaze-type controls: some use them globally, others only as a local adjustment.

## 6.2 Restraint: every adjustment has a cost
- **Principle**: Each step needs a visible reason and should stop as soon as the effect is seen, not when the screen merely looks pleasing.
- **Moves**: Switch all adjustments off and on again to test the edit; step back by about a third on any strong slider; raise a slider until the effect shows, then step back. Over-saturation and over-sharpening make defects more visible. After hours at the screen compare the photo later with fresh eyes. Match the warmth of the photo to the design palette.
- **Evidence**: practitioner (the one-third step is a heuristic, not a threshold).
- **Trade-off**: Subtle edits can read as unedited to a client who expects visible change.
- **Does not hold when**: a stylised, deliberately strong look is the brief.
- **Risk**: Pushing powerful controls gives artificial results such as heavy skies or halos. Safe alternative: take a break, compare, lower the layer opacity.

## 6.3 Reversible structure
- **Principle**: A retouching workflow stays reversible when every correction lives on its own layer, adjustment or re-editable embedded object, and the original is never changed.
- **Moves**: Apply corrections as adjustment layers; keep filter work re-editable; crop by hiding pixels rather than deleting them; keep a layered master; if a correction is too strong lower its opacity instead of undoing. Non-destructive editors store adjustments as instructions and only export creates a new file; compare before and after from the step history. Perform removals on a separate layer.
- **Evidence**: platform-statement; general.
- **Trade-off**: Layered masters are larger and slower.
- **Does not hold when**: a one-off quick fix on a throwaway copy.

## 6.4 Masks: where, and how strongly
- **Principle**: A mask decides where an effect acts; hide parts of a layer instead of erasing pixels so every edit stays reversible.
- **How it works**: Black hides, white reveals, grey gives partial transparency. Local corrections painted with a soft brush at low opacity look natural because real surfaces are never one uniform tone; an even, full-strength correction looks flat.
- **Moves**: Add each adjustment as its own layer and paint the mask; build up gradually at around 30 percent opacity (platform example, apply the principle not the number) and vary strength across the area. Use graduated masks to darken a bright edge such as a sky, and a subject mask to lift shadows only on the subject. Refine broad saturation changes with a mask.
- **Evidence**: platform-statement; general.
- **Trade-off**: More masks give control and a harder file to maintain.
- **Does not hold when**: a global fix is enough.

## 6.5 Dodge and burn
- **Principle**: Lightening and darkening areas on separate neutral layers sculpts volume without shifting colour or removing texture.
- **Moves**: Use separate lighten and darken layers, low opacity and flow, and build up in small passes rather than one strong stroke. Zoom out often, because high magnification encourages over-correction; check the result viewed small or flipped. In landscapes finish with local dodge and burn on the foreground and avoid pushing saturation.
- **Evidence**: practitioner and general (small-pass percentages are common practice, not from a primary page).
- **Trade-off**: Subtle shaping against time.
- **Does not hold when**: strong edge contrast on small screens looks plastic.
- **Risk**: Over-strong dodge and burn looks synthetic. Safe alternative: low opacity and a check at reduced size.

## 6.6 Blemishes and skin
- **Principle**: Choose the removal method by the size of the blemish; separate maintenance of texture and tone from shaping of light.
- **Moves**: Use a healing-type brush for small spots and a patch-type tool for larger areas, sampling similar tone and texture, on a separate layer; remove temporary marks such as hairs or pimples and keep permanent features that define the person (moles, scars). Frequency separation cleans blemishes without touching light and colour; dodge and burn shapes and evens tone while keeping texture. A too-small radius puts texture into the colour layer. Use slight negative texture, masked, to soften skin without a plastic look; check at 100 percent.
- **Evidence**: practitioner.
- **Trade-off**: Retouchers disagree: some use dodge and burn for high-end skin and reserve frequency separation for fabric or e-commerce.
- **Does not hold when**: skin tones differ; one standard look gives poor results across them.
- **Risk**: Over-smoothing gives a mannequin look. Safe alternative: small moves, texture kept.

## 6.7 Eyes, teeth and lips
- **Principle**: Restraint: a pure white eye or a heavily darkened iris looks retouched.
- **Moves**: Whiten eye whites gently on a separate layer at low opacity with soft edges; change iris colour with a selection and a hue-type blend; add depth with light dodge and burn on catchlights, iris edge and lashes, keeping some natural shadow. For teeth use a masked adjustment that reduces yellow slightly and lightens a little, without pure white. For lips, lighten and darken gently to give volume and even colour, and check at reduced zoom. Brighten eyes locally rather than the whole face.
- **Evidence**: practitioner (values come from one tutorial and apply to that image); general.
- **Trade-off**: Subtlety against client expectation.
- **Does not hold when**: adjustment values depend on the photo; do not copy numbers.

## 6.8 Reshaping people and distortion
- **Principle**: Reshaping changes how a person looks, so use small moves and agree intensity with the person; pick the distortion tool by type of change.
- **Moves**: Organic reshaping uses liquify-type tools, geometric correction uses transform, wrap-type warps fit a flat element to a curved object. Keep the edit re-editable, use small moves with a large brush for soft lines, protect areas that must not move, and check background straight lines (walls, horizons), which bend with the body. Face-aware changes stay credible when moves are consistent, because a face keeps recognition only when proportions change coherently: many small moves, a reset path, a saved version before any extreme change. Keep distortion subtle; a slight change is more believable.
- **Evidence**: platform-statement; practitioner. Sources disagree on whether face-aware tools should be used on people at all or only on clothing and fabric.
- **Trade-off**: Commercial pressure against honesty to the person depicted (see chapter 9).
- **Does not hold when**: creative caricature, where sliders can go much further.
- **Risk**: Heavy body reshaping and bent background lines. Safe alternative: small moves, agreed intensity, line check.

## 6.9 Sharpening, texture and clarity
- **Principle**: Sharpening adds the difference between the image and a blurred copy to increase edge contrast in areas already in focus; it is the last step and cannot rescue blur.
- **How it works**: Texture acts on fine detail, clarity on midtone contrast over a larger area, dehaze on atmospheric haze. High clarity creates halos, the same artefact as over-sharpening.
- **Moves**: Sharpen a duplicate at 100 percent with a mask. Raise radius until halos are just visible, then lower the amount until natural; a threshold protects smooth areas such as skies; a radius that is too large creates halos. Judge at 100 percent zoom. Use clarity moderately on landscapes, dehaze in small steps on hazy skies; very strong dehaze removes useful detail. A good sharpening stays invisible.
- **Evidence**: platform-statement (sharpening workflow); general. Numeric ranges differ between applications; set by eye.
- **Trade-off**: Crispness against halos and noise.
- **Does not hold when**: the area is out of focus. Motion-reduction filters help only slight camera shake, not a moving subject; test on a copy at 100 percent and expect a result below a sharp original. Results work better with low noise and good exposure.

## 6.10 Noise
- **Principle**: Noise comes from unevenly arriving light (strongest in bright areas) and from sensor electronics (dominant in dark areas); denoising also softens real low-contrast detail.
- **Moves**: Reduce colour noise first since it costs little detail; treat luminance noise lightly, only as far as needed, especially on high-ISO shots. A little film-like grain can hide the plastic look of heavy reduction. High-ISO noise depends mostly on amplified shot noise and reduced dynamic range, not on the ISO number alone.
- **Evidence**: general.
- **Trade-off**: Smoothness against detail.
- **Does not hold when**: exact behaviour varies by sensor and camera.

## 6.11 Geometry: horizon, converging verticals, crop
- **Principle**: Straighten the horizon and set the crop first; correct converging verticals gradually, because strong corrections make buildings look squat.
- **Moves**: Use guides on lines that should be vertical, repeat on three or four verticals while checking horizontals; add constraints to a wide-angle correction gradually and check the enlarged preview; crop the empty edges the correction leaves. Where filling is needed, inspect invented pixels for repetition. A non-destructive crop hides pixels, leaving room to change the format later.
- **Evidence**: practitioner; platform-statement (non-destructive crop).
- **Trade-off**: Straight lines against natural proportions.
- **Does not hold when**: perspective distortion is part of the intended look.

## 6.12 Light effects
- **Principle**: A convincing light effect has a visible source, a consistent direction and a colour that matches the scene; it is easy to overdo.
- **Moves**: Build light as bright shapes on black blended with a screen-type mode (a black rectangle in normal mode means the wrong mode); identify the light's source in the photo first, tint to the scene, lower the opacity more than seems right, check at real size on another screen. Limit glow to highlights, keep it low and blur it to the scene (stronger in fog, weaker on a clear night). A lens flare must match the optics: place it on the light source; a wide aperture gives round orbs (portraits), a small aperture gives star shapes (landscapes); generated and photographed flares each have merits, compare at real size. Converting day to night works in stages: colour on the ground layer only, a mask to reveal the day version, soft lamps and windows, light pools, subtle glow.
- **Evidence**: practitioner; general.
- **Trade-off**: Drama against believability.
- **Does not hold when**: sources on exact blur radius and blend mode were few; treat every value as a starting point.
- **Risk**: A strong glow lifts shadows into milky grey. Safe alternative: low opacity and a highlights-only mask.

## 6.13 Reading a worked example
- **Principle**: The value of an edited example lies in the reasoning, not only the result.
- **Moves**: Ask what was wrong with the original, which controls fixed it, and whether the same fix works on the neighbouring photo; the last answer shows whether a preset is worth building. A finished look can be learnt by applying it and noting which controls it moved, then adjusting exposure and white balance for each photo.
- **Evidence**: practitioner.
- **Trade-off**: Reverse-engineering teaches control but can copy a look without intent.
- **Does not hold when**: the look's source is another person's protected work (see chapter 9).

## Checklist
1. Order: geometry, white balance and tone, colour, detail, local, sharpen last.
2. Every correction on its own layer; originals untouched.
3. Local work at low opacity, small passes.
4. People: keep identifying features; small moves; agree intensity.
5. Check at 100 percent and at thumbnail size.
