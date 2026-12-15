# Chapter 6: Motion-Graphics Craft and Asset Preparation

## Purpose
SKILL.md sections 6 and 6b give the premium-motion formula and the avatar system. This chapter adds the division of labour between editor and motion tool, how to prepare artwork, the classic animation principles that make motion feel natural, and construction patterns for organic shapes, vehicles, paths, cursors and depth. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general. Software behaviours are version-dependent: verify in your version. Delivery of transparent video is in chapter 4.

## 6.1 Split the job: the cut in an editor, the graphic in a motion tool
- **Principle**: Motion-graphics software covers what editors handle poorly: animated titles, logo animations, graphics over footage, compositing and retouching. The cut itself belongs in an editor. (general)
- **Moves**: Cut the footage in an editor first, then build animated titles and overlays in the motion tool. Use the motion tool when the deliverable is a moving graphic rather than a sequence of cuts.
- **Evidence**: general; feature sets change between versions.
- **Trade-off**: Round trips between tools add overhead.
- **Does not hold when**: a simple lower third is enough inside the editor.

## 6.2 Prepare vector artwork so each part can move
- **Principle**: Prepare artwork before import so that each moving part can be animated separately. (platform-statement for the preparation guidance)
- **Moves**: Use RGB colour for screen output; put each element that moves together in one group; place each group on its own layer; give layers clear names; save under a new file name. Import as a composition that keeps layer sizes so each layer fits its artwork; a flat import gives one merged layer. SVG import loses layer names, so for complex logos use the native vector source. Choose the import mode by how much you need to edit: separate layers sized to their visible content allow animation, groups become sub-compositions. After changing the design file, re-import and compare with an export from the design tool, since effects such as gradients or vignettes may render differently.
- **Evidence**: platform-statement and practitioner. One forum report says repeated identical layer styles can be lost on import, with a suggested workaround of rasterising them in the design tool (unverified).
- **Trade-off**: Preparation takes time at the design end.
- **Does not hold when**: the artwork is only placed and scaled; a flat import suffices.

## 6.3 Vector versus shape layers
- **Principle**: Keeping vector artwork as it is or converting it to editable shapes is a trade-off between sharpness, editability and effects. (practitioner)
- **Moves**: Keep the artwork as a vector source with continuous rasterisation when it is only placed and scaled, so it stays sharp. Convert to shape layers only when you need to animate paths, use shape animators or use a path as a motion path. Converted layers hide the original.
- **Evidence**: practitioner; forum advice says conversion is rarely needed.
- **Trade-off**: Converted shapes are editable but lose raster-dependent effects.
- **Does not hold when**: the effect depends on raster content; keep it raster.

## 6.4 Keyframes and the anchor point
- **Principle**: A keyframe fixes a property's value at a chosen moment and the software interpolates between keyframes. Scale and rotation happen around the anchor point, so set it at the centre of the element before placing keyframes. (general; practitioner)
- **Moves**: Move to the first moment, enable animation for the property, set its start value; move forward, change the value, and a second keyframe appears. Check that animation is enabled before editing, otherwise the change only alters the static value. Centre the anchor on the content.
- **Evidence**: general; mechanics belong to the software.
- **Trade-off**: A shifted anchor is sometimes the effect you want (a door hinge).
- **Does not hold when**: you are using parenting or a null where the pivot belongs elsewhere.
- **Risk**: Switching off animation for a property deletes its keyframes. Safe alternative: note or duplicate them first.

## 6.5 Test small before building the sequence
- **Principle**: Validate a motion idea on one element before building the full sequence. (practitioner)
- **Moves**: Animate one element with a short motion (for example a scale from zero plus a small rotation over a short span of frames) and play it back. If preview is slow, limit it to the work area. Expand only once the test reads well.
- **Evidence**: practitioner; any frame count is an example, not a standard.
- **Trade-off**: A good test can still fail in context.
- **Does not hold when**: the motion is a one-off trivial fade.

## 6.6 Classic animation principles
- **Principle**: Principles from traditional animation carry over to motion graphics and make movement feel natural rather than mechanical. (general)
- **Moves**: Slow-in and slow-out (easing at start and end) instead of constant speed; anticipation (a small preparatory move); follow-through (light parts keep moving briefly after the body stops); curved arcs for natural paths; a secondary action that does not distract; measured exaggeration. A small overshoot followed by a settle gives a scale-based entrance a springy feel: scale past the final size at a middle keyframe, return to final with smooth easing, and compare with and without; tune it to the brand's tone.
- **Evidence**: general; the percentage used in the source is a common example. Apply in moderation.
- **Trade-off**: More character costs clarity at small sizes.
- **Does not hold when**: the brand tone is sober and static.

## 6.7 One protagonist, staggered support
- **Principle**: In a sequence, one element carries the motion and the others support it; viewers follow the element that moves most, so secondary elements finish before or together with the main one, never after. (practitioner)
- **Moves**: Choose one protagonist. A staggered start, with elements beginning a few frames apart, makes a group move as a wave rather than in unison: offset the layers by a short, consistent interval, then shorten the gaps to tighten the wave, and vary duration and delay slightly so it does not look mechanical. Check layer order where elements overlap.
- **Evidence**: practitioner; the exact offset depends on frame rate and taste, no verified figure exists.
- **Trade-off**: Long waves feel elegant but slow the message.
- **Does not hold when**: a single element is on screen.

## 6.8 Improve by removing
- **Principle**: Improve an animation mainly by removing, not adding. (general)
- **Moves**: Watch at full speed and note where attention drops; vary the easing across keyframes; add anticipation or follow-through only where needed; delete any element with no purpose; add depth with a background move only in moderation; use motion blur on fast movement.
- **Evidence**: general.
- **Trade-off**: Removing can leave a piece feeling thin; check it against the brief.
- **Does not hold when**: the brief asks for density by design.

## 6.9 Organic shapes and vehicles
- **Principle**: An organic shape made of several parts grows more naturally when each part has its own layer pivoted at its base; a vehicle built from vector parts needs separated parts, pivots at the rotation axes and weight-based timing. (practitioner)
- **Moves**: Organic: each part on its own layer with the anchor at its base; scale from zero with a slight overshoot and easing; a small rotation on entry for direction; minimal anticipation and a small follow-through sway; start with the main part and repeat on the others varying timing. Vehicle: import as a layered composition, separate body, wheels and shadow; anchor each wheel at its hub so it turns in place; identify the front by a clear cue such as headlights to set direction; a heavy object accelerates and brakes gradually, not linearly; a small vertical bob of the body is a secondary action; animate the shadow so the object stays on the ground; add motion blur at high speed.
- **Evidence**: practitioner; common techniques, adjust to the subject.
- **Trade-off**: Many layers cost setup time.
- **Does not hold when**: a flat, graphic style makes a single moving shape correct.

## 6.10 Motion along a path
- **Principle**: An object can follow a drawn path and face its direction of travel through automatic orientation, but the orientation can jump when the object stops. (practitioner)
- **Moves**: Draw the path and copy it to the position of the moving layer; adjust rotation so the object faces forward; refine the timing with easing. If orientation flips when the object pauses, a helper layer that follows the path can carry the orientation, with the object parented to it.
- **Evidence**: practitioner; the workarounds come from single users, verify on your version.
- **Trade-off**: Helper layers add complexity to the timeline.
- **Does not hold when**: the object never pauses or changes direction abruptly.

## 6.11 Cursor, click and interface metaphors
- **Principle**: A cursor that moves and clicks suggests interaction, so use it only when the brand relates to digital products or interfaces. (general)
- **Moves**: Animate the cursor along a drawn path, easing in at the start, faster in the middle and a soft stop on the target. Give the click a small scale on the cursor and a reaction on the clicked element.
- **Evidence**: general; based on taste, test with the client.
- **Trade-off**: A cursor makes the action legible but can feel generic.
- **Does not hold when**: the brand is craft or physical; a cursor may feel out of place.

## 6.12 Sound reinforces motion at the point of change
- **Principle**: Sound effects reinforce motion when their strongest moment is aligned with the frame where the movement ends or changes direction. (practitioner)
- **Moves**: Choose sound types that match the style and length of the graphic (whooshes, pops, impacts, bass drops), often layering several. Place markers on the timeline to fix sync points between audio and image; pan a sound when the element crosses the screen. Effects usually sit slightly lower in the mix than the main cues; uncompressed sources are preferred.
- **Evidence**: practitioner; sources include a sound-effects vendor and a video publication, so treat as opinion.
- **Trade-off**: Layered sound can muddy the voice; keep it under dialogue (see SKILL.md section 7).
- **Does not hold when**: the piece is delivered muted by design.

## 6.13 Fake depth: parallax and its limits
- **Principle**: Flat artwork can look three-dimensional when it is split into planes at different depths and viewed with a moving camera: nearer planes shift more than farther ones. A flat plane turned far from its face shows no thickness and looks fake. (practitioner; general)
- **Moves**: Separate the subject into planes (ground, hill, sky), place them at different depths and move the camera. A wider depth spread gives a stronger effect; without separable elements there is no true parallax. Keep rotation of flat layers moderate; for real thickness and depth, model the object in a 3D program.
- **Evidence**: practitioner; lens and camera-wiggle details come from one tutorial, test on your material.
- **Trade-off**: More planes mean more preparation.
- **Does not hold when**: the artwork cannot be separated.
- **Risk**: Extreme rotations of flat planes expose their lack of thickness. Safe alternative: moderate movement, or model thickness in a 3D tool.
