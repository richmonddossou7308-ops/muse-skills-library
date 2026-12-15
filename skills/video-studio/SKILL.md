---
name: video-studio
description: Make short films, explainers, teasers and animated charts the way previz studios do — lock story, timing and framing in a free code animatic, then spend on generated footage only for approved shots. Pack of 4 sub-skills: video-director, video-beat-board, video-animatic, video-conform.
---

# Video Studio

Make short films, explainers, teasers and animated charts the way previz studios do: lock story, timing and framing in a free code animatic, then spend on generated footage only for the shots you approved.

```
brief ──► beats ──► code animatic ──► review ──► (optional) AI shot upgrades ──► conform ──► MP4 + captions
```

## Sub-skills

| Skill | Does |
|---|---|
| `skills/video-director/` | Orchestrates the pipeline; derives aspect and VO word budget; asks open questions; refuses out-of-scope briefs and AI likeness without consent |
| `skills/video-beat-board/` | Times beats (150 wpm VO, 180 wpm reading) and refuses a script that does not fit, naming the words to cut; emits `scene.v1` |
| `skills/video-animatic/` | Compiles `scene.v1` to a seekable HTML animatic, renders it frame-exact with Playwright, blocks unreadable or flashing cuts, builds the provider-neutral upgrade manifest |
| `skills/video-conform/` | Mixes VO and music, normalizes loudness (AES TD1008 / EBU R 128), writes or burns captions, QC-checks the MP4 |

Read each sub-skill's own `SKILL.md` before using it. Full method: see `README.md`.

## Requirements

- Python 3.9+ (stdlib only in every script)
- Playwright (Python or Node) with Chromium, for rendering frames
- ffmpeg, for encoding and conform

## Generated footage

Release 1 makes every film without any generation service. Shots marked `upgrade: true` stay greybox placeholders until you choose to upgrade them. Upgrades use a video-generation MCP you connected, under your account and credits — price shown per shot against the brief's budget, and only after your yes. Never spend credits without explicit approval.
