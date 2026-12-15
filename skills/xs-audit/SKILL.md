---
name: xs-audit
description: Audits a social profile or channel on each platform (name and handle consistency, bio promise, link, pinned or featured content, cadence, format mix, hook quality of the last posts, caption quality, community replies, brand consistency across platforms), scores 0-100 with evidence, and ends with ONE top fix. Use when the user says "audit my channel", "audit my profile", "why isn't my account growing", "review our bio", "check our YouTube/TikTok/Instagram", or in Vietnamese "đánh giá kênh", "kiểm tra trang cá nhân", "bio đã ổn chưa", "kênh không lên view", "rà soát tài khoản".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-audit

A new visitor decides in seconds whether an account is for them. This skill scores each profile 0-100
against a nine-item rubric (`data/rubric.json`), shows the evidence for every item, rescales around
missing data instead of punishing it, and ends with ONE top fix: the single change worth the most
points, not a list of twenty. Scores are heuristics computed from the profile you describe; they find
obvious gaps, they do not predict growth.

## Tools

```bash
python3 scripts/audit.py profiles.json
python3 scripts/audit.py profiles.json --json --as-of 2026-12-04
cat profiles.json | python3 scripts/audit.py -
```

Input schema (full example: `examples/profiles.example.json`):

```json
{"brand": "xone-global", "brand_name": "Example Music",
 "profiles": [{"platform": "youtube", "display_name": "Example Music Global", "handle": "@examplemusicglobal",
   "bio": "...", "link": "https://example.com", "pinned": {"present": true, "age_days": 25},
   "posts": [{"text": "...", "published_at": "2026-11-28", "format": "long|short|reel|carousel|text",
              "comments": 40, "creator_replies": 15}]}]}
```

Only `platform` is required per profile; every missing field drops that item from the score. Limits
(bio length, caption max, hashtag count, fold) come from `../xs-platform-specs/platforms.json`.
Cadence targets and the number of posts judged are in `data/rubric.json` (defaults to adjust).

## Before you write

1. Read the voice profile and the brand: `xone-global` = English, global/US-first; `xone-media` = Vietnamese.
2. Get the data from the account owner's own screens (bio text, link, pinned item, last 10 posts with dates). Do not log in on their behalf and do not scrape.
3. Never invent a number. If the user cannot give comment or reply counts, leave them out.

## Workflow

1. Collect each profile into the JSON schema above, one entry per platform. Include all platforms in one file: identity and brand consistency are compared across them.
2. Run `audit.py`. Read the per-item evidence, not just the score.
3. Check what the script cannot see: does the avatar and banner match across platforms, is the pinned item truly a "start here", does the bio's promise match what the posts deliver. Add these as human observations, labelled as such.
4. Pick the **top fix** the script returns, check it makes sense, and write the concrete replacement: the new bio line, the post to pin, the opening lines. Use `xs-hooks` for openers and `xs-caption` for captions.
5. Offer a second pass after the fix, not a second fix now.

## Output format

```
Audit (heuristic, from the data supplied): overall <n>/100
<platform> <handle>  <score>/100  (data coverage <p>%)
  - <item>: <points>/<max> - <evidence>
  ...
Human observations (not scored): <avatar/banner consistency, anything else you checked>

TOP FIX (<platform> / <item>, worth up to <n> pts):
  Before: "<current text, verbatim>"
  After:  "<your rewrite in the voice profile>"
Next audit: after the fix has been live for two weeks.
```

## Pitfalls

- Handing over twenty fixes. The output ends with one.
- Treating a low cadence score as "post more": a cheaper format beats a skipped week; see `xs-content-plan`.
- Scoring a profile with no data as zero. Missing data is excluded and the score is rescaled; say what is missing.
- Judging hooks by greeting words alone: the check is a heuristic. Quote the weak openers so the human can disagree.
- Language mismatch is real brand damage: a Vietnamese caption on the XONE GLOBAL account (or the reverse) is flagged on purpose.
- Presenting the score as a prediction. It is a checklist result.

## The gate

This skill audits and drafts; it never edits a profile, posts, or logs in. End with the before/after
block (copy-ready) and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?** (Vietnamese line when the user writes in Vietnamese)
