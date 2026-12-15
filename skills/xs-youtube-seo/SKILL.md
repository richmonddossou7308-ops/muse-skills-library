---
name: xs-youtube-seo
description: Writes and lints the YouTube description, chapters, hashtags and tags - validates or generates chapters from an SRT/VTT (first at 0:00, at least 3, each at least 10 s, ascending), checks the first-fold text, link, hashtag (3 shown, 60 max) and tags (500-char) rules. Use when the user says "write the description", "YouTube SEO", "add chapters", "timestamps", "hashtags and tags", "check my description", "viết mô tả video", "mô tả YouTube", "chia chương", "mốc thời gian", "hashtag", "thẻ tag".
license: MIT
metadata:
  author: XONE MEDIA
  version: "0.1.0"
  platforms: [youtube]
---

# xs-youtube-seo

The description's first lines, the chapters and a few hashtags are what actually help a viewer (and
search) understand a video. This skill drafts them from the script or transcript, then lints with
two scripts whose rules come from `platforms.json`. Honest note: **tags barely matter** - YouTube
says they help mostly with common misspellings. Do not pad them; title, thumbnail and the first 30
seconds decide reach.

## Tools

```bash
python3 scripts/chapters.py validate chapters.txt --duration 612       # or a whole description file
python3 scripts/chapters.py generate transcript.srt --count 6 --json   # draft boundaries from topic shifts
python3 scripts/describe.py description.txt --title "My title" --tags "a,b,c" --duration 612
python3 scripts/describe.py description.txt --short --json             # a Short: skip chapters
```

Exit code 1 = an ERROR finding; 2 = bad input. `generate` proposes START TIMES only; the titles
are placeholders you write from the transcript. Heuristics, not predictions.

## Before you write

1. Read the voice profile `~/.xone-social/voice/<profile>.md`; description language follows the
   channel (XONE GLOBAL English, XONE MEDIA Vietnamese).
2. Never invent a timestamp, link, credit, chart claim or sponsor. Chapter times come from the real
   transcript or the editor's timeline. If you have neither, ask.
3. Collect: the title, a transcript/SRT or the beat list, the links that exist (song on streaming,
   original song, next video), credits (writers, producers, AI tools used), the video length.

## Workflow

1. **Chapters.** If you have an SRT/VTT run `chapters.py generate`, then write a real title for each
   boundary (2-6 words, specific). No SRT: take times from the script beats. Validate with
   `chapters.py validate --duration <seconds>`; fix every ERROR. Rules (from platforms.json): first
   chapter at 0:00, at least 3, each at least 10 s, ascending times.
2. **Description.** Write it in this order:
   - Line 1-2 (the first ~120 characters are what shows in feeds/search): the hook sentence with the
     main subject/keywords from the title, in natural language. No link, no "subscribe" first.
   - Then: what the video covers (2-3 lines), the important link (song/stream), chapters block,
     credits and rights (original writers for covers, AI disclosure lines for AI-assisted work),
     socials.
   - Last line: up to 3 hashtags (YouTube shows the first 3 above the title; over 60 and all are
     ignored). Order by importance.
3. **Tags (optional).** 0-8 tags: the artist/song name and common misspellings or the Vietnamese
   unaccented form. Total length under the tags limit (the script checks it).
4. **Lint.** `describe.py description.txt --title "..." --tags "..." --duration N` (add `--short`
   for Shorts). Fix ERROR and WARN; keep INFO only with a reason.
5. **Pin comment (optional).** One line that adds something (a question to answer), not a repeat of
   the description.

## Output format

```
CHAPTERS
0:00 <title>
m:ss <title>
...

DESCRIPTION (copy-ready)
<full description text>

TAGS (optional, <n> chars): a, b, c
HASHTAGS: #one #two #three
LINT: <ERRORs fixed; remaining WARN/INFO and why>
NOTE: tags barely matter; chapters and the first lines do the work.

Ship it, or change it?   (Vietnamese user: Đăng luôn hay sửa?)
```

## Pitfalls

- Chapters that start at 0:01, fewer than 3, a chapter under 10 s, or times out of order - YouTube
  silently drops the chapter list.
- Spending the first line on "Subscribe" or a URL.
- Keyword-stuffed descriptions and 30 hashtags. Three is plenty; above 60 YouTube ignores all.
- Copy-pasting the same description onto every video. Lines 1-2 must be specific.
- Claiming rights, a chart position or a view count you were not given.
- Missing AI-use credit on AI-assisted music/visuals (see `xs-youtube-script` references).
- Angle brackets `<` `>` in the description - Studio rejects them.

## The gate

Nothing here edits a video, publishes chapters or changes metadata. This skill writes; a human
pastes it into YouTube Studio. End every answer with the copy block and:

**Ship it, or change it?** (Vietnamese: **Đăng luôn hay sửa?**)
