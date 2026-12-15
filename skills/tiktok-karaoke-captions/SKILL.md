---
name: tiktok-karaoke-captions
description: Burn TikTok-style karaoke captions (per-word yellow highlight, ALL CAPS, bold sans) plus optional headline banner, offline. Use for script-aligned zero-typo subtitles. Not for pure transcription.
---
# TikTok Karaoke Captions
Source: chjm-ai/tiktok-karaoke-captions (text-only recovery; source YAML malformed, repaired).
Original mlx-whisper/Apple Silicon; on Linux use faster-whisper/WhisperX, same tiers.
Local/free default: no cloud backend or API key without explicit agreement.
## When to use / When NOT to use
- Use: subtitles on local video, per-word highlight, headline banner, script alignment.
- Not: streaming SRT with no file; translating SRT text; pure transcription.
## Three tiers
1. Pure auto-caption: video only, fastest, typos possible.
2. Script-aligned zero-typo: sequence matching maps script words to Whisper timestamps.
3. Full package: script + headline pill persistent at top.
- Tier 2 whenever script exists, especially French names/prices/phone numbers.
## Outputs
- SRT always, karaoke ASS, raw word JSON, captioned MP4.
## Mechanism
1. Extract 16 kHz mono WAV.
2. Transcribe word timestamps, language flag explicit (fr).
3. Align script words to timestamps when supplied.
4. Chunk 1-3 words at sentence/comma boundaries, max 4.
5. ASS events per chunk, current word yellow inline colour.
6. One ffmpeg burn: headline drawbox/drawtext + ASS filter, yuv420p, audio copied.
7. Check libass first; missing means stop/report, never silent caption-less output.
8. Never download tooling/models silently; warn on size first.
## Style defaults
- ALL CAPS bold sans, yellow active word, thick outline.
- Headline pill width-adaptive wrapping, heavy display font.
- Classic static mode available; keep-casing option for brands.
## Gotchas
- Wrong language flag makes gibberish alignment cannot rescue.
- Bottom-centre captions do not avoid faces: raise margin/check composition.
- Vertical lines ~16-20 visual characters, not 42, to avoid edge touch.
- Covers from uncaptioned original, never half-caption frames.
- Sparse speech can trigger model retries: pin model size.
- First run model download hundreds of MB: prefer small when bandwidth tight.
## Headline pill rules
- Title not caption: 2-6 words.
- Below top UI, clear of faces; shrink before 3 lines.
- Offers/prices/dates user-confirmed verbatim.
## Verify
- Start/middle/end frames: highlight = spoken word, UI/face clear.
- Script mode diff: burned text identical to script incl. numbers/names.
## Delivery
- Source dimensions (720x1280 here), yuv420p, audio copied.
- SRT/ASS/word JSON kept for corrections without re-transcription.

## French specifics
- Apostrophes/elisions kept inside chunk when possible.
- Accented capitals render in chosen font; test É À È.
- Phone numbers grouped as user confirmed.
## Brand styling
- Accent colour may follow brand; yellow default.
- Headline pill colours contrast-checked on brightest frame.
- One accent per video unless emphasis earns second.
