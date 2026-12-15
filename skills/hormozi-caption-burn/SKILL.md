---
name: hormozi-caption-burn
description: Use when the user says "add captions", "burn captions", "Hormozi captions" or "put bouncing captions on this" for a finished vertical video: headless word-by-word burn-in with ffmpeg+libass. Not for editable NLE tracks or Remotion captions.
---
# Hormozi Caption Burn
Source: Mr-heka/meta-ads-workshop extras/video/hormozi-caption-burn (text-only recovery; clones blocked by risk check).
Adapted: never auto-install; check dependencies and ask first.
Scale 1080x1920 pixel values by 2/3 for 720x1280.
## When to use / When NOT to use
- Use: reel already cut/graded/mastered, captions last.
- Use: any talking-head/b-roll MP4 captioned headlessly, no editor open.
- Not: captions already inside a Remotion composition.
- Not: editable Premiere/Resolve caption track (burn-in is permanent).
## Outputs
- `<name>-captioned.mp4` yuv420p, audio stream-copied untouched.
- `<name>.ass` editable source; re-burn after hand edits without re-transcribing.
- `<name>.words.json` cached word timestamps.
## Dependencies (check, do not auto-install)
- openai-whisper `--word_timestamps True`, model small.en default.
- WhisperX optional for tighter forced alignment on fast speech.
- Pillow for real glyph-width measurement (soft dependency).
- ffmpeg WITH libass: probe `ffmpeg -filters | grep ass` first.
- Missing libass: stop and report the fix; never emit caption-less output silently.
- Heavy font Montserrat Black / Anton / Impact; check presence, fall back in order, say so.
- Free and local; no API credits, no watermark.
## Pipeline
1. Extract mono 16 kHz WAV.
2. Word timestamps via WhisperX or whisper; cache JSON.
3. Build karaoke .ass (rules below).
4. Burn: ass filter, libx264 crf 18, yuv420p, `-c:a copy`.
5. ffprobe read-back: dimensions/duration match source.
## ASS construction
- Chunks of 1-3 words; break on pauses >= 0.4 s.
- Each word its OWN positioned Dialogue line at a measured centre.
- No overflow: measure real glyph widths; wide chunks wrap to stacked rows.
- Single over-wide word scales down to fit; captions never clip.
- Per-word pop: move up a few percent, scale 70% -> 118% -> 100% in ~130 ms.
- Travelling highlight: spoken word takes accent and stays accent until next word.
- No mid-chunk revert to white.
- Position MarginV ~28% of height from bottom, clear of top/bottom 12%.
- Not face detection: raise MarginV if subject sits low, or reframe first.
## Locked preset
- Montserrat Black/Anton/Impact, all caps, ~7-8% of frame height.
- White fill, black outline 6-8, shadow 3-4 (scaled to canvas).
- Accent yellow #f7c204; green #02fb23 only for emphasis (numbers, claims).
- One pop colour per reel unless emphasis earns the second.
- ASS BGR: yellow &H0004C2F7, green &H0023FB02.
## Self-test
- Long-word fixture must wrap/scale inside safe band.
- Highlight fixture: accent travels, no white flash.
- Three frames at word changes: sync, position, muted phone legibility.
## Pitfalls
- Caption LAST on final-length, final-aspect cut.
- Keep mastered audio stream-copied; do not re-level here.
