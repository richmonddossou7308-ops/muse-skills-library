---
name: ig-caption
description: >-
  Write and lint an Instagram caption: the line that survives the "... more"
  cut, the body with search terms, one ask, and at most five hashtags. Use
  when the user says "write the caption", "caption this", "what do I put in
  the description", has a Reel ready and needs the text, or asks about
  hashtags. Not for multi-platform metadata packs (shorts-metadata) or
  burned-in subtitles.
license: MIT
---

# ig-caption

Source: postzen-dev/instagram-agent-skill, `skills/ig-caption/SKILL.md`
(MIT, 2026), recovered as text only. The upstream caption linter script is
not bundled; run the checks below by hand and show the counts.

## When to use / when NOT to use

- Use for the Instagram caption text of a Reel, photo or carousel.
- Not for TikTok/Shorts copy (shorts-metadata), covers, or subtitles.

## First decide the caption's job

- **Job A: the video already hooked them.** A Reel carries its hook in the
  first two seconds. The caption is not a second hook; its job is the ask,
  the context that makes the ask make sense, and the words people search.
- **Job B: the caption is the content.** Photo or carousel cover: line one
  is the hook, concrete and short, cut at a cliff rather than mid-clause.

Say which job you are writing and why.

## The shape

```
Line 1    ~125 characters visible before "... more". Job A: the ask,
          plainly. Job B: the hook. Never a greeting, never a hashtag,
          never an emoji as first character.
Body      short paragraphs, blank line between, two to six. Search terms
          live here, in sentences a human would type.
The ask   one. Comment a keyword, save it, or DM. One.
Hashtags  up to five, own line at the bottom, or none.
```

Limit is 2,200 characters; almost nothing needs it. A caption that earns
the tap and delivers 600 characters beats one that delivers 1,800.

## Hashtags, honestly (2026)

Instagram capped hashtags at **five per post on 18 December 2025**, down
from thirty, telling creators fewer, more targeted hashtags perform
better. Hashtags are topic labels, not a reach lever. A saved block of
twenty is dead weight. `#viral`, `#fyp`, `#explorepage`, `#foryou`
describe nothing — cut them.

## Search terms matter more than hashtags

Instagram search reads caption text. The phrase the user wants to be found
for goes in as words in a normal sentence ("client proposals" in line
three), not as `#clientproposals` in a block. Ask for two or three target
terms and place each once, naturally.

## Rules

- **No link in the caption** (not clickable). Bio or DM; first comment if
  a link is needed, written separately and said in the receipt.
- **One ask.** Two asks is the same as none.
- **Keyword asks need a typeable keyword**: one word, no spaces, no emoji,
  and said out loud in the video. `Comment CONTRACT` works.
- **Emoji as punctuation, not decoration** (flag over ~4 per 100 chars).
- **Alt text** for photos/carousels is worth 20 seconds; the API does not
  carry it, so the user adds it in the app. Write it anyway.
- Never invent prices, dates, contacts or claims the video does not make.

## Loop and receipt

1. Decide Job A or B. 2. Draft. 3. Check by hand: visible-line length,
hashtag count <=5, exactly one ask, no link, search terms present, emoji
density. Fix every failure; decide every warning out loud. 4. Print the
copy-ready caption, then:

```
CAPTION READY
job:        A - the reel carries the hook
visible:    118 of ~125 characters before the cut
ask:        one, comment CONTRACT
hashtags:   3
search:     "client proposals" in line 3
checks:     pass
```

Nothing is posted by this skill. Publishing needs the user's explicit yes
on the exact caption, account and time (see ig-publish / cross-post-video-skill).
