---
name: ig-repurpose
description: >-
  Turn one long asset (YouTube video, podcast, livestream, newsletter, blog
  post, client call transcript) into a week of standalone Reels and
  carousels, extracting claims, numbers, stories and mechanisms instead of
  summarising. Use when the user says "repurpose this", "turn this into
  reels", "cut this up" or pastes something long for Instagram. Not for
  cross-posting one finished vertical video (cross-post-video-skill).
license: MIT
---

# ig-repurpose

Source: postzen-dev/instagram-agent-skill, `skills/ig-repurpose/SKILL.md`
(MIT, 2026), recovered as text only.

## When to use / when NOT to use

- Use when a long asset should become several native short posts.
- Not for reposting the same clip everywhere unchanged, and not for
  inventing content the source does not contain.

## Principle

One good long asset contains four to six posts. Most people extract one
and throw the rest away. Each extract must stand completely on its own:
the viewer has not seen the source and never will. Never write "as I said
in my latest video".

## Input

Transcript, article, newsletter, script, call summary or livestream. Read
the whole thing before extracting. If the source is the user's own video,
ask for the file too: a Reel built on their actual footage, cut on the
sentence with the real reaction, beats re-recording their words. Only
repurpose material the user owns or has rights to.

## Extract, do not summarise

A summary of a video is not a Reel. Pull what stands alone:

| Pull | What it is |
|---|---|
| Claims | Sentences that would start an argument |
| Numbers | Figures, costs, durations, percentages |
| Stories | Moments with a person, a scene and a cost |
| Mechanisms | "The way this actually works is..." |
| Mistakes | Admissions of something that went wrong |
| Lines | Sentences already quotable as-is |

List what you found, with counts, before writing anything. Fewer than
four solid items means the asset is thin; say so instead of squeezing.

## Format per extract

Not everything is a Reel:

- Claim, mistake, story -> Reel (needs voice and face).
- Mechanism, numbered list -> carousel (needs re-reading).
- Quotable line -> story frame, not a post.

Vary the opening shape across the week; five posts with the same shape
reads as a content mill. Order: strongest claim first, story midweek,
mechanism last. Keep vertical exports at the user's standard (720p,
9:16, no watermark, original file — never a copy saved from another app).

## Output

```
SOURCE: "<title>" (<length>, <words>)
FOUND  5 claims, 9 numbers, 3 stories, 4 mechanisms, 2 mistakes, 7 lines

WEEK
TUE  REEL      <angle>   use the 14:20 clip
WED  CAROUSEL  <angle>
FRI  REEL      <angle>
SUN  REEL      <angle>

Say "write Tuesday" and I will draft it.
```

Draft on request, one at a time. Do not dump four finished scripts at
once; they will all sound the same and none will get shot.

## Scheduling (optional, approval-gated)

If a publisher is connected (e.g. PostZen via ig-publish), one
confirmation can cover the whole list, and it must list everything: day
and time with timezone, format, account, caption first line, media file.
Show it, get the yes, send one at a time, verify each status. If
anything changes after the yes, the yes is spent: show the list again.
Without a publisher, hand over the plan and copy-ready texts for manual
posting. Never schedule or publish without that explicit approval, and
never pay for a tool without the user's agreement.
