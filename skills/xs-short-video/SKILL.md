---
name: xs-short-video
description: Writes one 9:16 short-video script and adapts it to YouTube Shorts, TikTok, Instagram Reels and Facebook Reels - per-platform max length, safe zones, caption fold, audio rules, and a beat sheet with seconds (hook in 3 s, re-hook every 5-8 s, payoff, loop ending), checked by beats.py against platforms.json. Music formats - cover/lip-sync snippet hooks and the "song drop". Use when the user says "short video script", "Reel script", "TikTok script", "Shorts", "cover snippet", "song drop", "viết kịch bản video ngắn", "kịch bản Reels", "kịch bản TikTok", "video dọc", "đoạn cover ngắn".
license: MIT
metadata:
  author: XONE MEDIA
  version: "0.1.0"
  platforms: [youtube_shorts, tiktok, instagram, facebook]
---

# xs-short-video

One script for four vertical platforms. Write the beat sheet once, check it against every platform's
real maximum, then give a short list of deltas per platform (length, caption, safe zone, audio). A
Reel that is 200 seconds long is rejected by Shorts and Reels; the script finds that before you
record. XONE GLOBAL writes English (US-first); XONE MEDIA writes Vietnamese.

## Tools

```bash
python3 scripts/beats.py script.txt --target 30                       # beat sheet + all four platforms
python3 scripts/beats.py script.txt --platforms youtube_shorts,tiktok --json
pbpaste | python3 scripts/beats.py - --lang vi
```

Script format: one beat per line. Optional timings are trusted over the estimate:
`0:00-0:03 line`, `[0:03] line`, `0:08 line`. Lines starting `#` are notes. Plain lines are timed
from word count (150 wpm English, 160 Vietnamese, `--wpm` to override). Exit code 1 = an official
platform limit exceeded (ERROR); a reported limit gives WARN. Every limit comes from
`../xs-platform-specs/platforms.json`.

## Before you write

1. Read the voice profile `~/.xone-social/voice/<profile>.md`.
2. Never invent numbers, results, reaction counts or quotes. A hook with a number must use a true,
   checkable one.
3. Ask: the single point of the video, the source (own song, licensed cover, talking head), target
   length (default 20-35 s), and the one action wanted at the end.
4. Rights: covers and sound use are platform- and licence-specific. Say what you do not know; do not
   assert a licence. Audio notes below are general and must be checked in each app before posting.

## Workflow

1. **Beat sheet.** Write lines, run `beats.py`. Structure:
   - **Hook (0-3 s):** the single most interesting second - a line, a note, a result. No greeting, no
     logo, no "hey guys".
   - **Re-hook every ~5-8 s:** a change of shot, text or line (the script prints planned marks every
     6 s). A beat over 8 s without a change is flagged.
   - **Payoff:** deliver what the hook promised, visibly.
   - **Loop ending:** last line runs back into the first (echo a hook word) so replays are free.
   - **One CTA** at most, and only if it earns it.
2. **Fix flags.** Hook over 3 s, beats too fast (over 1.25x base wpm), more than one CTA, a total over
   any platform's maximum. Re-run until only INFO remains or you can justify the WARN.
3. **Pick the lengths.** Default: one master cut at or under the SHORTEST platform maximum you want
   (use `--platforms` to see them), then note which platforms can take a longer cut.
4. **Per-platform deltas** (all numbers from platforms.json via the script output):

   | | YouTube Shorts | TikTok | Instagram Reels | Facebook Reels |
   |---|---|---|---|---|
   | Max length | script output | script output | script output | script output (API cap; in-app may be longer) |
   | Caption/title fold | ~40 chars title | ~100 chars | ~125 chars | ~125 chars |
   | Hashtags | first 3 shown | few (script shows the recommendation) | few (script shows cap) | ~3 |
   | Safe zone | script prints px | script prints px | script prints px | script prints px - largest bottom strip |
   | Audio | own audio or the library; check claims | trending sound vs commercial-library rules differ for business accounts | licensed-music availability varies by region/account type | licensed-music availability varies; check Page vs profile |

   Audio rule of thumb: original audio you own is safest everywhere; trending/library sounds may be
   muted, region-blocked or unavailable to business accounts - check in the app. Export the master
   with the music baked in only for platforms where you hold the rights.
5. **Captions.** Put the hook inside the visible fold of each caption; hashtags at the end within the
   recommendation. Subtitles burned in must sit above the bottom safe-zone strip.
6. **Music formats.**
   - **Cover / lip-sync snippet hook:** open on the best 2-3 seconds of the vocal (the hook line or the
     key change) with the face in frame, then caption "<song> but <differentiator>". Cut at the peak,
     not after it, and end on a line that loops to the first note.
   - **Song drop:** 0-1 s silence-free cold open of the drop's first beat, 1-3 s one line of context
     ("this is the chorus I wrote at 3 a.m." - only if true), then the drop, then a 1-line CTA to the
     full track. Keep the track name readable in the first 2 s.
   - Disclose AI-made vocals/music/visuals in the caption and with the platform's AI label if it has
     one (the creator sets it; this pack does not).

## Output format

```
SCRIPT (<n> s, <lang>, <n> words)
0:00-0:03 [HOOK] <line>          [ON SCREEN: ...]
0:03-0:09 [BEAT] <line>          [ON SCREEN: ...]
...
[PAYOFF/LOOP] <line>

BEAT SHEET CHECK (beats.py - heuristic): <remaining flags>
PER-PLATFORM
- YouTube Shorts: <length ok?> title/caption: ... hashtags: ...
- TikTok: ...
- Instagram Reels: ...
- Facebook Reels: ...
SAFE ZONE: keep text out of the top <px>, bottom <px>, right <px> strips (largest across platforms)

COPY BLOCK
<spoken script text only>
<caption per platform, one block each>

Ship it, or change it?   (Vietnamese user: Đăng luôn hay sửa?)
```

## Pitfalls

- A hook that is a greeting or an intro card.
- A total over the platform maximum (e.g. 200 s for Shorts or Reels) - cut, do not rely on trimming.
- Captions and burned-in subtitles inside the app-UI strips.
- Copy-pasting one caption to four platforms; folds and hashtag norms differ.
- More than one CTA; a CTA before the payoff.
- Asserting a music licence you were not shown; using the same audio on a platform where it is not
  cleared.
- Timings without explicit timecodes are estimates - record, then re-check with real timecodes.

## The gate

Nothing here uploads, schedules or posts. This skill writes; a human exports and publishes. End every
answer with the copy block and:

**Ship it, or change it?** (Vietnamese: **Đăng luôn hay sửa?**)
