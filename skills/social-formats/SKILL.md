---
name: social-formats
description: Authoritative ad and content format specifications for Meta/Facebook, Instagram, TikTok, LinkedIn, and YouTube, plus a workflow for adapting one master creative into every placement a media plan requires. Use when the user wants to adapt for social, resize for all platforms, or asks about social media formats, TikTok ad specs, YouTube ad dimensions, safe zones, aspect ratios, file size or video length limits. Covers formats and adaptation, not ideation or copywriting.
license: MIT (c) GEKKOS Tech
---

# Social Formats — Spec Reference & Adaptation Workflow

## When to use / when NOT to use
Use to adapt one master creative into every placement a media plan requires,
without UI overlap, bad crops, or spec rejections. Specs verified July 2026 —
always spot-check platform docs before final export.
Not for ideation (ad-concepts) or copywriting (ad-copy).

Local production rules: the user's own exports stay at 720p maximum
(720x1280 vertical, 1280x720 horizontal) unless he explicitly asks otherwise,
with no watermark and no paid generation without his agreement. Platform
tables below list recommended upload sizes; downscale the master to 720p for
delivery when producing for the user.

## Reference files (verified spec tables)
| File | Covers |
|---|---|
| `references/meta-instagram.md` | Facebook Feed, Stories, Reels, Right Column, Marketplace, Carousel; Instagram Feed, Stories, Reels, Explore, Carousel |
| `references/tiktok.md` | In-Feed, TopView, Spark Ads, image/carousel |
| `references/youtube.md` | Shorts, skippable/non-skippable in-stream, bumper, thumbnails, banner |

Load only the reference file(s) for the platforms actually in the media plan.
LinkedIn specs were in the upstream skill; check current LinkedIn docs live.

## Adaptation workflow
### Step 1 — Establish the master creative
- Video-led campaign: master 9:16 (Stories, Reels, TikTok, Shorts natively;
  center-crop to 4:5 / 1:1 / 16:9).
- Static/feed-led campaign: master 4:5; extend background to reach 9:16,
  never stretch.
Master rules: build at final size or larger (never upscale), keep subject and
core message inside a center 1:1 zone so every derived crop keeps the story,
keep logo/CTA on separate layers so they can move per placement.

### Step 2 — Derive the format matrix from the media plan
For each platform+placement, read the matching reference and list ratio, px,
max file size, max duration, safe zone. Output is a checklist table, one row
per required export. Do not export formats the plan does not buy.
Minimum typical matrix from one master pair (4:5 + 9:16):
| Ratio | Serves |
|---|---|
| 9:16 | FB/IG Stories & Reels, TikTok, YouTube Shorts |
| 4:5 | FB/IG Feed |
| 1:1 | Carousels, Marketplace, Right Column, LinkedIn |
| 16:9 | YouTube in-stream, LinkedIn video |

### Step 3 — Apply safe-zone rules per placement
1. Nothing critical in the top ~14% or bottom ~20-35% of any 9:16 asset.
2. On TikTok, additionally keep the right edge clear (like/comment/share rail).
3. Subtitles sit in the vertical center band, never in the bottom caption zone.
4. Logos top-center or center, never bottom corners on vertical formats.
5. Design 9:16 knowing IG grid previews crop to 3:4; keep faces/claims inside.

### Step 4 — Apply text-density rules per platform
- Meta/IG: 20% text rule retired, text-heavy stills underperform; headline
  on-image 7 words or fewer; design sound-off, captions burned in.
- TikTok: native look wins, minimal overlay text, hook in first 2 s, caption
  100 chars or fewer (only ~40-50 show before "See more").
- LinkedIn: more copy tolerated; intro text 150 chars or fewer before
  truncation, headline 70 chars or fewer.
- YouTube: thumbnails 3-4 words or fewer; in-stream brand + message inside
  the first 5 s (skip button appears at 5 s on skippable).

### Step 5 — Export naming
`{campaign}-{platform}-{placement}-{WxH}.{ext}`
Examples: `spring26-meta-reels-720x1280.mp4`,
`spring26-youtube-bumper-1280x720.mp4`. Lowercase, hyphens only, no spaces;
append `-cardNN` for carousel cards and `-vNN` for variants.

### Step 6 — Pre-handoff checklist
- Every media-plan placement has exactly one matching export.
- Each file at or under platform max size; videos within duration limits.
- Safe zones verified against the reference tables with an overlay template.
- No upscaled/soft assets; H.264 MP4 unless the spec says otherwise.
- Captions burned in and inside the safe band.
- Naming convention applied; carousel card order encoded in filename.
- At least one spec per platform spot-checked against current official docs.
- Thumbnails/poster frames set for every video placement that supports them.

## Boundaries
Ideation and copywriting belong to neighbouring skills; this skill owns
dimensions, crops, safe zones, limits, export naming and adaptation.
Source: Gekkos-tech/agency-os (MIT), text recovery Dec 2026.
