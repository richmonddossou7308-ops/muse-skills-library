---
name: xs-retention
description: Reads an audience-retention CSV (YouTube Studio export, or a time,percent export from TikTok, Instagram or Facebook, headers in English or Vietnamese) and finds the hook leak in the first 30 s, steepest cliffs, slow slide and rewatch spikes, optionally printing what was said at each cliff from an SRT. Use when the user says "why do people drop off", "analyze retention", "retention graph", "audience retention", "where do viewers leave", "phân tích tỷ lệ giữ chân", "biểu đồ giữ chân", "người xem rời đi ở đâu", "tại sao video ít người xem hết".
license: MIT
metadata:
  author: XONE MEDIA
  version: "0.1.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook]
---

# xs-retention

A retention curve contains four different problems with four different fixes. This skill finds them
with a script, attaches what was being said at each cliff, and writes the fix as a concrete edit or
script change - not a vague "improve the hook".

## Tools

```bash
python3 scripts/retention.py retention.csv --duration 612 --transcript video.srt
python3 scripts/retention.py retention.csv --json
python3 scripts/retention.py tiktok_export.csv --hook-seconds 3
```

Columns are auto-detected from English or Vietnamese headers (position/time, retention/giữ chân, or
the first two numeric columns). Time cells may be seconds, m:ss or h:mm:ss. If the x axis is a
percent of the video, pass `--duration` in seconds to get timecodes. Exit code 2 = unreadable CSV.
Thresholds come from the shape of THIS curve (mean + 2 sd of its own steps); they are heuristics,
not platform benchmarks.

## Before you write

1. Read `~/.xone-social/voice/<profile>.md` if you will rewrite any line.
2. Never invent a benchmark ("good retention is 50 percent"), a view count or a cause. Report what the
   curve shows; label explanations as hypotheses.
3. Ask for the export (Studio: Analytics > video > Engagement > audience retention > download), the
   duration, and the transcript or script. No transcript: say the cliffs can only be located by time.

## Workflow

1. Run the script. Read the four sections:
   - **Hook leak** - points lost in the opening window (30 s; 3 s for videos up to 90 s). Fix: the
     first line and the first shot. Rewrite with `xs-hooks`.
   - **Cliffs** - merged runs of steep drops. For each: what was said/shown (from the transcript),
     the hypothesis (intro card, off-topic aside, long setup, ad-like CTA, dead air), and a concrete
     fix (cut it, move it later, add a re-hook, change the shot).
   - **Slow slide** - steady bleed in the middle = pacing. Fix: tighten, add visual change every
     5-8 s (shorts) or every beat (long-form); do not rewrite the content.
   - **Rewatch spikes** - retention rising = replays. Fix: repeat that moment earlier or make it the
     cold open; use it as the Short.
2. Rank the fixes by points recovered (cliff `lost_points`, hook `lost_points`), biggest first.
3. Give at most five changes for the next video and one test ("change only the first 10 s and compare").
4. Remind that one video is one sample; compare across several uploads before concluding.

## Output format

```
RETENTION READ (heuristic thresholds from this curve)
Hook: <n> points lost in <window>  [<verdict>]
Cliffs:
 1. <time>  -<n> pts  said: "<verbatim>"  -> hypothesis: ...  -> fix: ...
Slow slide: <n> pts/min -> <pacing note>
Rewatch: <time> +<n> pts -> <use it as ...>

NEXT VIDEO (max 5 changes, biggest first)
1. ...
TEST: change <one thing>, compare on the next upload.

Ship it, or change it?   (Vietnamese user: Đăng luôn hay sửa?)
```

## Pitfalls

- Reading a percent x-axis as seconds (pass `--duration`).
- Treating relative and absolute retention as the same; the script prefers the absolute column.
- Blaming content for a slide that is pacing, or the reverse.
- Inventing why people left; the curve says when, not why.
- Benchmarks from memory. None are encoded here.
- Concluding from a single video, or from a video with very few views.

## The gate

Nothing here changes a video or posts anything. This skill analyses and writes; a human decides
and edits. End every answer with the copy block and:

**Ship it, or change it?** (Vietnamese: **Đăng luôn hay sửa?**)
