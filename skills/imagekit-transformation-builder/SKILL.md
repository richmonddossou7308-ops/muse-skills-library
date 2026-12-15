---
name: imagekit-transformation-builder
description: "Guidance for building ImageKit image/video transformation URLs with the transformation_builder DevTools MCP tool: how the tool works, how to write a good query, how to order multi-step chains, and a reference of supported parameters. Use before calling transformation_builder for resize/crop/focus, AI edits, background removal, generative fill, upscaling, effects, overlays or video transforms. Not for uploading files (use imagekit-upload)."
license: MIT
---

# ImageKit Transformation Builder

## When to use this skill / When NOT to use

Use when an ImageKit-hosted image/video needs a transformation URL: resize, crop, focus, filters, overlays, background removal/replacement, generative fill, upscale, retouch, drop shadow, variations.
Not for uploading (use `imagekit-upload`), not for generating an image from scratch (that is ImageKit DAM text-to-image, a separate feature), and not for Cloudinary URLs (use `cloudinary`).

Source: official imagekit-developer/skills `transformation-builder` (MIT), recovered as text 2026-12-11. The DevTools MCP server (https://devtools-mcp.imagekit.io/mcp) needs no sign-in; DAM/Admin MCP servers require an ImageKit account. A skill does not replace the service or its free-plan limits.

## How the tool works

`transformation_builder(query, src?, previous_errors?)` — inputs are only a natural-language query, an optional ImageKit-hosted source URL, and error text from a previous failed call. There is no capability argument: parameter names in this skill are vocabulary to put into your query, not fields you set. Internally the tool searches ImageKit docs, an LLM turns the query into validated steps, and the SDK builds the final URL. Using correct parameter names materially improves results.

Never pass the user's vague words through unchanged; rewrite into a precise query. Frame multi-step requests as one query describing steps in order: "Resize to width 800 and height 600, then crop with focus on the face".

## Query crafting examples

| User says | Good query |
|---|---|
| Make the red balls green | Apply an AI edit (`ai_edit`) with prompt: change the red balls to green |
| Clean it up, white background | Apply `ai_retouch`, then `ai_remove_background` with white background color |
| Crop around the face | Resize with `focus`=`face` to crop around the detected face |
| Text 'Hello' at the bottom | Add a text overlay with text 'Hello', positioned at the bottom (`focus`=`bottom`) |
| Fit a mobile banner | Resize to `width`=640 with `aspect_ratio`=2-1 |
| 300px wide, red border | Resize to `width`=300, then add a `border` of width 5 and color red |
| Higher resolution, blurry | Apply `ai_upscale`, then `ai_retouch` |
| Wider without stretching | Extend canvas with padded crop (`crop_mode`=`pad_extract`) and `background`=`genfill` |

## Intent to vocabulary

- Modify specific objects/regions: `ai_edit` (prompt-based)
- Replace whole background scene: `ai_change_background` (prompt-based)
- Remove background to transparent: `ai_remove_background` (external engine: `ai_remove_background_external`)
- Extend/outpaint: padded crop + `background`=`genfill` (no prompt)
- Increase resolution: `ai_upscale`; clean up: `ai_retouch`; shadow: `ai_drop_shadow` (transparent images only); remix: `ai_variation`
- Resize/crop: `width`, `height`, `aspect_ratio`, `crop`, `crop_mode`; smart crop: `focus` (`auto`, `face`, or a COCO object name) + `zoom`
- Global color swap: `color_replace` with `tolerance`
- Filters: `grayscale`, `blur`, `sharpen`, `rotation`, `border`, `radius`
- Overlays: single `overlay` concept, typed text/image/video

Key distinction: object edits = `ai_edit`; global pixel color swap = `color_replace`; new background scene = `ai_change_background`.

## Ordering multi-step chains

One query, in this order: 1) upscale/retouch, 2) AI content edits, 3) background removal/replacement, 4) resize/crop, 5) effects/overlays. Background removal goes after upscale/retouch, never before. Example: "clean up, remove background, 500x500" becomes "Apply `ai_retouch`, then `ai_remove_background`, then resize to `width`=500 and `height`=500".

If "remove background" is ambiguous, ask: real-time delivery URL (nothing stored) or remove-and-save as a new file version (media-library operation, not this tool).

## Handling failures

1. Validation error: refine the query, retry passing the error as `previous_errors`; confirm parameters via ImageKit docs search.
2. After 3 failures: check docs for supported methods and limits before retrying.
3. Unsupported: confirm via docs and offer the closest supported alternative.

## Gotchas

- Source URL must be ImageKit-hosted.
- Generative fill is `background`=`genfill` on a padded canvas, with no prompt.
- `ai_drop_shadow` needs a transparent subject first.
- Negative offsets/rotation use an `N` prefix in the final URL; the tool handles it.

## Parameter reference (summary)

Resize/crop: `width`, `height` (px, 0–1 fraction, or expression), `aspect_ratio` (e.g. `16-9`, with width or height), `crop` (`force`, `at_max`, `at_max_enlarge`, `at_least`, `maintain_ratio`, `maintain_ratio_no_enlarge`), `crop_mode` (`pad_resize`, `extract`, `pad_extract`, ...), `focus`, `zoom`, `x`, `y`, `x_center`, `y_center`, `dpr`, `background` (color, `blurred`, `dominant`, `genfill`, `gradient`).

AI transforms: `ai_remove_background`, `ai_remove_background_external`, `ai_edit`, `ai_change_background`, `ai_drop_shadow` (azimuth/elevation/strength), `ai_upscale`, `ai_retouch`, `ai_variation`.

Effects: `blur` and `sharpen` (0–100), `unsharp_mask`, `grayscale`, `contrast_stretch`, `shadow`, `gradient`, `color_replace`, `colorize`, `border`, `trim`, `rotation`, `flip` (`h`, `v`, `h_v`), `radius` (`max` for circle), `opacity` (0–100), `distort`.

Overlays: text (text, font_size, font_family, font_color, padding, alpha, typography, line_height, radius, rotation, background), image (`input` path), video (`input` path); position, timing for video, layer_mode, nested transformation list.

## Video transformations
- Trim and resize video with width/height and start/end timing in overlays.
- Extract thumbnails from a video URL with image transformation parameters.
- Keep aspect ratio explicit for vertical (9:16) and landscape (16:9) outputs.
- Test the returned URL in a browser before embedding it in a page or app.

## Worked example
- User: "make this product photo square, remove the background, add a soft shadow"
- Query: "Apply `ai_retouch`, then `ai_remove_background`, then `ai_drop_shadow`, then resize to `width`=1000 and `height`=1000"
- Verify the result URL loads, the subject is not cut off, and edges are clean.
- If the shadow looks wrong, retry once with `previous_errors` describing the failure.
