---
name: video-caption-designer
description: Use when applying animated CSS/JS caption presets (Hormozi, MrBeast, Cyberpunk Neon, Clean Minimalist) to 9:16 vertical video with headless Chrome. Not for static subtitles or raw 16:9.
---
# Video Caption Designer
Source: LuckyAnggara/lucky-me-clipper .agents/skills/video-caption-designer (text-only recovery).
Original calls a video-reframer MCP; without it, reproduce presets with headless Chrome + FFmpeg.
Local path needs no account/credits; local Whisper word JSON replaces cloud transcription.
## When to use / When NOT to use
- Use: kinetic captions on finished 9:16 clips.
- Not: static subtitles; raw 16:9 before reframing; editable tracks.
## Presets
- hormozi: bold yellow #FFE600 uppercase, thick black stroke, scale(1.22) pop. Business/podcast/high-energy.
- mrbeast: Impact comic, -4 degree tilt, cyan #00F0FF pop, comic shadow + shake. Storytelling/youth.
- cyberpunk: cyan/magenta neon pulse glow, uppercase futuristic. Gaming/AI/tech.
- minimal: clean sans, dark rounded pill behind active words. Relaxed podcast/tutorial.
- Scale stroke/shadow to canvas: reference 1080x1920, use 2/3 at 720x1280.
## Inputs first
1. Clean rendered vertical video, no captions burned yet.
2. Isolated audio OR transcript JSON with per-word start/end.
3. Chosen preset: ask with four options, hormozi recommended, when taste undecided.
4. Show a short sample before full render if user hesitates.
## Workflow
1. Inspect words: language, names, numbers; fix errors before rendering.
2. Chunk 1-4 words on pauses/phrase boundaries.
3. Render chunk frames/transparent overlay at video frame rate, active word styled.
4. Composite with FFmpeg, audio timing untouched, yuv420p, source dimensions.
5. Audit frames at word changes: sync, safe zone, muted phone legibility.
## Safe zone and sync
- Margin ~380px at 1080x1920 (~253px at 720x1280) above TikTok/Shorts UI.
- Exact word timestamps only; never split a line evenly to fake timing.
- Centre captions; keep right action rail clear.
## Fast re-styling loop
- Style change request: reuse clean video + saved transcript.
- Re-render caption layer only with new preset.
- Deliver beside old file, preset in filename.
## Typography floors
- If shrinking below phone-legible floor, split chunk instead.
- Stroke/shadow must separate text on brightest frame; test that frame.
- One accent colour unless emphasis earns a second; brand colours override.
## Quality checks
- No overflow; long words shrink or wrap.
- Effect visible, text readable muted in sunlight at grid size.
- Audio unchanged: duration/stream identical, no desync start/middle/end.
## Handoff
- Captioned MP4, preset name, transcript JSON, sample frame per preset tried.

## Preset selection guide
- Business/podcast energy: hormozi.
- Youth/storytelling: mrbeast, watch tilt readability.
- Tech/gaming: cyberpunk, check glow contrast on bright frames.
- Calm/tutorial: minimal pill.
## Accessibility guardrails
- Flashing/pulse effects stay under safety thresholds.
- Colour never sole carrier of emphasis meaning.
- Sidecar SRT delivered beside burned MP4 when requested.
