---
name: video-cover-designer
description: Use when creating 9:16 covers/thumbnails for Shorts/TikTok/Reels that must never block the face: expression frame, face safe-zone anchor, two-tier typography. Not for 16:9 YouTube thumbnails.
---
# Video Cover Designer
Source: LuckyAnggara/lucky-me-clipper .agents/skills/video-cover-designer (text-only recovery).
Original used Gemini spatial analysis + MCP; same decisions by inspecting frames + headless Chrome.
Free tier: original frame as-is. Paid AI enhancement only with explicit agreement.
## When to use / When NOT to use
- Use: cover for finished vertical clip or supplied keyframe.
- Not: 16:9 YouTube thumbnails; text-quote posters without video frame.
## Core directives
1. Expression-driven frame: mouth open, wide eyes, laugh, astonishment.
2. Face safe-zone: text NEVER over face/eyes/mouth.
3. Anchor text chest/torso Y 0.58-0.65, or upper Y 0.10-0.20 if subject low.
4. Tier 1 punch word: 1-2 words, yellow #FFE600, brush font, -3 degrees, heavy stroke/shadow.
5. Tier 2 support: 2-4 words, white ultra-bold sans, thick black stroke.
6. Scale strokes to canvas (15/12px at 1080 wide, ~10/8px at 720).
7. Extract frame from RAW clip before reframe/caption burn-in.
## Procedure
1. Sample expressive candidate frames; score expression/sharpness.
2. Locate face box normalized; choose safe anchor Y.
3. Draft 3 titles as punch word + support text.
4. User checkpoint: frame, safe position, 3 titles + custom option.
5. Render HTML/CSS full-bleed frame + two-tier text, headless Chrome JPG/PNG.
6. Verify file sane, text clear of face/UI, readable at ~130px grid width.
7. Deliver cover + chosen title note; keep clean frame for re-renders.
## Cover safe zones
- Face/words inside centre band surviving grid/feed crops.
- Avoid bottom ~20% caption/buttons and right icon rail.
- Grid test: topic clear under a second at ~130px or simplify.
## Delivery variants
- Main cover + centre 3:4 grid-preview crop proof.
- Note punch/support text, anchor Y, source timestamp beside cover.
- Designed file even when platform allows frame choice.
## French text care
- Test accented glyphs in brush/sans fonts before final render.
- Prices/phone numbers exactly as confirmed; never invent a discount.
## Colour discipline
- Yellow punch + white support default; brand may replace yellow.
- Never replace stroke/shadow separation.
- Grayscale check: hierarchy survives without colour.
## Pitfalls
- Text over eyes/mouth: move anchor, never shrink face.
- Frame from captioned export may show partial caption.
- Over ~6 words total reads as clutter at grid size.

## A/B variants
- One axis per set: punch word, frame expression, anchor position.
- Grid proof per variant at same small size.
- Log chosen variant and reason for series learning.
## Series consistency
- Lock tier fonts/colours/anchor logic across episodes.
- Episode badge fixed position when used.

## Export
- JPG/PNG at delivery size, sRGB.
- File named with punch word slug.
- Clean frame archived beside cover.
