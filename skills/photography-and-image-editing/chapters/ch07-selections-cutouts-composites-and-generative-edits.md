# Chapter 7: Selections, Cutouts, Composites and Generative Edits

## Purpose
Isolating a subject, placing it in a believable scene, combining images with blend modes and masks, and checking what machine-generated fills have invented. Tool operation is out of scope. Evidence labels: **general**, **practitioner**, **platform-statement**.

## 7.1 A cutout depends on the source
- **Principle**: A clean cutout depends mainly on the source image: a subject clearly distinct from its background cuts out well, while fine hair on a similar background leaves halos.
- **How it works**: Automatic removal works best on sharp edges and uniform backgrounds; hair, fur, glass and transparent objects are the hardest cases.
- **Moves**: Start with an automatic selection, then refine edges by hand along hair; thin strands that cannot be recovered are better left out than painted badly. Choose the method by subject: channel-based for high-contrast fine edges, quick selection for simple objects, automatic subject selection for low-contrast images with detail, and a drawn path for sharp geometric outlines such as products, cars or packaging. Keep the result in a format that supports transparency.
- **Evidence**: practitioner; platform-statement (one vendor guide's hair workflow, check current steps).
- **Trade-off**: Automatic is fast and imprecise; manual is precise and slow.
- **Does not hold when**: tool availability and tiers change; check what the tool offers today.

## 7.2 The channel method for hair and fur
- **Principle**: Pick the channel with the most contrast between subject and background, duplicate it, boost contrast, and paint back what was cut.
- **Moves**: Duplicate the channel, push blacks and whites with levels, load it as a selection, invert it if the subject is darker than the background, then paint white on the mask to restore the face and shoulders.
- **Evidence**: practitioner.
- **Trade-off**: Pushing to pure black and white removes the half-tones that keep hair soft.
- **Does not hold when**: dark hair on a dark background; a subject close in tone to the background needs a brighter image first.

## 7.3 Check edges on two backgrounds
- **Principle**: A cutout must be checked at magnification and on both a light and a dark background, because halos invisible on white show on dark.
- **Moves**: Zoom to about 200 percent to check edges, then place the subject on light and dark backgrounds to reveal leftover pixels. Repair with restore and erase brushes, not by deleting. Colour spill at edges can be corrected by changing the hue of edge pixels while keeping brightness: a colour-blend layer clipped to the subject, painted softly, sampling colour from clean skin or hair, not from the backdrop; check on a neutral and a dark background.
- **Evidence**: practitioner.
- **Trade-off**: Edge cleaning is time-consuming and mostly invisible when done well.
- **Does not hold when**: a selection-refinement option that moves colour into the edge may not fix every fringe; verify.

## 7.4 Shadows and physical credibility
- **Principle**: A cutout looks pasted in until it casts a believable shadow; all shadows in a scene follow one light source.
- **How it works**: A drop shadow is built from offset, blur and opacity.
- **Moves**: Use one light direction and a distance proportional to the element's height above the surface: close and sharp for flat objects, long and soft for raised ones. A black-tinted, blurred duplicate behind the element works as a manual shadow. Opacity around 10 to 30 percent is a common starting point. Adjust light and colour of the subject to the new background, since shadows and colour temperature that do not match look pasted on.
- **Evidence**: general (the range is a common starting point, not a standard).
- **Trade-off**: Realism takes more steps than a default effect.
- **Does not hold when**: shadows with mixed directions in one scene produce an unintended collage effect, which may suit an intentional collage.

## 7.5 Replacing a background
- **Principle**: Replacing a background has two parts: isolating the subject cleanly, and making the new scene physically credible.
- **Moves**: Mask the subject or sky on the original layer and place the new background underneath, so colour adjustments apply only above it. Match light direction and colour temperature, horizon height and perspective to the camera angle; clean the edge fringes from the old background; add a contact shadow so the subject does not look pasted in. Unify colour and grain across the composite, and add shadows and remove casts on the subject with adjustment layers.
- **Evidence**: general; practitioner (matching shadows and casts is harder than shooting correctly from the start).
- **Trade-off**: The effort depends on how far the subject was shot from the intended background; plan the shoot for the final scene.
- **Does not hold when**: consent rules for people visible in the photo are regulated; verify the current text (chapter 9).

## 7.6 Blend modes
- **Principle**: Blend modes belong to families whose rule predicts the result: darkening modes remove white, lightening modes remove black, and contrast modes leave 50 percent grey invisible; colour-type modes change hue and saturation while keeping the luminance below.
- **Moves**: Decide whether you need to darken, lighten or add contrast, then pick a mode from that family; test several, since no single mode fits every effect.
- **Evidence**: practitioner.
- **Trade-off**: Different sources group modes differently and the number of modes depends on the software version.
- **Does not hold when**: you need exact results; test on your own file.

## 7.7 Double exposure and creative composites
- **Principle**: In a screen-mode double exposure the second image must be dark where the face is, because light areas make the face disappear.
- **Moves**: Separate the portrait from its background, place the second image over it, scale and set a screen-type mode, and balance layers. Choose silhouettes, sunset skylines or shaded mountains with true blacks. Keep layers and colours few. For a particle or dispersion effect, make the particles follow one direction (the direction of the wind), keep the face and shoulder intact, warp a duplicate, and match grain and colour to the photo.
- **Evidence**: practitioner. The film technique reduced each exposure so the total stayed correct; the digital equivalent is the balancing step.
- **Trade-off**: Strong effect against legibility of the face.
- **Does not hold when**: assets such as dispersion brushes are often not included and must be obtained separately; check the licence before use.

## 7.8 Generative and content-aware edits
- **Principle**: What a machine invents is an inference, not a record; the more area is invented, the more errors appear, so every generated area is inspected at full size.
- **How it works**: Removal works best on simple, uniform backgrounds; repeating patterns, faces and large invented areas show repetition or blur. Extending a canvas invents the new region and works better on sky, walls and gradients than detailed scenes. Moving a subject inside the same image rebuilds what was behind it.
- **Moves**: Work on a duplicate, not the original. Select an object with a generous margin that includes its shadow, because a leftover edge pixel is imitated and leaves a halo; remove in several small passes. Inspect the filled area at full size, then check hands and held objects; compare old and new borders at about 200 percent, checking horizon lines, repeated objects and cut-off hands; if repetition appears, retry with a smaller extension. Choose subjects clearly separated from the background. Keep the original file before any edit.
- **Evidence**: practitioner.
- **Trade-off**: Speed against hidden artefacts. Low-resolution or blurry images give weaker results.
- **Does not hold when**: tool behaviour changes between versions; one community thread reported that a single word can work better than an empty prompt for removal in some versions, so recheck on your own version.
- **Risk**: A written prompt can insert unwanted objects. Safe alternative: leave it empty for removal and check hands, text and fine details.

## 7.9 Choosing between removal and repositioning
- **Principle**: Choose by intent: isolate a subject for use on another background, or move it inside the same photo to make room for text.
- **Moves**: Test each on your own images before promising the result.
- **Evidence**: practitioner.
- **Trade-off**: Isolation is predictable; repositioning invents more.
- **Does not hold when**: subjects inside frames or grids and images used as page backgrounds may not work; the tool may refuse images without a clear subject.

## Checklist
1. Pick the selection method from the subject, not the tool.
2. Edges at about 200 percent, on a light and a dark background.
3. One light source: direction, colour, contact shadow.
4. Generated areas inspected at full size; hands and text checked.
5. Work on a copy; keep the original.
