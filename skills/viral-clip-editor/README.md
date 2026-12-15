# Viral Clip Editor

**Repository:** [github.com/eligapris/viral-clip-editor-skill](https://github.com/eligapris/viral-clip-editor-skill)

An agent skill for **Cursor**, **Claude Code**, **Codex**, **Qwen Code**, and any skills-compatible agent. Turn long-form video into viral-ready vertical shorts (TikTok / Reels / Shorts) or a single stitched recap — transcript-first clip selection, smart crop, word-synced captions, and professional transitions.

**Skill id:** `viral-clip-editor`

---

## What it does

- **Download or local file:** YouTube, Twitter/X, and any yt-dlp-supported URL
- **Transcript-first editing:** clip timestamps from spoken content, not guessed from frames
- **Smart crop per clip:** motion tracking for talking heads; center-weighted for screen recordings
- **Burned-in captions:** word/phrase sync (`viral`, `clean`, `minimal`, `bold` styles)
- **Multi-clip or recap:** individual shorts and/or one joined highlight with fades
- **One-command pipeline:** `scripts/pipeline.py` orchestrates download → transcribe → crop → cut → caption → join

---

## Prerequisites

Check once per session (from `SKILL.md`):

```bash
yt-dlp --version 2>/dev/null || pip install --break-system-packages yt-dlp
python3 -c "import faster_whisper" 2>/dev/null || pip install --break-system-packages faster-whisper
python3 -c "import cv2" 2>/dev/null || pip install --break-system-packages opencv-python-headless
ffmpeg -version >/dev/null 2>&1 || echo "ERROR: ffmpeg not found"
fc-list | grep -i "dejavu" | grep -i bold   # caption font
```

| Component | Requirement |
|-----------|-------------|
| Agent | Cursor, Claude Code, Codex, Qwen Code, or any skills-compatible agent |
| ffmpeg | Cut, caption burn-in, join |
| faster-whisper | Transcription with word timestamps |
| OpenCV | Smart crop analysis |
| yt-dlp | URL downloads |

Clone the full repo when you need `scripts/` and `references/`. `npx skills add` installs agent instructions only.

---

## Installation

### Skills CLI (`npx skills`)

```bash
npx skills add eligapris/viral-clip-editor-skill -g -y \
  -a cursor -a claude-code -a qwen-code -a codex
```

| Flag | Purpose |
|------|---------|
| `-g` | Install globally (user-level, all projects) |
| `-y` | Skip confirmation prompts |
| `-a` | Target agents (pin the ones you use; omit to install to all detected agents) |

**Verify / update:**

```bash
npx skills check
npx skills update
```

> Prefer `npx skills add` (above). `npx skills find` may not show this skill until skills.sh indexes enough install telemetry.

### Git clone (includes scripts)

**Cursor**

```bash
git clone https://github.com/eligapris/viral-clip-editor-skill.git ~/.cursor/skills/viral-clip-editor
```

**Claude Code**

```bash
git clone https://github.com/eligapris/viral-clip-editor-skill.git ~/.claude/skills/viral-clip-editor
```

**Codex**

```bash
git clone https://github.com/eligapris/viral-clip-editor-skill.git ~/.codex/skills/viral-clip-editor
```

**Qwen Code**

```bash
git clone https://github.com/eligapris/viral-clip-editor-skill.git ~/.qwen/skills/viral-clip-editor
```

Directory name should be `viral-clip-editor` to match `SKILL.md` `name: viral-clip-editor`.

---

## Quick start (usage)

### 1. Ask your agent

```text
Turn this 30-min podcast into 5 viral vertical clips with captions
```

```text
Download this YouTube video and make a Shorts-ready recap
```

```text
Cut my screen recording into key moments — 9:16, burned-in captions
```

### 2. Full pipeline (one command)

From a local file:

```bash
python3 scripts/pipeline.py \
  --input /path/to/video.mp4 \
  --output-dir ./output \
  --num-clips 5 \
  --style viral \
  --join \
  --join-transition fade
```

From a URL:

```bash
python3 scripts/pipeline.py \
  --url "https://youtube.com/watch?v=..." \
  --output-dir ./output \
  --num-clips 5 \
  --style viral
```

### 3. Step-by-step (manual control)

```bash
# Download
python3 scripts/download.py --url "https://youtube.com/watch?v=..." --output ./work/source.mp4

# Transcribe (word-level timestamps)
python3 scripts/transcribe.py --input ./work/source.mp4 --output-dir ./work --model base.en

# Agent reads transcript → writes clip_plan.json (see SKILL.md scoring criteria)

# Smart crop per clip
python3 scripts/smart_crop.py --input ./work/source.mp4 --plan ./work/clip_plan.json --output ./work/crop_data.json

# Cut + caption each clip
python3 scripts/cut_and_caption.py --input ./work/source.mp4 --plan ./work/clip_plan.json \
  --crops ./work/crop_data.json --output-dir ./output --style viral

# Optional: stitch recap
python3 scripts/join_with_transitions.py --clips ./output/Clip*.mp4 \
  --output ./output/FinalRecap.mp4 --transition fade --transition-duration 0.5
```

Clip selection (`clip_plan.json`) is **agent judgment** — read `references/pipeline.md` for hook potential, information density, and crop strategy tables.

---

## Scripts

| Script | Purpose |
|--------|---------|
| `pipeline.py` | End-to-end orchestrator |
| `download.py` | yt-dlp download |
| `transcribe.py` | faster-whisper, word timestamps |
| `smart_crop.py` | Motion/content-aware crop regions |
| `cut_and_caption.py` | Extract clip + burned-in captions |
| `join_with_transitions.py` | Concat with fade / dip / hard cut |
| `convert_format.py` | Resolution/container conversion |

---

## Output defaults

- **Resolution:** 1080×1920 (9:16 vertical)
- **Container:** MP4 (H.264 + AAC)
- **Captions:** Burned-in for max platform compatibility
- **Clip length:** 15–60s sweet spot; first clip must hook

Details: [`references/pipeline.md`](references/pipeline.md) · [`SKILL.md`](SKILL.md)

---

## Story Cut Editor vs Viral Clip Editor

| | **Story Cut Editor** | **Viral Clip Editor** |
|--|----------------------|------------------------|
| Focus | One joined story / recap / clean full edit | Multiple viral shorts + optional join |
| Segment choice | Rubric + noise-vs-signal docs | Transcript scoring + clip_plan.json |
| Transcribe | Once, slice captions from master | faster-whisper per pipeline |
| Best for | Highlight reel, tighten full talk | TikTok/Reels clip pack |

Install both if you want highlight **and** standalone clip workflows.

---

## Limitations

- Videos over ~2 hours may need segmented transcription
- Low audio quality reduces Whisper accuracy
- Screen recordings with no speech need visual analysis instead
- Process long clips one at a time to avoid OOM from caption filters
- yt-dlp site support varies — `yt-dlp --list-extractors`

---

## License

MIT (see `SKILL.md` frontmatter). Part of the eligapris agent skills collection — Cursor · Claude Code · Codex · Qwen Code.
