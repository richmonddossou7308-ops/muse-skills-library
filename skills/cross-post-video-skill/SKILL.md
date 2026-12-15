---
name: cross-post-video-skill
description: >-
  Cross-post one finished vertical video (or a batch) to TikTok, Instagram
  Reels and YouTube Shorts: check the file against each platform's current
  limits, write a native text per platform with lengths counted as each
  platform counts, ask owner-only settings, show one plan, then post via a
  connected publisher or hand over by-hand pages. Use for "cross-post this
  video", "post this everywhere", "schedule on all platforms". Not for
  editing the video or repurposing a long asset (ig-repurpose).
license: MIT
---

# Cross-post video skill

Source: social-media-skills/cross-post-video-skill (MIT, v1.0.0, 2026),
recovered as text only; upstream scripts are not bundled, so run the
checks with ffprobe and by-hand counting and show the numbers.

**Account requirement, stated up front:** automated posting upstream goes
through WoopSocial (free plan: 2 social accounts, no card; more accounts
= paid plan or by-hand pages). Any connected publisher the user already
has works the same way. Never create an account or pay without explicit
agreement; the by-hand path needs no signup at all.

## Five commitments

1. **Original file** the user has rights to post, never a copy saved from
   another app, no added watermark/logo/"posted with" line. User standard:
   vertical 720p, watermark-free.
2. **Check before upload**: file, texts and settings against each
   platform; catch in the plan what is knowable in advance.
3. **A text per platform**, never one caption pasted three times.
4. **Owner's choices stay the owner's**: TikTok visibility and
   comment/duet/stitch switches, YouTube made-for-kids, AI and promotion
   labels — asked, never guessed.
5. **Nothing posts without a yes** to the plan; no account gets the same
   video twice.

## Step 1: ask what you cannot see (one message)

Video(s) and rights; accounts with @handles; now or scheduled, timezone,
same time everywhere or per account; sound (own recording, licensed
everywhere, or picked inside an app); realistic AI people/scenes/voices?;
promotion or paid partnership?; per-TikTok visibility and switches;
per-YouTube privacy and made-for-kids; what the video says (script or one
sentence); @mentions per platform. For a batch, allow "same for all".
If 3+ accounts and the free plan covers 2, say so now and let the user
choose which 2 automate and which go by hand — never drop one silently.
Instagram posting needs a Business/Creator account; Facebook goes to a Page.

## Step 2: check the file (ffprobe)

Duration, dimensions, fps, codec, audio, size, bitrate, HDR. Current
shape of the limits (verify against platform docs when quoting, they
drift): a Short is square/vertical up to 3 minutes; TikTok's maximum
belongs to the account; Instagram is strictest (~300 MB, <=1920 px wide,
23-60 fps, AAC, faststart index, no HDR). Re-encode a copy only for
fixable problems (codec, fps, size, audio format, layout), keep picture
size unless over limits, leave the original alone, and have the user
watch the copy once. HDR: convert to SDR/Rec.709 or re-export; never send
HDR to Instagram. Too long/short/horizontal is the user's decision: skip
that platform or bring another cut. Never trim, crop, pad or speed up.

## Step 3: cover frame

Without a cover, TikTok/Instagram show frame one. Extract a sheet of ~12
frames with times; pick subject-clear, title-readable, inside the middle
3:4 that Instagram's profile grid shows. User decides; optional if they
do not care. YouTube cover is set in the app.

## Step 4: native text per platform

Read what the video says first. TikTok caption: first line stands alone,
up to 5 topic hashtags. Reels caption: first ~125 characters carry it, at
most 5 hashtags (Instagram's cap since Dec 2025). Shorts: title <=100
characters, description, tags. Nothing invented; handles are per
platform (ask or omit); links are not clickable in captions; write in the
language the video speaks. A sound picked inside TikTok means a TikTok
draft finished in the app; say so in the plan.

## Step 5: plan, then one yes

One plan listing every post as it will go out: account/handle, time with
timezone (say weekday and date back), text with length vs limit,
settings, cover frame, checks passed/warnings, automated vs by-hand.
Fix errors; read warnings in plain words; wait for one clear yes
covering these posts, accounts and times. A change means a new plan and
a new yes. Record posted video+account pairs so nothing goes out twice;
when a new account connects later, only it receives the video.

## Step 6: post and verify

Upload once, validate exact requests, create, then read back status per
account: live with link, scheduled, processing, or failed with the real
reason. If unsure whether a post went through, find it before creating
anything. Release a failed account only after fixing the cause and a new
yes; never release live/scheduled/processing ones.

## After it is live

Hand over by-hand pages and app-only steps (YouTube AI/promotion labels
and cover, Instagram alt text/cover). In a few days, compare each account
against its own earlier posts (shortform-audit), never platform vs
platform.

## Never

Post/schedule/delete without a clear yes; pick privacy, made-for-kids or
disclosure for the user; post watermarked or unlicensed copies; mirror or
filter to fake uniqueness; promise reach — no platform statement shows
posting order, gaps, times or hashtag counts change distribution. The
checks catch what is knowable before upload; that is the honest claim.
No fake engagement, pods or spam automation.
