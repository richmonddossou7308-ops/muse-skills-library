---
name: xs-youtube-package
description: Builds a YouTube title and thumbnail text as ONE pairing and ranks the options with a linter - desktop and mobile fold from platforms.json, thumbnail text of 3 words or fewer that never repeats the title, number/name/date bonus, all-caps ceiling, vague-word penalty in English and Vietnamese. Use when the user says "write titles", "title ideas", "thumbnail text", "is this title good", "rank these titles", "YouTube packaging", "đặt tiêu đề", "tiêu đề video", "chữ trên thumbnail", "ảnh bìa video", "chấm điểm tiêu đề".
license: MIT
metadata:
  author: XONE MEDIA
  version: "0.1.0"
  platforms: [youtube]
---

# xs-youtube-package

Title and thumbnail are one message split across two surfaces. The title says what it is; the
thumbnail text adds the reason to click, with different words. This skill drafts 8-10 pairs, runs
them through a linter that reads the real limits from `platforms.json`, and returns the top three
with the reasoning. Scores sort options; they do not predict views.

## Tools

```bash
python3 scripts/title.py --title "I covered 'Espresso' in 24 hours" --thumb "NO SLEEP"
python3 scripts/title.py pairs.txt            # one pair per line: title<TAB>thumbnail text
python3 scripts/title.py pairs.txt --json     # machine output, sorted best first
python3 scripts/title.py pairs.txt --names "Perfect,Ed Sheeran"   # song/artist names are never "vague"
```

Exit code 1 means an ERROR finding (a title over the official limit). Findings are `ERROR`
(official limit breached), `WARN` (reported limit or a style rule), `INFO` (advice).

## Before you write

1. Read the voice profile `~/.xone-social/voice/<profile>.md`. XONE GLOBAL titles are English for a
   US-first audience; XONE MEDIA titles are Vietnamese. Do not translate a title literally - rewrite
   it for the audience.
2. Never invent a number, date, ranking, view count or claim. A figure in the title must be true and
   checkable in the video. No figure available: use a name, a quoted song title, or a specific
   constraint instead.
3. Ask for the one-sentence promise of the video and what the thumbnail image will show. The
   thumbnail text must not describe the image the viewer can already see.

## Workflow

1. **Frame.** Write the promise, the audience, and the one emotion (curiosity, proof, stakes,
   nostalgia, contrast).
2. **Draft 8-10 pairs.** Title: front-load the subject in the first 40 characters (mobile fold),
   keep within ~60 (desktop fold), include one concrete figure/name/date. Thumbnail text: 3 words
   or fewer, different words from the title, big enough to read at feed size.
   Music channel patterns that work as pairs: song name + constraint ("I covered 'X' in one take" /
   `ONE TAKE`), language swap ("'X' in Vietnamese" / `NEW LYRICS`), proof ("Original vs cover" /
   `SPOT IT`). Titles are honest: no fake "official" or "new release" for covers.
3. **Lint.** Put the pairs in a file, run `scripts/title.py pairs.txt --json`. Fix every ERROR and
   WARN you can; keep an INFO only if you can say why.
4. **Pick three.** Show the top three with: the pair, chars, score, and one sentence of reasoning
   (what the title promises, what the thumbnail adds). Mark the recommendation.
5. **Thumbnail brief.** For the winner, one line for the designer: the subject, the expression or
   moment, the three words, the contrast colour. Thumbnail size comes from `platforms.json`
   (youtube.limits.thumbnail_width x thumbnail_height).

## Output format

```
TOP 3 (heuristic ranking, not a prediction)
1. TITLE: ...                     (<n> chars, score <n>)   <- recommended
   THUMB TEXT: ...
   Why: <title promises X; thumbnail adds Y>
2. ...
3. ...

THUMBNAIL BRIEF: <subject / moment / 3 words / colour> at <width>x<height>
LINTER NOTES: <remaining WARN/INFO and why they stay>

COPY BLOCK
<title of the recommended pair, on one line>
<thumbnail text>

Ship it, or change it?   (Vietnamese user: Đăng luôn hay sửa?)
```

## Pitfalls

- Thumbnail repeats the title (`thumb-repeats-title`) - the most common waste of click surface.
- More than 3 words on the thumbnail; text that is unreadable at phone feed size.
- More than 2 all-caps words, or vague hype ("amazing", "insane", "tuyệt vời", "bá đạo").
- Subject placed after the 40-character mobile fold.
- Clickbait the video does not deliver: the title is a promise; the first 30 seconds must pay it.
- Vietnamese: do not Title Case every word (it hides the real names); keep tone marks - the linter
  counts NFC characters.
- Treating the score as a forecast. It only sorts your options.

## The gate

Nothing here uploads, renames or changes a video. This skill writes; a human sets the title and
thumbnail in YouTube Studio. End every answer with the copy block and:

**Ship it, or change it?** (Vietnamese: **Đăng luôn hay sửa?**)
