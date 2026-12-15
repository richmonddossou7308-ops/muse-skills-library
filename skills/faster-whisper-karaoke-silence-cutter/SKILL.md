---
name: faster-whisper-karaoke-silence-cutter
description: Use when a vertical clip needs dead-air removal AND karaoke captions locally: faster-whisper timestamps, silence detection with breath padding, safe-zone ASS burn. Not for tight final cuts.
---
# Faster-Whisper Karaoke Silence Cutter
Source: rhinorescuejason-cpu/ai-video-agent-skills (MIT, Dec 2026, text-only recovery).
Local faster-whisper + FFmpeg; no account/credits/watermark; never overwrite original.
## When to use / When NOT to use
- Use: pauses over ~0.35 s plus word-by-word karaoke; cut first, caption tightened timeline.
- Not: tight final cut; intentional musical pauses; silent cloud upload.
## Prerequisites
- ffmpeg libass pre-check before planning burn; missing = report, no silent fallback.
- faster-whisper model matched to language/RAM; explicit language flag.
- Ask before installing/downloading anything.
## Step 1 transcribe
- word_timestamps and vad_filter on; keep word JSON.
- Fix names/numbers/prices against script before burning.
## Step 2 cut dead air
- silencedetect starting point noise=-35dB:d=0.35; tune to room tone/music bed.
- Pad kept segments 60-80 ms breath margin each side.
- Concatenate trim/atrim/concat; audition first three joins.
- Fixture check: injected pause removed, no clipped syllables.
- Re-time after cut: re-transcribe tightened file or remap word times.
- Sanity-check three word onsets by ear/frame.
## Step 3 karaoke ASS safe zone
- Chunks 1-4 words on pauses/phrases; travelling accent highlight.
- Sweet spot ~56-74% frame height on 9:16.
- Clear top ~14% header, bottom ~24% handle/caption, right rail.
- Scale proportionally for 720x1280.
- Bold sans white/thick outline; long words wrap/scale, never clip.
## Step 4 burn/verify
- ass filter, libx264, yuv420p, audio copied from tightened master.
- ffprobe duration = tightened cut, dimensions unchanged.
- Start/middle/end frames: highlight sync, UI clear, joins clean.
- Listen across every join for clicks/swallowed syllables.
## Threshold tuning
- Music bed: raise threshold or detect on voice stem.
- Quiet room: lower threshold protects soft word tails.
## Boundaries/handoff
- Versioned outputs, cut list kept, removed/final duration reported.
- Deliver MP4 + ASS + word JSON.
- Dramatic/musical silence: stop and ask.

## French voiceover specifics
- Elisions and liaisons: check chunk breaks do not orphan articles.
- Numbers spoken in French proofread digit by digit.
- Breath padding protects soft consonant onsets.
## Music bed handling
- Detect silence on voice stem when bed is continuous.
- Never cut musical beats that carry rhythm.
- Re-check loudness perception after tightening; do not re-level here.
## Failure recovery
- Joins clicking: increase padding, re-render from cut list.
- Words clipped: lower threshold, restore segment margins.
- Highlight drift: re-transcribe tightened file, do not offset-guess.
