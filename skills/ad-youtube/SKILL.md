---
name: ad-youtube
description: YouTube ad production spec — skippable and non-skippable in-stream, bumper, in-feed, Masthead, Shorts, Demand Gen, CTV/QR and Pause Ads slots, durations, ratios, CTA limits and the first-5-seconds rule. Use when writing a YouTube ad brief, pre-roll or bumper script, or choosing a YouTube ad format. Not for audience targeting or Google Ads campaign setup (use ads-youtube).
license: Apache-2.0
---

# YouTube Ads Production Spec

## When to use / when NOT to use
Use to define exactly what to produce for a YouTube ad: formats, durations,
slots (headline, description, companion banner, CTA overlay) and ratios.
Not for targeting, conversion linkage or campaign objectives.
Local rules: user's own exports 720p maximum, no watermark, no paid
generation without agreement; platform sizes below are upload recommendations.

Most decisions live in the first 5 seconds: the skip-decision window for
skippable formats and the entire ad for bumpers. Naming 2024-2026: TrueView
became Skippable In-Stream, Discovery became In-Feed, Video Action Campaigns
were sunset into Demand Gen (primary action/conversion video buying type).

## Formats
| Format | Duration | Skippable | Where |
|---|---|---|---|
| Skippable In-Stream | sweet spot 15-60 s | after 5 s | pre/mid/post-roll |
| Non-Skippable In-Stream | up to 15 s; 16-30 s on TV | no | pre/mid/post-roll |
| Bumper | 6 s max | no | pre/mid/post-roll |
| In-Feed | any | click-to-watch | search, watch-next, home |
| Masthead | up to 30 s autoplay muted | n/a | homepage, reservation |
| Shorts Ad | 60 s plays in feed, 9:16 | swipe anytime | Shorts feed |
| Demand Gen | multi-format | mixed | In-Stream, In-Feed, Shorts, Discover, Gmail |
| CTV / TV screens | standard 16:9 | n/a | TV: no CTA overlay or companion; use QR code or "search [brand]" |
| Pause Ads (CTV 2025-2026) | static 16:9 | n/a | shown on pause, CTA overlay |
| Outstream | up to 60 s | n/a | Google Video Partners |

## Slots
Skippable: headline 15 chars, description 2 lines x 35 chars, companion
banner 300x60 (desktop), CTA overlay 10 chars, final URL.
Non-skippable: same slots, forced full watch, higher CPM, region-restricted.
Bumper: video 6 s hard cap, one beat one message, companion 300x60.
In-Feed: thumbnail 1280x720 (hero of the click), headline 100 chars,
description 2 x 35 chars, video any duration.
Masthead: headline 25 chars, description 2 x 35, CTA 10 chars.
Shorts: 9:16, 60 s or less (sweet spot 15-30 s), CTA enum button at bottom,
no native caption field — burn captions in.

## Asset specs
In-stream/bumper/Masthead 16:9; vertical 9:16 also accepted and improves
Shorts placement; square 1:1 fallback; Shorts 9:16 mandatory. Video must be
uploaded to YouTube first, public or unlisted. Audio required, sound-on
assumed for in-stream. CTA overlay text 10 chars max: punchy verbs
(Shop Now, Learn More, Sign Up, Book Now, Watch Now...).

## First-5-seconds rule (skippable)
Brand reveal by second 1. Hook line seconds 0-3 naming audience or problem.
Pay-off promise by second 4. Value beat by second 7 even for skippers.
Full pitch seconds 10-30. CTA at seconds 25-30 even for longer ads.
Charging note: CPV charges at 30 s watched or on interaction.

## Bumper: one beat only
Open with the visual punchline, one spoken line max, brand visible by
second 2, end on product/logo plus single-verb CTA.

## In-Feed thumbnail rules
Should not look like a typical ad; high contrast, expressive face or sharp
product; text on thumbnail 4 words or fewer; match watch context.

## Policy constraints
No disturbing content or jump scares; no misleading thumbnails; no repeated
uploads; embedded sponsorships disclosed; restricted categories need region
certification; music/trademark Content ID blocks ads; Made for Kids disables
personalised ads, CTA overlays and remarketing; realistic AI/synthetic
content must be disclosed at upload, Google Ads AI label from July 2026;
no cloned voices or likenesses without consent; Shorts hook at frame 1.

## Output format
Format, landing URL, video spec (duration, ratio, audio, captions), scene
plan table (time, beat, visual, spoken/VO, on-screen text), companion text
within char limits, variant set, pre-submit checklist: uploaded public/
unlisted, duration respected, hook by 3 s, brand by 1 s, promise before 5 s,
captions/SRT, CTA overlay 10 chars or fewer, no licensing or restricted
vertical issues, sound-on intentional.
Source: Muvon/octomind-tap (Apache-2.0), text recovery Dec 2026.
