# Chapter 2: Exposure, Focus and Capture

## Purpose
How light becomes a recorded image: the linked controls of exposure, depth of field, sensor size, phone processing and the capture habits that prevent errors automation does not. Evidence labels: **general**, **practitioner**, **platform-statement**, **vendor-benchmark**.

## 2.1 Sensor size and what combining frames can and cannot do
- **Principle**: A small sensor gathers much less light than a large one; combining several frames recovers part of the gap, but a larger sensor still gathers more light per shot.
- **How it works**: Phone cameras merge exposures and apply processing before saving, so brightness and rendering vary from shot to shot. Combined frames add real light; simulated shallow depth of field is an effect, not optics.
- **Moves**: Plan light and stability first, not the phone model. Decide by subject: a phone is enough for social, e-commerce and portraits when light and stability are controlled; a camera is still better for sport, telephoto and extreme low light.
- **Evidence**: vendor-benchmark (a vendor lab estimated a gap of roughly 4.5 stops between a phone and a full-frame camera, about 1.3 from the sensor and about 3 from processing; dated orientation only).
- **Trade-off**: Automatic processing gives clean files with less effort but removes control; expect brightness to vary and compare all frames before assembling.
- **Does not hold when**: the phone model is very new or very old; results vary across models.

## 2.2 The exposure triangle
- **Principle**: Aperture, shutter speed and ISO are three linked controls, and each stop doubles or halves the light.
- **How it works**: Opening the aperture by some stops lets you shorten the shutter by the same number of stops with the same exposure. A small aperture needs more light or a slower shutter.
- **Moves**: Keep the equation balanced when one control changes. Where a small aperture is needed, answer with a tripod and more light, not a higher ISO by reflex. Test any starting aperture with a shot; starting values are guidelines.
- **Evidence**: general.
- **Trade-off**: Aperture trades depth of field; shutter trades motion blur; ISO trades noise.
- **Does not hold when**: the camera is in an automatic mode that rebalances for you; the principle then describes what it is doing.

## 2.3 Depth of field and diffraction
- **Principle**: Depth of field depends on aperture, subject distance, focal length and sensor size, and shrinks quickly at close range.
- **How it works**: An approximation is DoF = 2 u^2 N c / f^2, where u is subject distance, N the f-number, c the circle of confusion and f the focal length. Depth grows with the square of distance, so close-ups have very little. Closing the aperture to gain depth adds diffraction, which softens the image, most visibly in close-ups. At the same framing a smaller sensor gives more depth of field.
- **Moves**: For a static subject, take several shots at different focus distances and merge them rather than stopping down to the smallest aperture; this lets you work near the lens's sharpest aperture. Check sharpness at 100 percent. Confirm the formula with a test shot.
- **Evidence**: general.
- **Trade-off**: Focus stacking needs more shots and a fixed setup; stopping down is quick but soft.
- **Does not hold when**: the subject or camera moves between shots; stacking then creates artefacts.
- **Risk**: Stopping down to the smallest aperture to get depth softens the image. Safe alternative: a moderate aperture plus several focused shots.

## 2.4 Focus, exposure and locking
- **Principle**: Set focus and exposure on the subject, lock them, then shoot; adjust exposure compensation until the most important highlights (a face, a product) are right.
- **How it works**: Automatic metering averages the scene; a bright window or dark background pulls exposure away from the subject. When autofocus struggles, aim at a high-contrast edge or a light source; total darkness defeats it.
- **Moves**: Tap to focus and expose, hold to lock, shoot, then unlock. For a series, lock exposure, focus and white balance on the product or background before shooting, and avoid flash and zoom.
- **Evidence**: general.
- **Trade-off**: Locked values do not follow changing light; recheck when the light moves.
- **Does not hold when**: Sources disagree on whether exposure can be locked separately from focus on recent phones; one user report says the lock applies to both together. Verify on your own device.

## 2.5 Brighten at capture, darken in editing
- **Principle**: If a scene must be brighter, correct exposure before shooting; if it must be darker, do it afterwards, because darkening at capture adds more noise.
- **How it works**: Light that was not recorded cannot be recovered cleanly, while recorded light can always be reduced.
- **Moves**: Raise exposure at the source; prefer protecting highlights and lifting shadows later in raw.
- **Evidence**: platform-statement (one platform's night-photography guidance; principle is general but device-dependent).
- **Trade-off**: Over-bright capture can clip highlights that are lost for good.
- **Does not hold when**: the scene contains bright light sources whose clipping is unacceptable; then expose for highlights.

## 2.6 Stability, zoom and night capture
- **Principle**: Remove shake with a timer or a support, do not zoom digitally at capture, and treat night modes as frame merging that still needs a steady phone and some light.
- **How it works**: Digital zoom crops the sensor at capture; framing wide and cropping later keeps more options. Night modes merge many handheld frames to reduce noise.
- **Moves**: Use the timer or a remote trigger; a small tripod keeps framing constant. Frame wide and crop afterwards, and shoot in the highest-quality capture mode when heavy editing is expected. For night shots, steady the phone on a wall or table, include a light source, prefer soft light, and keep very strong lights out of frame.
- **Evidence**: practitioner (stability and zoom); platform-statement (night modes; figures come from an older phone model and others behave differently).
- **Trade-off**: Cropping lowers the final pixel count, so the advice is about how the crop is made, not about avoiding crops.
- **Does not hold when**: the subject moves; a timer and a tripod cannot freeze it.

## 2.7 Capture formats
- **Principle**: Check the capture format and its compatibility before shooting; efficient formats save space but are not accepted everywhere, and raw keeps far more tonal levels than an 8-bit JPEG.
- **How it works**: An efficient format takes roughly half the space of JPEG at similar quality, but support varies across systems, software and services, and some services convert or reject it. Raw data lets white balance and tone be rebalanced after capture (see 5.1, 8.5).
- **Moves**: For publication, export to JPEG and keep the original for the archive. Turn on a framing grid. Use the raw format where the phone app allows it, and know that raw capture exists only on some models.
- **Evidence**: general.
- **Trade-off**: Raw files are larger and need dedicated software to develop.
- **Does not hold when**: format support has changed; re-check it for each platform you deliver to.

## 2.8 A fixed shooting routine
- **Principle**: A fixed routine prevents the errors automation does not catch.
- **Moves**: Clean the lens; check format and grid; tap and lock on the subject; shoot several frames; watch for a dirty lens, the wrong subject and a flash that flattens faces. Check every shot, because phones still misjudge subject and tone unpredictably.
- **Evidence**: general (a vendor test study notes the unpredictable misjudgement).
- **Trade-off**: A routine adds seconds per frame.
- **Does not hold when**: moments that cannot be repeated; shoot first, refine after.

## 2.9 Simulated blur and portrait mode
- **Principle**: Portrait mode blurs by estimated depth, so its edges must be checked, and its blur shapes can differ from optical blur.
- **How it works**: The phone estimates depth and blurs more with distance; segmentation can miss parts such as ears or loose hair.
- **Moves**: Inspect hair and contours at 100 percent before delivery; retake or retouch if needed. In post, blur follows the direction of movement: blur the background along the line of a pan, or blur a fast subject against a still background; build blur on a duplicate with a mask and choose parameters by eye.
- **Evidence**: vendor-benchmark (vendor comparison; results vary across models) and general.
- **Trade-off**: Convenient shallow depth of field against edge errors.
- **Does not hold when**: a real lens and sensor give the depth optically.
- **Risk**: Trusting automatic edges without a check. Safe alternative: inspect at full size and correct before delivery.

## Checklist
1. Is the exposure triangle balanced for the motion and depth you need?
2. Focus and exposure locked on the subject; highlights checked.
3. Framed wide; no digital zoom; support or timer used.
4. Capture format compatible with the destination; original kept.
5. Edges of any simulated blur inspected at full size.
