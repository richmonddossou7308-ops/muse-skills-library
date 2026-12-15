---
name: xs-platform-specs
description: Reference skill holding the single source of truth for social platform limits (character counts, folds, hashtag caps, video lengths, aspect ratios, safe zones, counting rules) for YouTube, Shorts, TikTok, Instagram, Facebook, X, Threads and LinkedIn, each with an official/reported confidence level and a source. Use when another skill or the user asks "what is the limit", "how long can a caption be", "is this still true", "platform specs", "safe zone", or when a platform changes a rule. Vietnamese triggers - "giới hạn ký tự", "độ dài tối đa", "thông số nền tảng", "vùng an toàn", "quy tắc đếm ký tự", "cập nhật giới hạn".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# Platform specs

One JSON file, `platforms.json`, holds every platform limit used in this pack. Scripts load it; SKILL.md files never hard-code a number. This skill is how humans and agents read it, check its age and update it.

## Tools

```bash
python3 scripts/specs.py --platform x            # one platform: value, confidence, source
python3 scripts/specs.py --all                   # compact matrix
python3 scripts/specs.py --stale --days 120      # exit 1 if reviewed_on is older than 120 days
python3 scripts/specs.py --markdown > references/SPECS.md   # regenerate the human matrix
python3 scripts/specs.py --platform instagram --json
```

`references/SPECS.md` is generated output; a test fails if it drifts from the JSON.

## Before you write

- Quote limits from the script output, never from memory. If a limit is missing, say so; do not guess.
- Check freshness first: run `--stale`. A stale file means "re-verify before relying on it", not "wrong".

## Workflow

1. Look up the platform with `--platform <key>`. Keys: youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin.
2. Read the confidence of the limit you will act on:
   - `official`: the platform docs or API say it. Breaching it is an ERROR in `xs-caption`.
   - `reported`: consistent third-party reporting, not in a doc we could check. Breach = WARN. Tell the user it is reported.
   - `unrated`: no evidence recorded. Treated as WARN.
3. Updating after a platform change:
   1. Find the primary source (help centre, API reference, platform announcement). Prefer it to blog posts.
   2. Edit `platforms.json`: change the value and its `evidence` entry (`confidence`, `source` naming the page and date).
   3. Bump `version` (YYYY.MM.DD) and `reviewed_on`.
   4. Regenerate `references/SPECS.md` and run `python3 -m unittest discover -s tests -v`.
4. Review the whole file at least every quarter even if nothing seems to have changed; set `reviewed_on` only when you really re-checked.

## Output format

```
<Platform> (counting: <mode>; data <version>, reviewed <date>)
| limit | value | confidence | source |
Note: <anything reported rather than official, in one line>
```

## Pitfalls

- Counting differs per platform: X is weighted (URL 23, emoji 2, Vietnamese letters in U+1EA0-U+1EF9 weigh 2), TikTok counts UTF-16 units, others count characters. See `references/SPECS.md`.
- A fold is a display fact, not a hard limit; only the `*_max` entries block posting.
- Do not copy a limit into another skill's text. Point to this skill.
- Several caps (Instagram hashtags, TikTok in-app caption) are `reported` and change often; state the confidence when you cite them.

## The gate

This skill reads and edits a local JSON file only. It never posts anything. End any answer that proposes a post change with a copy-ready block and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?**
