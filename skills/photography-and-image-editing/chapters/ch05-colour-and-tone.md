# Chapter 5: Colour and Tone

## Purpose
How to read, correct and then stylise tone and colour: white balance, exposure and the histogram, curves, saturation, selective colour, grading, black and white, matching and recolouring, and the viewing conditions that decide what you can trust. Evidence labels: **general**, **practitioner**, **platform-statement**.

## 5.1 Correct first, grade second
- **Principle**: Correction makes the image faithful and neutral; grading adds the creative look on top.
- **How it works**: Primary correction acts on the whole image; secondary correction isolates a range of tones or hues. The two terms are often used as synonyms; the distinction is one of purpose.
- **Moves**: Fix white balance, exposure and neutral tones first; apply stylistic colour only on that base. Raw data can be rebalanced after capture, so camera white balance is a starting point.
- **Evidence**: general.
- **Trade-off**: A strong look applied before correction hides problems and spreads them.
- **Does not hold when**: the creative look is the single deliverable and no neutral version is needed.

## 5.2 White balance and colour temperature
- **Principle**: White balance makes neutrals neutral by removing the colour cast of the light, using a surface that should be grey or white; colour temperature is a physical measure of light.
- **How it works**: Low kelvin values look warm, high values look cold, so the warm-cold labels run opposite to the numbers; read temperature as the light you assumed, not a colour you add.
- **Moves**: Sample a neutral, non-clipped grey or white point, then refine temperature and tint. After a neutral base, shift temperature on purpose to express mood: warm light suggests welcome and memory, cool light suggests distance and calm. Keep the same temperature across photos of one story. Check faces after every change. In landscapes keep some warmth in golden light, because a fully neutral balance can erase the mood.
- **Evidence**: general.
- **Trade-off**: Neutral is faithful; warm or cool is expressive.
- **Does not hold when**: the file is compressed JPEG or video. Heavy white-balance correction damages it, so correct at capture or keep changes small.

## 5.3 Exposure, histogram and clipping
- **Principle**: Set exposure first, then recover highlights and shadows, then set black and white points while watching for clipping; the histogram is a clue, not a verdict.
- **How it works**: Pixels stacked against the right edge suggest blown highlights; against the left, crushed shadows. On raw files the histogram is an approximation of the data. There is no ideal shape: night and snow scenes are dark or bright by nature.
- **Moves**: Exposure moves the whole image; highlights and shadows recover detail in bright and dark zones; whites and blacks fix the extreme points, using the clipping preview. Read the histogram together with the picture and ask whether the detail you want is kept. Check shot by shot when exposure changes across a shoot.
- **Evidence**: general.
- **Trade-off**: Recovering shadows lifts noise; recovering highlights flattens contrast.
- **Does not hold when**: sliders end far from zero on all controls; the problem was probably in capture.

## 5.4 Tone curves
- **Principle**: A curve maps input tones to output tones; a gentle S shape adds contrast, and point-based curves act on specific bands more precisely than a global contrast slider.
- **Moves**: Lift highlights and lower shadows to form an S; set points to change one band, such as midtones, without touching the highlights. Per-channel curves correct casts or create looks. Combine a curve with a mask for almost any local adjustment: the mask decides where, the curve decides how. Steep curves compress tones and cause clipping, so check the histogram.
- **Evidence**: general.
- **Trade-off**: More contrast reduces tonal separation at the ends.
- **Does not hold when**: tools differ in how a curve acts; check behaviour on your own tool.

## 5.5 Saturation, vibrance and selective colour
- **Principle**: Saturation raises all colours equally; vibrance raises weakly saturated colours more and protects skin tones, so it is the safer lever for portraits.
- **How it works**: Over-saturated images show orange skin, electric skies and plastic-looking greens. Colours outside the range of an sRGB screen are compressed on conversion and the loss cannot be recovered.
- **Moves**: Use vibrance first and keep saturation for small changes or a subdued look. Apply broad changes with a mask at low strength for natural variation; a small warming filter can unify a scene. A selective colour control adjusts hue, saturation and luminance per colour family: lower the luminance of blues to deepen skies, shift yellow-greens toward green for consistent foliage, unify skin by working on orange and red. Move gently and compare before and after, since strong pushes create bands between neighbouring colours.
- **Evidence**: general; practitioner (selective colour).
- **Trade-off**: Colour punch against believability.
- **Does not hold when**: the creative direction is deliberately unrealistic.

## 5.6 Grading and calibration
- **Principle**: Grading gives shadows, midtones and highlights their own tint and saturation to build a look; keep saturation low and build it gradually. Calibration shifts the three primary channels at the root, so a small move changes every tone.
- **Moves**: Start at zero saturation, choose the tint, raise saturation until the effect just shows; toggle the panel on and off to compare, and reduce if the photo looks painted. A warm highlights and cool shadows contrast is a common look. Check faces, because a strong tint in the highlights changes skin. Apply a calibration base to a series in small steps, then correct the rest with selective colour and white balance.
- **Evidence**: practitioner. Values quoted in guides are conventions, not rules.
- **Trade-off**: Strong looks age quickly and are hard to reverse.
- **Does not hold when**: the images must stay colour-accurate (product colour, documentary).

## 5.7 Black and white
- **Principle**: Convert with an adjustment that keeps colour data editable, not by switching the image to a grayscale mode, which discards it; plain desaturation is also destructive.
- **How it works**: In a black-and-white conversion each colour control works like a coloured filter on film: raising a colour brightens its tones, lowering darkens them. For portraits the red and yellow controls govern skin; for landscapes the blue and green control skies. Lower blue to darken a sky, raise red and yellow for softer skin. A channel mixer keeps highlights safe if its channel total stays near 100 percent; extreme or negative values give extreme looks, use them only on purpose.
- **Moves**: Use a conversion layer first and keep a grayscale mode for the final pass. Two or more masked layers can treat sky and foreground separately. Check the histogram, because the control may clip highlights without showing a channel total.
- **Evidence**: practitioner; the 100 percent rule is general practice.
- **Trade-off**: Practitioners differ on method (several masked layers, or a gradient map on top).
- **Does not hold when**: a one-click monochrome is enough for a thumbnail.

## 5.8 Matching images and recolouring objects
- **Principle**: Automatic matching brings two images to a shared cast; manual adjustments give more control. Recolouring works best when colour is separated from luminance, so original shadows and highlights survive.
- **Moves**: Use manual hue, saturation and photo-filter adjustments for precision; reserve a match command for quick shared tints, and check the result on a reference patch of neutral colour. To recolour, select the object, add a colour fill in a masked group and set a colour-type blend mode so the luminance below is preserved; adjust tone with a levels layer below instead of brightness on the hue control, which fades shadows. For product variants, duplicate the group and change only the colour.
- **Evidence**: platform-statement.
- **Trade-off**: Colour-type modes keep luminance only approximately; check highlights and shadows at real size.
- **Does not hold when**: matching commands behave differently between versions and colour modes; verify on your file.

## 5.9 Judging colour on a screen
- **Principle**: Judge colour and brightness on a known, stable display setup, because the screen, its automatic adjustments and the background around the photo change how it looks.
- **Moves**: Edit with a stable, known setup, reduce automatic colour or tone adjustments while editing, use one neutral mid-grey surround while evaluating, and check the result on a second device or background before delivery. Screens reproduce different colour ranges, so no photo looks identical everywhere. Skin tones vary between people, so each portrait needs its own adjustment, not one standard look: set white balance on a neutral point, then adjust the orange and red bands for skin.
- **Evidence**: practitioner.
- **Trade-off**: Sources disagree on whether automatic display tone features should be switched off while editing: some testimonies recommend it, one argues they keep edits consistent with the surrounding light. Grey surround is a common habit, not a measured optimum; no comparative data was found.
- **Does not hold when**: the final audience is on uncalibrated phones; then check there too.

## Checklist
1. Neutral base: white balance, exposure, black and white points.
2. Curve for contrast, mask for place.
3. Vibrance before saturation; faces checked after every colour move.
4. Look applied last, in small steps, toggled on and off.
5. Second screen before delivery.
