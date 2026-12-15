---
name: tt-caption-writer
description: >-
  Write a TikTok caption under 2,200 chars (hashtags included), pick a
  tasteful 3 to 5 hashtag set with mixed reach, and set the TikTok posting
  flags (viewer setting, comments, duet, stitch, commercial and branded
  content). Use to caption a finished TikTok video. Not for the in-video
  hook or for Instagram captions (ig-caption).
license: MIT
---

# TikTok Caption Writer

Source: sergebulaev/tiktok-skills, `tt-caption-writer` (first seen on
skills.sh 2026-07-04), recovered as text only. The upstream Publora
publishing library is not bundled: this adaptation produces the caption,
hashtags and settings, and the user posts in-app or through an already
connected publisher after explicit approval. Never create an account, ask
for a TikTok password, or pay for a publisher without agreement.

## When to use / when NOT to use

- Use when a finished video needs its TikTok caption, hashtags and flags.
- Not for the in-video hook, not for Instagram (ig-caption), and not as a
  substitute for the video carrying its own first seconds.

## Principle

On TikTok the caption supports the video, it does not carry it. The hook
lives in the first 1-3 seconds of the clip; the caption adds context and
earns a comment. Caption plus hashtags must fit the 2,200 character API
limit, hashtags included; aim far under.

## What it produces

- Caption with the first line front-loaded with a reason to read or
  comment, shaped by the goal: comments (one specific question), saves
  (promise reference value), shares (a claim worth showing someone), or
  profile taps (an open loop the pinned video pays off).
- Hashtag set of 3 to 5, mixed reach, at the end: one broad, one or two
  niche-defining, one or two specific to this video. Never 10+, never
  mid-sentence, never stuffed.
- Posting flags in plain language: viewer setting (public, friends,
  followers, private), comments, duet, stitch, commercial content,
  own-brand promotion, paid partnership.

## Disclosure and posting reality

- If the video is commercial, declare it: own brand or paid partnership,
  one of the two must be set or the post is rejected/mislabelled.
- Unaudited third-party apps can only post private (SELF_ONLY) until
  TikTok approves them; warn the user if a "public" post may land
  private, and verify the real status after posting.
- Some publisher APIs invert allow/disable booleans for comments, duet
  and stitch; test flag changes with a private draft before trusting
  them, and say so whenever a flag changes.

## Steps

1. Gather inputs, goal first: what should the caption earn? Then topic or
   script, niche, commercial status, and whether a file is ready.
2. Draft the caption tight, in the user's voice; optionally restate the
   hook's open loop as a comment prompt, never repeat the spoken hook
   word for word.
3. Pick the 3-5 hashtags, mixed reach, at the end.
4. Set the flags explicitly; never ship an empty viewer setting.
5. Character check: caption plus hashtags at or under 2,200; tighten if
   over, and show the count.
6. Humanizer pass: scrub AI vocabulary clusters and stacked triads, cap
   em dashes, leave the rhythm alone.
7. Approval card: caption, character count, hashtags, settings summary,
   and any private-post risk. Post only after an explicit yes, then
   verify the published status; otherwise hand over copy-ready text.

## Refusals

- Hashtag walls, hashtags jammed into sentences, keyword stuffing.
- "Follow for part 2 / like and subscribe / don't forget to share" stacks.
- Commercial content with no brand disclosure flag.
- Claiming a post will be public when the route forces private.
- Engagement bait, pods, fake engagement, or spam comments.
