# Chapter 5: Correction, Grading, Scopes and Looks

## Purpose
SKILL.md section 8 says to grade for the look and when to grade. This chapter adds the method: correct before grading, read scopes instead of trusting the eye, manage colour space and bit depth, choose the right selection tool, and build a look without destroying skin. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general. Control names are software-specific; the principles are not. Version-dependent items are marked verify.

## 5.1 Correction first, grading second
- **Principle**: Correction makes shots technically accurate and consistent; grading gives them an intended mood. Some practitioners call the creative part "colour enhancement". (general)
- **How it works**: A look applied to unbalanced shots looks different on every clip, and a grading chain with one step per intention can be reordered and read later.
- **Moves**: Fix exposure, white balance and matching between clips first. Then add creative contrast, colour and local adjustments. Organise the chain so the first step handles balance and later steps carry creative choices; use one step per intention (balance, contrast and saturation, secondaries, look, finishing) and label each. Serial steps apply one after another; parallel steps start from the same image and are combined; order changes the result.
- **Evidence**: general; platform-statement for the node layout, which is a convention, not a rule.
- **Trade-off**: A long chain is slow to navigate; collapse what is settled.
- **Does not hold when**: a one-clip social piece where a single preset is adequate.

## 5.2 Scopes over eyes
- **Principle**: A monitor can mislead, because room light, calibration and eye fatigue change perception; colour decisions are more reliable when checked on measurement scopes, and no single scope is enough. (general)
- **How it works**: A waveform shows brightness across the frame: the bottom is shadows, the top is highlights, and a trace pressing against the top or bottom limit means detail is being lost to clipping. The parade compares channels. In the vectorscope, saturation is the distance from the centre and hue is the angle.
- **Moves**: Keep scopes open beside the viewer. Check the limits after every shadow or highlight move, because clipped detail cannot be recovered.
- **Evidence**: general; scope names and layouts differ between software.
- **Trade-off**: Scopes show numbers, not taste; use both.
- **Does not hold when**: you only need a rough social fix on a phone-calibrated screen.

## 5.3 A balancing sequence
- **Principle**: Remove dominant colour casts first, then check skin tones, then judge highlights on non-skin areas. (practitioner; example values are not restated)
- **Moves**: Temporarily raise saturation to see which colours dominate, then damp unwanted casts without fully removing them. Compare the correction on and off; lower any saturation boost that looks strong after a few minutes. Lift, gamma and gain overlap in tone, so after each wheel move re-check the other tonal ranges, especially shadows and highlights.
- **Evidence**: practitioner and general.
- **Trade-off**: A neutral result can look flat; decide how much warmth to keep.
- **Does not hold when**: the scene is deliberately coloured (sunset, neon), where the cast is the point.
- **Risk**: People tend to over-saturate, and the judgement of the image shifts after a few minutes of work; over-saturation removes the intermediate colours. Safe alternative: toggle the correction off and on, and step away before final decisions.

## 5.4 White balance against a neutral reference
- **Principle**: A neutral surface (a grey card or any colourless surface) should show overlapping red, green and blue channels on the parade and a vectorscope trace near the centre. (general)
- **Moves**: Shoot a neutral reference at the start of each setup when possible; align the parade channels, centre the trace, then decide how much warmth to keep.
- **Evidence**: general.
- **Trade-off**: Neutral is a starting point, not a goal.
- **Does not hold when**: mixed light sources make a neutral patch misleading, or the scene should stay warm.

## 5.5 Choose the tool by how local the change is
- **Principle**: Use broad controls for the whole image, curves or tonal zones for a range, and selections for a specific area. (general)
- **Moves**: Primaries for a flat image; a luminance curve to add contrast in highlights only; a saturation-versus-luminance curve to saturate dark tones only; zone controls to adjust contrast and saturation per brightness zone, comparing with the wheels. Watch the waveform so shadows and highlights do not reach the limits.
- **Evidence**: general; exact slider behaviour and availability by software edition were not verified (verify in the manual).
- **Trade-off**: More local tools mean more places to fail between frames.
- **Does not hold when**: the shot needs only an exposure shift.

## 5.6 Curves that relate one property to another, and qualifiers
- **Principle**: A curve such as hue versus saturation gives targeted control without a matte but acts on the whole frame; a qualifier selects an area by hue, saturation or luminance, and the quality of its matte decides how clean the correction looks. (general; practitioner)
- **Moves**: For a hue curve, place a point on the colour to change, add two side points to confine the change to a band of hue, then move the central point. For a qualifier, view the matte in black and white where edge problems show; soften the selection; put the qualifier in its own step so its strength can be adjusted; apply the correction after the selection.
- **Evidence**: general and practitioner.
- **Trade-off**: Targeted changes can cost time and risk edge artefacts.
- **Does not hold when**: the target colour is also present elsewhere and cannot be separated.
- **Risk**: A hue change affects other objects with the same colour; a selection that flickers means the chosen colour is too close to other areas. Safe alternative: check with a matte or window before committing, choose a more distinct range or add a window.

## 5.7 Windows, vignettes, gradients, glow and tracking
- **Principle**: A geometric window isolates part of the frame with a soft edge; a vignette (graded, creative) darkens or desaturates the edges to guide the eye, unlike lens vignetting which is a defect; a linear gradient gives a soft transition like a graduated filter; a glow adds a halo around bright areas; a tracker keeps a window attached to a moving subject. (general)
- **Moves**: Soften window edges, put each window in its own step, and keep the effect subtle (if it is noticeable, it is too strong). For a vignette, draw a soft ellipse around the subject, invert it, lower exposure outside slightly, set the amount shot by shot. For a gradient, align the line with the horizon and set its width for softness. For a glow, use a high threshold and low intensity on its own step limited to highlights. For tracking, start from a frame where the object is clearly visible; choose position-only if it does not rotate, perspective if its angle changes; check the whole clip, correct where the track drifts, retrack after large changes to the window. An automatically generated matte can drift or flicker, so check it across several frames; too many guide strokes can confuse the detection (version-dependent: verify).
- **Evidence**: general; practitioner for matte tools.
- **Trade-off**: Windows follow a shape, not the subject outline; combine with a qualifier or a tracker when needed.
- **Does not hold when**: a fixed vignette on wide shots would remove light from important background elements.
- **Risk**: A glow over the whole image lowers contrast and softens the picture. Safe alternative: restrict it to highlights and check the waveform.

## 5.8 Colour spaces, ranges and log footage
- **Principle**: A colour space is defined by its primary colours, its white point and its transfer curve; a display also needs its own response, which the colour space does not define. A video file can use full or limited range; reading it with the wrong range makes the image grey and flat or overly contrasted. (general)
- **How it works**: Log profiles store a wide tonal range in a flat, low-contrast image, keeping detail in shadows and highlights for later grading at the cost of an image that needs correction. Each manufacturer uses its own curve.
- **Moves**: At each step know the colour space of the source, the working space and the delivery. When an export and the viewer disagree, check the range setting before changing any grade; confirm bit depth and range in the file information. Use log when the scene has high contrast and the recording has enough bit depth; read the recorded profile from the camera, and convert with the matching transform. A log image should reach the working space through one conversion step only: choose either colour management on the clip or a conversion transform on a step, not both; set the camera's real input gamma and gamut. When a gamut is rotated relative to the working space, a conversion transform is usually safer than manual correction. A conversion works only when the shot is well exposed, and a wrong recorded profile produces poor conversions; underexposed log shows noise in the shadows after conversion.
- **Evidence**: general and practitioner (community testimony; behaviour depends on software version). Exact primaries, curves and level limits are not restated; check the standard.
- **Trade-off**: A managed pipeline is robust but needs the setup to be right.
- **Does not hold when**: footage is already display-referred and graded in camera.
- **Risk**: Double conversion shifts the colours. Safe alternative: pick one path and check against a reference frame.

## 5.9 Bit depth and banding
- **Principle**: Fewer bits per channel means fewer levels, so gradients become steps and show banding, most visible in skies and large smooth areas; each correction uses up headroom, so a low-bit-depth log file breaks down faster than a higher one. (general)
- **Moves**: Read bit depth, chroma sampling and codec from the file information before grading; plan gentler pushes for 8-bit footage; use more bits per channel or dithering to reduce steps.
- **Evidence**: general. Whether 8 bit is adequate depends on the delivery and how much correction is applied.
- **Trade-off**: Higher bit depth costs storage and sometimes smoothness in editing.
- **Does not hold when**: the delivery is a small, heavily compressed social file where banding is hidden.

## 5.10 A look is consistency, not a filter
- **Principle**: A look is a consistent combination of contrast, colour, grain and mood that carries a story; it is distinct from correction, which comes first. A look is only as strong as the set and lighting that support it. (general)
- **Moves**: Correct first, then choose the look and keep it consistent across the scene. Save three or four reference frames next to the clip and compare shadows, highlights and dominant hues on the scopes; treat screenshots of films as indications of intent, since they are already compressed and graded for another display.
- **Evidence**: general.
- **Trade-off**: A rigid look can fight a scene's lighting.
- **Does not hold when**: a look cannot be forced onto a scene shot in the wrong light.

## 5.11 LUTs
- **Principle**: A 3D LUT maps input RGB colours to output colours through a three-dimensional grid of points, interpolating between them; accuracy depends on the grid size. A LUT captures a look as a fixed transformation: it does not correct exposure and does not adapt to each clip. (general)
- **Moves**: Balance the clips first, then apply the LUT on its own step so its strength can be adjusted; expect different results when clips differ in exposure or white balance. A film-emulation LUT expects a particular input colour space, so confirm it from its documentation; apply it on a final step after balancing, reduce its opacity to soften it, and check skin and highlights are not burned. A LUT also previews how an image will look on another display.
- **Evidence**: general; the LUT values were not inspected.
- **Trade-off**: A LUT is fast and consistent but blunt.
- **Does not hold when**: clips are badly balanced.
- **Risk**: Applying a LUT to unbalanced clips gives inconsistent results. Safe alternative: balance first. Applied to the wrong input space, a film-emulation LUT makes the image too contrasty or tinted.

## 5.12 Two named looks
- **Principle**: Warm skin against cool shadows and backgrounds is a common complementary-colour look that works only when set and lighting support it; a bleach-bypass look reduces saturation and latitude while increasing contrast and grain with deep blacks, and suits harsh or dramatic stories. (practitioner; general)
- **Moves**: For warm skin and cool background: balance, separate skin from background with a qualifier or window, push shadows and background toward cool and highlights and skin toward warm, and use the vectorscope to keep skin clear of green and magenta casts. For bleach bypass: reduce saturation and add contrast and grain on a dedicated step, dosing the effect with the step's opacity so faces stay alive; check the waveform and vectorscope.
- **Evidence**: practitioner for the first, general for the second; the node recipe described in the source was not verified, test it on your own footage. The historical origin of the first look is unverified and not restated.
- **Trade-off**: Strong looks narrow what scenes they fit.
- **Does not hold when**: scenes without the supporting set, light or story.
- **Risk**: Pushing too far removes intermediate colours and makes every face orange. Safe alternative: keep the key output moderate and make small moves.

## 5.13 Noise reduction
- **Principle**: Temporal noise reduction uses neighbouring frames and works best on static areas; spatial reduction works within a single frame. Thresholds trade noise against detail. Excessive spatial reduction makes the image plastic. (practitioner)
- **Moves**: Apply temporal reduction first and add a little spatial reduction for residual noise; higher thresholds remove more noise and more detail, and chroma usually tolerates higher values than luma. Compare before and after at zoom on fine detail; set values shot by shot; check skin texture at zoom.
- **Evidence**: practitioner.
- Sources disagree: noise reduction belongs either before the look or as the last step in the chain; test on the clip. Availability may depend on the software edition.
- **Trade-off**: Cleaner image versus lost texture.
- **Does not hold when**: footage is clean and shot at low gain.
- **Risk**: Over-smoothing removes texture. Safe alternative: smaller values, check skin at zoom.
