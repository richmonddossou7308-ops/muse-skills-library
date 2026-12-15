---
name: xs-humanizer
description: Detects and removes the tells that make social copy read as AI-written, in English and Vietnamese, with a 0-100 AI-tell score, line/column hits and safe deterministic fixes (invisible characters, em-dash overuse, curly quotes, double spaces). Use when the user says "humanize this", "make it sound human", "remove AI tells", "does this sound like ChatGPT", "check my caption for AI slop", or in Vietnamese "viết lại cho tự nhiên", "bớt giọng AI", "văn máy móc quá", "kiểm tra bài có giống AI viết không", "làm cho giống người viết".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-humanizer

Copy that sounds machine-written loses trust fast, in Vietnamese as much as in English
("Trong thế giới ngày nay...", "Hãy cùng khám phá...", "không chỉ ... mà còn ..."). This skill finds those
tells with a script, applies only the fixes that cannot change meaning, and has the model rewrite the rest
in the author's own voice.

## Tools

```bash
python3 scripts/detect.py post.txt                 # score + every hit with line:col and a suggested fix
python3 scripts/detect.py --text "..." --lang vi --json --max 30
python3 scripts/humanize.py post.txt               # safe fixes only; prints a diff, then the cleaned text
python3 scripts/humanize.py post.txt --write       # overwrite the file with the cleaned text
```

`detect.py` exits 1 when the score is above `--max` (default 30). The lexicon is `data/slop.json`
(sections: invisible, typographic, words, phrases, structures; English and Vietnamese).

## Before you write

1. Read the voice profile `~/.xone-social/voice/<profile>.md` (see `xs-voice`). Rewriting means writing
   like THIS person. No profile: ask for three real posts first.
2. Never add a number, quote, name or claim while rewriting. Removing a tell must not add a fact.
3. Keep the language of the input. Do not translate.

## Workflow

1. **Detect.** Run `detect.py` on the text. Note the score and the hit list.
2. **Safe fixes.** Run `humanize.py`. Show the diff. These never change meaning.
3. **Rewrite by hand.** For each remaining word, phrase and structure hit, rewrite the sentence in the
   user's voice: start with the point, say the concrete thing, cut the abstract noun ("hành trình",
   "journey"), cut the closing summary and the engagement bait, break rule-of-three lists, drop emoji bullets
   unless the voice uses them. Keep every fact exactly as given.
4. **Re-detect.** Run `detect.py` again. Under the threshold: stop.
5. **Never more than 3 passes.** If the score is still high after pass 3, report the remaining hits and ask
   the author; do not keep rewording into mush.
6. **Read it aloud once.** A low score is not the goal; a sentence the author would actually say is.

## Output format

```
HUMANIZED - <platform> - <language>
Score: <before> -> <after> / 100 (limit <max>)   passes: <n>
Safe fixes: <list or none>
Rewritten: <what you changed in one line>
Heuristic about style, not proof of authorship.

Copy-ready:
<final text, plain>

Ship it, or change it?        (Vietnamese users: Đăng luôn hay sửa?)
```

## Pitfalls

- Chasing a score of 0. Some hits are fine in the right voice; the threshold is 30 for a reason.
- Rewriting facts. "Tăng 30%" stays "tăng 30%" if the user gave it; never invent or round it.
- Swapping one cliche for another ("hành trình" to "chặng đường" is still filler). Say the concrete thing.
- Removing every em dash by reflex. The budget is one per 200 words, not zero.
- Vietnamese NFD text breaks searches and hashtags; `humanize.py` normalises to NFC, check the diff shows it.
- Treating the score as proof someone used AI. It is a style heuristic.

## The gate

Nothing here publishes, posts, schedules or sends. This skill writes; the human publishes. End every answer
with the copy-ready block and **Ship it, or change it?** (**Đăng luôn hay sửa?** for Vietnamese users).
