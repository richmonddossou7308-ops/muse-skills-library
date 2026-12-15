---
name: xs-content-plan
description: Builds a weekly multi-platform content calendar sized to the hours the team actually has, with one anchor piece, cheap pieces and repurposed shorts, per-platform cadence defaults, placeholder posting times in the account's timezone, and an overload flag when the plan needs more hours than available. Use when the user says "plan my week", "content calendar", "posting schedule", "what should we post this week", "I only have 5 hours", "repurpose this video", or in Vietnamese "lên lịch đăng tuần này", "kế hoạch nội dung", "lịch đăng bài", "mình chỉ có vài giờ", "tái sử dụng video".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-content-plan

A plan that needs 20 hours from a team that has 6 is not a plan. This skill starts from the hours the
team really has, builds the week around ONE anchor piece (the expensive thing), adds cheap pieces and
shorts cut from the anchor, costs each piece in hours, and says OVERLOAD (with what to drop) when it does
not fit. Cadences, costs and times are defaults to adjust; the tool never schedules or posts anything.

## Tools

```bash
python3 scripts/plan.py --hours 8 --platforms youtube,tiktok,instagram --brand xone-global
python3 scripts/plan.py --hours 5 --platforms tiktok,facebook,youtube_shorts --brand xone-media \
    --assets "Cover Midnight Rain:2,Behind the song:1" --week-start 2026-12-07
python3 scripts/plan.py --input request.json --json
```

Flags: `--hours` (per week), `--platforms` (youtube, youtube_shorts, tiktok, instagram, facebook, x,
threads, linkedin), `--brand` (xone-media default tz Asia/Ho_Chi_Minh, xone-global America/New_York),
`--assets "Name:hours_left,..."` (work already in progress), `--week-start` (a Monday), `--tz`, `--json`.
Platform limits referenced for copy come from `../xs-platform-specs/platforms.json`, never from this file.

## Before you write

1. Read the voice profile; if none, ask for three real posts and write it. English for `xone-global`, Vietnamese for `xone-media`.
2. Ask the one question that sizes everything: **how many hours per week, really** (and who). Do not guess.
3. Ask what is already in progress (assets) and which platforms the team can actually keep up. Fewer platforms done well beat eight half-done.
4. Never invent analytics. Posting times are placeholders until the account's own best hours are known.

## Workflow

1. Collect: hours, platforms, assets in progress, brand. Default platforms: XONE GLOBAL youtube + tiktok + instagram; XONE MEDIA tiktok + facebook + youtube.
2. Run `plan.py`. Read the flags first: if it says OVERLOAD, show the trimmed plan and the dropped list; do not hide the drop.
3. Check the anchor: one idea the whole week is built on (a cover, a behind-the-song story, a licensing explainer). With under 10 hours the anchor becomes a short mini-anchor.
4. Fill the repurposed pieces from the anchor (one moment, one point each) and write cheap pieces from the idea bank; hand writing to `xs-hooks`, `xs-short-video`, `xs-caption`.
5. Replace the placeholder times: ask for each account's best hours from its own analytics (YouTube Studio audience tab, TikTok Analytics, Instagram Insights). Until then say "placeholder".
6. Run `xs-music-rights` on any piece with a cover, library track or AI visuals before it is written.
7. Revisit after the week: what took longer than costed? Update the hours, not the story.

## Output format

```
Week of <date> - <brand> - <timezone>   Hours: <available> | planned: <n>
OVERLOAD: <message, only when true>

| Day | Time (placeholder) | Platform | Format | Piece | Hours | Written by |
| ... |

Dropped to fit: <list>   (add back when hours allow)
Anchor idea: <one sentence>
Replace the times with: <the account's own best hours>
```

End with the copy-ready block (the table) and the gate line.

## Pitfalls

- Planning for the hours you wish you had. Use the real number, then trim.
- Eight platforms at 2 hours each. Cut platforms before cutting quality.
- Treating cadences as rules. They are defaults; a consistent smaller rhythm beats a skipped big one.
- Believing the placeholder times. They are not research; replace them with the account's analytics.
- Forgetting the rights gate: covers, popular tracks and AI visuals need `xs-music-rights` before the piece is made.
- Repurposing without re-cutting: a 16:9 clip pasted into a 9:16 slot is not a repurposed short.

## The gate

Nothing here posts or schedules. A human publishes each piece. End every answer with the copy-ready
calendar and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?** (Vietnamese line when the user writes in Vietnamese)
