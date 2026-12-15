---
name: xs-music-release
description: Plans the rollout of one song or cover across platforms on a T-14 to T+14 timeline (teaser snippet, pre-save and link page, Shorts, Reels and TikTok sound seeding, lyric video, behind-the-song, creator seeding, covers that funnel listeners to originals for XONE GLOBAL, Vietnamese local push for XONE MEDIA), naming each item's platform, format and which skill writes it. Use when the user says "release plan", "launch this song", "rollout for the cover", "how do I promote this track", "cover channel funnel to originals", "song launch calendar", or in Vietnamese "kế hoạch phát hành bài hát", "lên kế hoạch ra bài", "quảng bá bài mới", "cover dẫn về bài gốc", "ra mắt bài hát".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-music-release

A release is two weeks of small, planned moves, not one upload. This skill outputs a T-14 to T+14
timeline for a song or cover: teaser, link page, sound seeding, lyric video, behind-the-song, creator
seeding, reply window, a read-the-numbers day. For XONE GLOBAL covers it plans the cover as a doorway that
moves listeners to an original (end screen, pinned comment, playlist, Shorts to long, community poll).
For XONE MEDIA it adds a Vietnamese local push. Every item names its platform, format and the skill
that writes it. It plans; it does not post, send, schedule, or promise results.

## Tools

```bash
python3 scripts/release.py --title "Midnight Rain" --type cover --brand xone-global \
    --original "Paper Lanterns" --release-date 2026-12-18
python3 scripts/release.py --title "Mưa Đêm" --type original --brand xone-media --release-date 2026-12-20 --json
python3 scripts/release.py --title "Neon" --type original --brand xone-global --platforms youtube,tiktok --ai-visuals
```

Flags: `--title`, `--type original|cover`, `--brand xone-global|xone-media`, `--platforms` (default by
brand), `--original` (cover only: the original it should funnel to), `--release-date` (T0), `--ai-visuals`
(adds the disclosure reminder), `--json`. Platform limits for the copy come from
`../xs-platform-specs/platforms.json`. Cover funnel details: `references/cover-channel-playbook.md`.

## Before you write

1. Read the voice profile; English for `xone-global`, Vietnamese for `xone-media`. No profile: ask for three real posts and write one.
2. Ask: the song title, original or cover, release date, which platforms the team can really keep up, whether visuals are AI-made, and for covers which original is the bridge (or help choose from the catalogue by mood and tempo).
3. Never invent a number (streams, followers, expected views), a creator's name or a platform feature. Items say what to do, not what will happen.

## Workflow

1. Run `xs-music-rights` on the plan first. A cover always needs it (composition rights, expected Content ID claim, no revenue plan). Fix every ERROR before any asset is made.
2. Run `release.py`. Read the table top to bottom; delete items for platforms the team cannot keep up, do not shrink everything.
3. **Cover (XONE GLOBAL):** choose the bridge original by hand (T-7), then check the six levers in the playbook are set at upload: end screen, pinned comment, description line 1, playlist, Shorts to long, community post.
4. **Original / XONE MEDIA:** write the Vietnamese local push by hand with real people posting in real groups (ask the group admin first); no mass posting.
5. Hand each item to its writer skill: hooks to `xs-hooks`, vertical video to `xs-short-video`, captions and outreach to `xs-caption`, replies to `xs-community`.
6. T+7: read your own numbers (`xs-viral-research` ranks your posts by outlier multiple); keep one thing, drop one thing. T+14: `xs-audit`, then plan the next release.
7. Pair with `xs-content-plan` so the release fits the team's weekly hours.

## Output format

```
Release plan: <title> (<type>, <brand>)   T0 = <date>
| When | Platform | Format | What | Written by |
| T-14 | all | Rights gate | ... | xs-music-rights |
| ... |
Bridge original (covers): <title>, chosen because <mood/tempo>
Not planned (honest gaps): <platforms skipped, rights not covered>
```

Then the copy-ready timeline and the gate line.

## Pitfalls

- Skipping the rights gate for a cover. Expect a Content ID claim; the publisher may monetize or block. Do not plan cover revenue.
- Writing "copyright free" or "no copyright" about a cover or any catalogue track.
- Describing a B2B licence as exclusive or owned in outreach to creators: it is non-exclusive and time-limited.
- A cover with no bridge original: you built an audience for someone else's song.
- Seeding creators with offers that imply exclusivity or ownership of the song.
- Posting every item on every platform. Cut platforms before cutting quality.
- Quoting results. The plan promises none; T+7 reads real numbers.
- Releasing cover audio to streaming services: needs a mechanical licence, not handled here.

## The gate

This skill plans and drafts; it never posts, schedules, sends seeding messages or contacts creators. A
human publishes and sends everything. End with the copy-ready timeline and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?** (Vietnamese line when the user writes in Vietnamese)
