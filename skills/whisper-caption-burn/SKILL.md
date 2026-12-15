---
name: whisper-caption-burn
description: Generate word-level Whisper captions as animated TikTok/Reels karaoke subtitles, burn in or soft-mux. Use for "add TikTok captions", "burn subtitles into my reel", "word-by-word captions". Not for plain transcripts or reframing.
---
# Whisper Caption Burn
Source: sebduffy-prog/SebDuffy skills/media/whisper-caption-burn (2026-07-09, text-only recovery).
Adapted Linux + 720x1280 (font ~64, margin-v ~200). Local, no cloud, no watermark.
## When to use / When NOT to use
- Use: spoken word lights up on talking-head/vertical explainer.
- Use: styled .ass with brand colours; soft-mux for delivery/QC.
- Not: plain transcript/SRT upload; reframing (do first); silence cutting (do before).
## Prerequisites (check, ask before installing)
- ffmpeg with libass: verify ass/subtitles filters exist.
- faster-whisper (CTranslate2, CPU-friendly, word timestamps).
- Optional WhisperX wav2vec2 alignment under ~100 ms when pop drifts.
- Heavy font installed or fontsdir passed to ffmpeg.
## Recipe A faster-whisper
```python
from faster_whisper import WhisperModel
model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe(video, word_timestamps=True, vad_filter=True)
words = [{"word": w.word, "start": w.start, "end": w.end} for seg in segments for w in seg.words]
```
- vad_filter drops silence so timestamps do not drift.
- Larger model for accuracy if RAM allows; int8 stays CPU-viable.
- Set language explicitly for French; never rely on auto-detect for short clips.
## Recipe A' WhisperX
- Use when faster-whisper word times wobble on fast delivery.
- Same segments/words JSON shape out.
## Recipe B word JSON to karaoke .ass
- One Dialogue event per word rendering the whole chunk.
- Max 4 words per chunk; break on gap > 0.6 s.
- Spoken word scaled up via fscx/fscy settling, accent-coloured.
- More reliable than karaoke timing tags.
- Colours ASS BGR &HAABBGGRR; warm yellow accent &H0000E0FF.
- White base + black outline reads on any footage.
- MarginV 15-25% up from bottom, above platform UI.
## Recipe C burn in (social default)
- `ffmpeg -i in.mp4 -vf "ass=captions.ass" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy out.mp4`
- Use ass= filter, not subtitles= (which flattens animation).
- Escape spaces/colons in filter paths or use bare basename.
## Recipe D soft-mux
- ASS track selectable, or SRT as mov_text (loses animation).
- Social platforms strip sidecars: burn in for TikTok/Reels/Shorts.
## Verify
- ffprobe: re-encoded stream or Subtitle stream present.
- Frames at 3 word changes: highlight matches audio, clear of UI.
- Word/chunk counts match word JSON.
## Pitfalls
- No timestamps: word_timestamps forgotten.
- Drift: WhisperX. Font ignored: missing font/libass.
- Colour cast: missing yuv420p. Behind UI: raise MarginV.
- Caption last, after every timing-changing edit.

## French specifics
- Language fr explicit; accents in ASS UTF-8.
- Elisions chunked with following word when possible.
- Prices/phone numbers proofread against script.
## Brand styling
- Accent colour from brand palette, contrast-checked.
- Font licence for embedding/burn-in verified.
