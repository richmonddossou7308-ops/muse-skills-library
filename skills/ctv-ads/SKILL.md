---
name: ctv-ads
description: Plan Connected TV and OTT streaming ad campaigns — 15-30s non-skippable pre/mid-roll, interactive and QR/URL formats, programmatic vs direct buying, sound-on 16:9 creative, completion benchmarks and QR/UTM attribution. Use when the user mentions CTV ads, connected TV, OTT advertising, streaming or TV ads, Hulu/Roku/YouTube TV ads, or QR overlay formats for TV. Not for overall paid-media mix (use a paid-ads strategy skill) or YouTube format specs (use ad-youtube).
license: MIT
---

# Paid Ads: CTV / Streaming TV

## When to use / when NOT to use
Use for ads on streaming platforms (Hulu, Roku, Peacock, YouTube TV) watched
on TV screens, including interactive and QR-code response formats. Not for
allocating budget across web, mobile and TV, and not for social placements.
Local rules: user's own creative exports 1280x720 maximum, no watermark, no
paid placement or generation without his explicit agreement and budget.

## What CTV / OTT is
CTV: smart TVs and streaming devices (Roku, Fire TV, Apple TV) serving ads.
OTT: video delivered over the internet (Hulu, Peacock, Paramount+).
Streaming surpassed broadcast + cable combined in 2025 (~45% of TV viewing).

## Why CTV
| Advantage | Detail |
|---|---|
| High completion | ~95% completion rate vs lower on mobile/desktop |
| Unskippable | most inventory is non-skippable pre-roll/mid-roll |
| Targeting | demographics, interests, location, household data |
| Underinvested | ~7% of ad spend vs ~18% of media time (2024) |

## Ad formats
| Format | Use |
|---|---|
| Pre-roll / Mid-roll | standard video, exactly 15 s or 30 s slots |
| Interactive | remote-driven engagement units, longer dwell |
| QR / URL overlay | direct response; scan with phone, track offline-to-online |
| Pause ads | static/overlay shown when viewer pauses (rolling out) |
Creative consequences: a 22 s cut is undeliverable in 15/30 s CTV slots;
brand and proposition must land without a click, so the QR code, short URL
or "search [brand]" line carries the response. Keep the QR large, high
contrast, inside title-safe margins, and on screen long enough to scan
(several seconds, ideally from mid-spot to end card). Test scannability
from across a room on a real TV frame, not only on a phone preview.

## Platforms and buying
Programmatic via DSPs (The Trade Desk etc.) for audience-based buying;
direct deals with Hulu, Roku, YouTube TV, Peacock; Google YouTube on TV via
Video campaigns. CTV is primarily brand/reach measurement, not last-click.

## Metrics
Completion rate (CTV typically 95%+), household reach and frequency (cap
below ~7), CPM, attribution via QR scans and URL visits, brand lift.
Floodlight-style conversion measurement may not work on CTV devices; plan
QR/UTM and lift measurement instead of expecting click attribution.

## Creative rules
Horizontal 16:9 for the TV screen. Sound on: design for audio first, large
legible text for viewing distance, simple visuals, clear brand early and a
single CTA. Loudness for CTV delivery is stricter than social (around
-24 LKFS where broadcast-style specs apply) — confirm the platform spec and
make a separate audio pass rather than reusing the social master.

## UTM for CTV
Use utm_medium=video or ctv with utm_source per platform (hulu, roku) on the
QR/URL destination. One QR per platform/placement so scans attribute cleanly;
never reuse a social campaign QR on TV.

## Pre-launch checklist
- Creative 16:9, sound-on, exact 15 s or 30 s duration
- Targeting defined (demo, interests, geo), frequency cap set
- Attribution plan: QR per placement, short URL, brand lift
- QR tested scannable at TV distance, held long enough on screen
- Budget aligned with CPM expectations, no spend without user agreement
Source: kostja94/marketing-skills (MIT), text recovery Dec 2026.
