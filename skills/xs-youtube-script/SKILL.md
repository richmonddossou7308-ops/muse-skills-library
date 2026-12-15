---
name: xs-youtube-script
description: Writes a long-form YouTube script from a raw idea - five scored hook options, a retention-beat outline, the full spoken script with an on-screen note on every beat, runtime at 150 wpm English / 160 wpm Vietnamese, and exactly one CTA. Includes music-channel formats (cover video, lyric video, behind-the-song, reaction-proof, making-of-with-AI). Use when the user says "write a YouTube script", "script for my next video", "video outline", "cover video script", "what should I say on camera", "viết kịch bản YouTube", "kịch bản video", "lên ý tưởng video", or is about to record without the first 15 seconds written.
license: MIT
metadata:
  author: XONE MEDIA
  version: "0.1.0"
  platforms: [youtube]
---

# xs-youtube-script

One idea in, a script somebody finishes watching out. The first 15 seconds decide the video, so the
hook is written and scored first, the body is built from retention beats, and every beat says what
is on screen, not only what is said. Brand defaults: XONE GLOBAL writes English for a US-first
audience, XONE MEDIA writes Vietnamese for Vietnam.

## Tools

```bash
python3 ../xs-hooks/scripts/hookscore.py --format long-video hooks.txt   # rank hook options (xs-hooks skill)
python3 ../xs-hooks/scripts/hookscore.py --format long-video --hook "one line"
python3 ../xs-short-video/scripts/beats.py script.txt --wpm 150           # optional: time the cold open
```

Runtime math (no script needed): minutes = spoken words / wpm, with wpm = 150 for English and
160 for Vietnamese (count Vietnamese syllables, i.e. space-separated tokens). B-roll-only and
music sections have no words, so add their seconds separately and state them.

If `xs-hooks` is not installed, write the five hooks by hand against the formulas below and say the
scoring step was skipped. Do not fake a score.

## Before you write

1. Read the voice profile `~/.xone-social/voice/<profile>.md` (`xone-global`, `xone-media`, or the
   artist). If none exists, ask for three real videos or posts, infer the voice, write the file.
2. Never invent a number, view count, chart position, date, quote or source. If a figure would help
   and you do not have it, ask, or write the line without it.
3. Ask only what is missing: the one-sentence promise of the video, the audience, the target length,
   the single action you want at the end. Music videos: who owns the song (original, licensed cover,
   public domain) - it changes the format and the description.
4. If the video uses AI voice, AI music or an AI-made visual, plan the disclosure now (see
   [references/music-video-formats.md](references/music-video-formats.md)).

## Workflow

1. **Promise.** Write the video as `I will show <audience> <specific result> by <method>`. If it
   cannot be said in one sentence, the video is two videos.
2. **Hooks.** Write FIVE different openers (curiosity gap, stakes, proof, contrarian, story-in-medias-res).
   Run them through `hookscore.py --format long-video`. Keep the top two, show both with scores, and
   recommend one. Never hand over a single hook.
3. **Beat outline.** Use this shape, then fit the length:

   | Beat | Window | Job |
   |---|---|---|
   | Hook | 0:00-0:15 | confirm the click, open a loop, show the payoff exists |
   | Turn | 0:15-0:45 | say what the video will do, in one sentence, and start doing it |
   | Body beats | ~every 30-60 s | one idea per beat; each ends on a mini-cliffhanger or a visible change |
   | Re-hook | before every long stretch | "but here is the part that broke" / "the next one is why I did this" |
   | Payoff | last third | deliver the thing the hook promised, and say you are delivering it |
   | Close | last 10-15 s | ONE ask, never three |

   No channel intro, no "before we get started", no subscribe pitch in the first minute - those are
   the usual cause of the early cliff.
4. **Write the script** beat by beat in spoken language: short sentences, contractions, one idea per
   line. Every beat carries `[ON SCREEN: ...]` (shot, text overlay, b-roll, graphic, lyric card).
   A talking head with nothing to look at is a podcast. Mark `[CUT]`, `[SFX]`, `[MUSIC IN/OUT]`.
5. **Runtime.** Count spoken words per beat and in total; divide by 150 (EN) or 160 (VI). Report the
   estimate and the target. Over by more than 10 percent: cut, do not speed up the delivery.
6. **One CTA.** Choose a single ask that fits the video (watch the next video, stream the original,
   comment a specific answer). Delete every other ask. The CTA appears once, near the end, with the
   reason.
7. **Package hand-off.** Suggest running `xs-youtube-package` (title + thumbnail pair) and
   `xs-youtube-seo` (description, chapters) on the result. Chapters come from the beat list.

## Output format

```
HOOKS (scored with hookscore.py - heuristic, not a prediction)
  1. <hook>   score <n>   <formula>      <- recommended
  2. <hook>   score <n>   <formula>

PROMISE: <one sentence>
LENGTH: ~<m:ss> at <150|160> wpm (<N> spoken words) + <n> s music/b-roll   target <m:ss>

[0:00 HOOK]
VO/CAMERA: ...
[ON SCREEN: ...]

[0:15 TURN]
...

[m:ss BEAT n - <label>]
...

[CTA - the only one]
...

CHAPTERS (from beats): 0:00 <title> / ...
AI/RIGHTS NOTES: <disclosure line, license line - or "none needed">

COPY BLOCK
<clean script text only, no stage directions, ready for a teleprompter>

Ship it, or change it?   (Vietnamese user: Đăng luôn hay sửa?)
```

## Pitfalls

- Hook promises something the body never delivers. Payoff beat must name it.
- Intro cards, logo stings, "like and subscribe" before value. Delete them.
- Two or three CTAs. Keep one.
- Beats with no `[ON SCREEN]` line - they become dead stretches in the edit.
- Counting English words for a Vietnamese script (or the reverse): the wpm differs.
- Presenting the hook score or the runtime as a forecast. They are planning aids.
- Covers: describing a cover as "original", or crediting the wrong writer. Credit the original
  songwriters; do not claim rights you have not been given.

## The gate

Nothing here publishes, uploads, schedules or posts. This skill writes; a human records and
publishes. End every answer with the copy block and:

**Ship it, or change it?** (Vietnamese: **Đăng luôn hay sửa?**)
