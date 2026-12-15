# Viral Clip Editor — Pipeline Architecture

## Overview

The pipeline transforms any long-form video into short, viral-ready clips. Every decision
is driven by the spoken content (via Whisper transcript), not by guessing from visual frames.

## Pipeline Steps

### 1. Source Acquisition

**Local file:** Use directly. Support MP4, MKV, WebM, AVI, MOV.
**URL (yt-dlp):** Downloads best quality MP4. Supports YouTube, Twitter/X, TikTok, and 1000+ sites.

### 2. Transcription (Whisper)

- Extract audio as 16kHz mono WAV via ffmpeg
- Run faster-whisper (base.en model) with VAD filtering
- Output: `transcript.json` with word-level timestamps
- VAD (voice activity detection) skips silence, improving accuracy

**Model selection:**
| Model | Speed | Accuracy | Use case |
|-------|-------|----------|----------|
| tiny.en | Fastest | Lower | Quick tests, very clear audio |
| base.en | Fast | Good | Default for most content |
| small.en | Medium | Better | Noisy audio, accents |
| medium.en | Slow | Best | Critical accuracy needed |

### 3. Transcript Analysis → Clip Selection

This is the most important step. The model reads the transcript and decides what to keep.

**Scoring criteria (5 dimensions):**

1. **Hook potential (0-10):** Does this segment grab attention in the first 3 seconds?
   - Pattern interrupts ("You won't believe...")
   - Provocative statements
   - Questions that create curiosity gaps
   - "Stop scrolling" moments

2. **Information density (0-10):** How much value is packed per second?
   - Concrete facts vs. filler words
   - Actionable takeaways
   - Novel information (not repetition)

3. **Emotional resonance (0-10):** Does it create a feeling?
   - Surprise / revelation
   - Humor
   - Urgency / FOMO
   - Story / narrative arc
   - Relatability (viewer sees themselves in it)

4. **Self-contained (0-10):** Can this segment stand alone?
   - Does it have its own beginning, middle, end?
   - Would a viewer who starts here understand what's happening?
   - Or does it require context from earlier in the video?

5. **Visual action (0-10):** Is something happening on screen?
   - Demo / product walkthrough
   - Screen recording showing results
   - Physical action (pointing, demonstrating)
   - vs. static talking head

**Composite score = weighted average:**
- For individual clips: hook×1.5 + info×1.0 + emotion×1.2 + contained×1.0 + visual×0.8
- For first clip specifically: hook×2.0 + info×0.8 + emotion×1.0 + contained×1.2 + visual×1.0

**Clip plan output format:**
```json
[
  {
    "clip_num": 1,
    "name": "hook_problem",
    "label": "The Problem Hook",
    "start": 1.4,
    "end": 27.8,
    "reason": "Pattern-interrupt: relatable pain point that stops scrolling",
    "words": [
      {"word": "Okay,", "start": 1.4, "end": 1.8, "prob": 0.95}
    ]
  }
]
```

### 4. Smart Crop Analysis (OpenCV)

**Why smart crop matters:**
A blind center-crop on a 1280×720 video to 405×720 often cuts off the presenter's face,
misses the demo action, or shows empty space. The crop must follow where the viewer's
attention should be.

**Three methods:**

**Motion tracking (default for talking head content):**
- Frame differencing between consecutive frames
- Accumulate motion per horizontal column
- Smooth with Gaussian kernel
- Find peak — that's where the presenter/action is
- Weighted window around peak for stability (avoids jitter)

**Center-weighted (for screen recordings):**
- Screen content (articles, dashboards, code) is usually center-aligned
- A center crop preserves the most readable content
- Use when auto-detection identifies screen recording (low overall motion, high color uniformity)

**Auto-detection logic:**
```
avg_motion_per_column < 15 AND color_variance > 5  →  screen recording → center
otherwise  →  talking head / mixed  →  motion tracking
```

**Per-clip analysis:**
Each clip is analyzed independently. The presenter might be on the right during the
introduction but the demo might be center-left during the walkthrough. A single global
crop position would fail for at least one segment.

### 5. Clip Extraction + Captioning (ffmpeg)

**Crop + Scale:**
```
source (1280×720) → crop to (405×720) at smart x-position → scale to (1080×1920)
```

**Caption system:**
- Group transcript words into phrases (~45 chars per line)
- Display 2 phrases at a time (current + next)
- Current phrase: accent color (gold/cyan depending on style)
- Next phrase: white/gray
- Semi-transparent dark backdrop (55% opacity, 300px tall)
- Drop shadow for text legibility

**Why phrase-based (not word-by-word):**
Word-by-word highlighting requires one drawtext filter per word per state = hundreds of
ffmpeg filters. This causes OOM on long clips. Phrase-based (2-line pages) achieves
nearly the same visual effect with ~10-15 filters per clip.

**Memory management:**
- Process clips one at a time
- Force garbage collection between clips
- Use `-threads 1` to limit memory
- Ultrafast preset to minimize buffer size

### 6. Joining with Transitions (optional)

For creating a single "recap" video from all clips:
- **fade:** Quick crossfade (0.5s) — professional, subtle
- **dip_black:** Brief black — dramatic, good for contrast between topics
- **dip_white:** Brief white flash — energetic, good for comedic content
- **wipe_left / slide_left:** Directional — good for sequential stories
- **none:** Hard cut — fastest, no re-encode

## Decision Flowchart

```
Input video
    │
    ├─ Is it a URL? ──→ yt-dlp download ──→ MP4 file
    │
    ├─ Extract audio (ffmpeg) ──→ 16kHz WAV
    │
    ├─ Transcribe (faster-whisper) ──→ transcript.json
    │
    ├─ Model analyzes transcript ──→ clip_plan.json
    │   (score segments, pick top N)
    │
    ├─ OpenCV crop analysis ──→ crop_data.json
    │   (motion tracking per clip)
    │
    ├─ ffmpeg: crop + scale + captions ──→ individual clips
    │
    └─ (optional) ffmpeg: xfade join ──→ recap video
```

## Common Pitfalls

1. **Don't guess timestamps from frames.** Always use the transcript. Visual frame
   analysis cannot tell you what's being said or when the punchline lands.

2. **Don't use a global crop position.** The interesting area shifts throughout a video.
   Analyze each clip's time range independently.

3. **Don't overlay text on the top of the video.** Viewers hate unexpected overlays.
   Captions go at the bottom, behind a semi-transparent backdrop.

4. **Don't make clips too long.** 15-60 seconds is the viral sweet spot. Longer clips
   lose viewers. If a segment is 90 seconds, find the best 45-second sub-section.

5. **Don't ignore audio quality.** If Whisper's confidence is low (< 0.6) for a segment,
   the captions will be wrong. Flag these segments and consider excluding them.

6. **Don't re-encode unnecessarily.** When joining with `--transition none`, use
   stream copy (`-c copy`) to avoid quality loss and save time.

## Caption Style Reference

| Style | Font Size | Active Color | Backdrop | Use Case |
|-------|-----------|-------------|----------|----------|
| viral | 40pt | Gold (#FFD700) | 55% black, 300px | TikTok/Reels (default) |
| clean | 36pt | White | 40% black, 250px | Professional/LiinkedIn |
| minimal | 34pt | White | 30% black, 220px | Documentary/subtle |
| bold | 46pt | Cyan (#00E5FF) | 65% black, 340px | High-energy/YouTube |