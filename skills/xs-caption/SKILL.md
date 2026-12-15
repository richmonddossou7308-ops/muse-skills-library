---
name: xs-caption
description: Writes and lints captions and posts for YouTube, Shorts, TikTok, Instagram, Facebook, X, Threads and LinkedIn - exact length per platform counting (characters, UTF-16, X weighted), what shows before "more", hashtag, mention and link limits, empty first line, all-caps. Use when the user says "write a caption", "check my caption", "will this fit", "lint this post", "too long for X", "hashtags for Instagram". Vietnamese triggers - "viết caption", "kiểm tra caption", "bài này có vừa không", "quá dài", "đếm ký tự", "hashtag cho Instagram/TikTok", "caption nhạc mới".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# Caption writer and linter

Draft captions in the brand voice, then prove they fit with a script instead of counting by eye. The linter knows each platform's counting rule, shows the part a reader sees before "more", and ranks findings by how solid the limit is.

## Tools

```bash
python3 scripts/lint.py post.txt --platform instagram,tiktok,x
python3 scripts/lint.py post.txt --all --json
pbpaste | python3 scripts/lint.py - --platform x
python3 scripts/lint.py desc.txt --platform youtube --title "Tiêu đề video"
python3 scripts/lint.py long.txt --platform x --premium
```

Limits come from `../xs-platform-specs/platforms.json` only. Exit 0 = no ERROR, 1 = ERROR found, 2 = bad input. Scripts are heuristics; they do not predict reach.

## Before you write

- Read the voice profile `~/.xone-social/voice/<profile>.md` (`xone-global` = English, US-first; `xone-media` = Vietnamese). If none exists, ask for three real posts and write the file.
- Never invent numbers, streams, quotes, chart positions or dates. If a figure is missing, write the line without it or ask.
- Know the asset: song title, artist, release date, link, what the listener gets. Ask for what is missing.

## Workflow

1. Put the hook in the visible part: the first ~100-125 characters carry the point (the fold differs; see lint output). No greeting filler, no hashtag first.
2. Write one caption per platform, natively (see `../xs-repurpose/references/matrix.md` for norms). Do not paste the same text everywhere.
3. Save each draft to a file and run `scripts/lint.py` with that platform. Fix every ERROR. Read every WARN and decide; say why if you keep it.
4. Read the printed "Visible part": does the reader get the hook and a reason to tap "more"?
5. Run `xs-humanizer` detect on the final text (the linter deliberately does not check AI tells), then lint again if the text changed.
6. Hand over with the confidence notes: official limit breaches are errors; reported limits (e.g. Instagram 5 hashtags) are warnings.

## Output format

````
**<Platform>** (<n>/<limit> <unit>)
```
<copy-ready caption>
```
Lint: <0 errors, 1 warning: ...>  (heuristics, not predictions)
Visible before "more": <text>
````

End with the gate line below.

## Pitfalls

- X counts weighted: Vietnamese letters in U+1EA0-U+1EF9 (ệ ộ ạ ố ...) weigh 2, links 23, emoji 2. A Vietnamese post of 200 characters can be over 280.
- TikTok counts UTF-16 units: emoji outside the BMP cost 2.
- Instagram links in captions are not clickable. Say "link in bio" only if the bio really has it.
- Threads: the link cap per post is enforced (lint reports it); the API may count emoji as bytes (reported).
- All-caps lyrics or titles: quote them once, write the rest in sentence case.
- Do not trust a count made without the script, especially for X and Vietnamese.

## The gate

Nothing here posts, schedules or sends. Humans publish. End every answer with a copy-ready block and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?**
