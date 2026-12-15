---
name: dpf-audio-pro
description: >
  Professional audio editing, repair, mastering, and stems separation via the
  audaMcp MCP server. Use whenever the user wants to clean up audio (remove
  noise, reverb, echo, clicks, clips, silence), isolate or separate stems
  (vocals, drums, bass), master a track for Spotify/Apple/YouTube/Podcast/EBU
  targets, or run any audio post-production workflow. Trigger on phrases like
  "clean up this audio", "remove noise/hiss/reverb/echo", "master this track",
  "isolate vocals", "make a karaoke version", "separate stems", "fix clipping",
  "remove silence", "normalize loudness", "podcast post-production", "restore
  this recording", or any mention of LUFS, mastering, or Demucs — even when
  the user doesn't explicitly name a tool.
---

# dpf-audio-pro — Audio Post-Production Skill

## Overview

Gives the agent professional audio editing capabilities through the **audaMcp**
MCP server. 36 tools covering analysis, repair, stem separation, mastering,
format conversion, and an optional Audacity 3.x bridge. All processing is
local — no cloud, no API keys.

## Architecture

```
dpf-audio-pro/
├── SKILL.md                    # This file
├── REFERENCE.md                # Full tool catalog (31 tools)
├── audacity_bridge.py          # Standalone Audacity mod-script-pipe client
├── scripts/
│   └── install_audaMCP.py      # Installer for the audaMCP server
├── install.bat                 # Windows quick-install
├── install.sh                  # macOS/Linux quick-install
├── package.json                # Skill metadata
└── README.md                   # Human-readable docs
```

## Prerequisites

Before using this skill, the audaMCP server must be installed and registered
with the agent's MCP client. The agent should check or run the installer:

```bash
# Check if audaMcp is already available
python -c "from audamcp.server import mcp; print('audaMcp available')" 2>/dev/null

# If not, install it
pip install audamcp          # core (~10 MB, no torch)
pip install audamcp[ml]      # + Demucs stem separation (~1.3 GB)

# Or use the bundled installer
python scripts/install_audaMCP.py
```

If the MCP server is registered, the agent should call `auda_health` first in
any session to discover which tools are actually available on this machine.

## Core Workflows

### 1. Podcast / Interview Cleanup

**Goal:** Remove noise, reverb, silence, and normalize for publishing.

```
Step 1: auda_health — check what's available
Step 2: auda_analyze input.wav — baseline metrics
Step 3: auda_reduce_noise input.wav -o clean.wav --algorithm spectral --strength 0.85
Step 4: auda_dereverb clean.wav -o dry.wav (if room reverb present)
Step 5: auda_remove_silence dry.wav -o tight.wav --threshold_db -40 --min_silence_s 0.5
Step 6: auda_compressor tight.wav -o comp.wav --threshold_db -18 --ratio 2.5
Step 7: auda_master comp.wav -o final.wav --target podcast
Step 8: auda_analyze final.wav — verify metrics
```

**Key decisions:**
- Use `spectral` denoise for steady noise (hiss, hum); use `deepfilternet` for
  non-stationary noise (traffic, room tone) — requires `pip install audamcp[ml-dfn]`
- `dereverb` vs `deecho`: use `dereverb` for full room removal, `deecho` for
  just long reflections while keeping the dry attack
- Podcast target = -16 LUFS (Apple/Spotify podcast standard)
- `min_silence_s=0.5` keeps natural pacing; lower for tighter cuts

### 2. Music Mastering

**Goal:** Master a mix for a specific platform.

```
Step 1: auda_analyze mix.wav — check LUFS, true peak, spectral balance
Step 2: auda_master mix.wav -o mastered.wav --target spotify
         (or apple, youtube, podcast, ebu, cd, neutral, or numeric like -14.0)
Step 3: auda_analyze mastered.wav — verify target hit
```

**Platform targets:**
| Target | LUFS | True Peak |
|--------|------|-----------|
| Spotify | -14 | -1.0 |
| Apple Music | -16 | -1.0 |
| YouTube | -14 | -1.0 |
| Podcast | -16 | -1.0 |
| EBU R128 | -23 | -1.0 |
| ATSC A/85 | -24 | -2.0 |
| CD | -9 | -0.2 |
| Neutral | -18 | -1.0 |

**Advanced mastering (fine-tune the chain):**
```
auda_eq mix.wav -o eq.wav --highpass 30 --low-shelf-db 2 --high-shelf-db -1
auda_compressor eq.wav -o comp.wav --threshold_db -18 --ratio 2.5 --attack 15 --release 180
auda_stereo_widen comp.wav -o wide.wav --width 1.15
auda_limiter wide.wav -o limited.wav --ceiling_db -1.0
auda_loudness_normalize limited.wav -o final.wav --target spotify
```

### 3. Vocal Isolation / Karaoke

**Goal:** Extract vocals or create a backing track.

```
Step 1: auda_health — confirm Demucs is installed
Step 2: auda_isolate_vocals song.wav -o vocals.wav
         OR auda_karaoke song.wav -o backing.wav
         OR auda_separate_stems song.wav -o stems_dir/ (all 4 stems)
```

**Models:**
- `htdemucs` (default): 4 stems — drums, bass, other, vocals
- `htdemucs_ft`: fine-tuned, higher quality on music
- `htdemucs_6s`: 6 stems — adds piano + guitar

**After separation, recombine with custom gains:**
```
auda_mix stems_dir/vocals.wav stems_dir/drums.wav -o remix.wav --gains 1.0,0.7
```

### 4. Vinyl / Tape Restoration

**Goal:** Fix clicks, pops, crackle, and hiss from analog transfers.

```
Step 1: auda_analyze vinyl_transfer.wav — check for clipping, noise floor
Step 2: auda_declick vinyl_transfer.wav -o declicked.wav --threshold_db -30
Step 3: auda_decrackle declicked.wav -o decrackled.wav --strength 0.5
Step 4: auda_declip decrackled.wav -o declipped.wav (if clipping detected)
Step 5: auda_reduce_noise declipped.wav -o clean.wav --algorithm spectral --strength 0.7
Step 6: auda_compressor clean.wav -o comp.wav --threshold_db -16 --ratio 2.0
Step 7: auda_master comp.wav -o final.wav --target cd
```

### 5. Dialog / Voice Restoration

**Goal:** Clean up interview/voice recording with minimal artifacts.

```
Step 1: auda_reduce_noise input.wav -o clean.wav --algorithm deepfilternet
         (best for speech + non-stationary noise; needs audamcp[ml-dfn])
Step 2: auda_dereverb clean.wav -o dry.wav --preset deecho (lighter)
Step 3: auda_eq dry.wav -o eq.wav --highpass 80 --peak_db 1.5 --peak_hz 3000
Step 4: auda_compressor eq.wav -o comp.wav --threshold_db -20 --ratio 2.0
Step 5: auda_loudness_normalize comp.wav -o final.wav --target podcast
```

### 6. Loudness Normalization (Batch)

**Goal:** Normalize multiple files to a consistent level.

```
# Per file
auda_loudness_normalize file1.wav -o file1_norm.wav --target spotify
auda_loudness_normalize file2.wav -o file2_norm.wav --target spotify

# Or use peak normalization for simpler cases
auda_peak_normalize file.wav -o norm.wav --target_db -1.0
```

### 7. Format Conversion / Export

```
auda_convert input.wav output.mp3 --sample-rate 48000 --channels 1 --bitrate 192k
auda_convert input.wav output.flac  # lossless, default sample rate
```

### 8. Silence Editing

```
# Remove all silence (head, tail, internal gaps)
auda_remove_silence input.wav -o tight.wav

# Trim only leading/trailing silence
auda_trim_silence input.wav -o trimmed.wav

# Split into clips at silence boundaries
auda_split_on_silence long_recording.wav -o clips_dir/ --min_silence_s 1.0
```

### 9. Creative Audio Shaping

```
# EQ sweep to find problem frequencies
auda_eq input.wav -o eq.wav --peak_db 6 --peak_hz 2000 --peak_q 0.5

# Add room ambience
auda_reverb_add input.wav -o wet.wav --room_size 0.4 --wet_level 0.25

# Speed change (with pitch preservation)
auda_speed input.wav -o fast.wav --factor 1.2 --preserve_pitch

# Crossfade two files
auda fade intro.wav -o intro_faded.wav --fade_out_s 2
auda fade body.wav -o body_faded.wav --fade_in_s 2
auda concat intro_faded.wav body_faded.wav -o merged.wav
```

### 10. Audacity Bridge (3.x only)

**Goal:** Control Audacity remotely via mod-script-pipe.

```python
# Via MCP tools
auda_audacity_status()  # check connection
auda_audacity_import("/path/to/file.wav")
auda_audacity_do("LoudnessNormalization", "Level=-14")
auda_audacity_export("/path/to/output.wav")
auda_audacity_apply_master(target="spotify")

# Or use the standalone bridge script directly
python audacity_bridge.py status
python audacity_bridge.py send "LoudnessNormalization" "Level=-14"
python audacity_bridge.py import "C:\path\to\file.wav"
python audacity_bridge.py export "C:\path\to\output.wav"
```

## Tool Selection Guide

| Problem | Tool | Notes |
|---------|------|-------|
| Steady background noise (hiss, hum, AC) | `auda_reduce_noise --algorithm spectral` | Adjustable strength 0–1 |
| Non-stationary noise (traffic, room) | `auda_reduce_noise --algorithm deepfilternet` | Needs `audamcp[ml-dfn]` |
| Room reverb / echo | `auda_dereverb` | Full removal |
| Slap-back / long reflections only | `auda_deecho` | Lighter, preserves attack |
| Clicks / pops (vinyl) | `auda_declick` | Median filter interpolation |
| Clipped peaks | `auda_declip` | Cubic interpolation |
| Light crackle | `auda_decrackle` | Short median blend |
| Head/tail silence | `auda_trim_silence` | Non-destructive to internal pacing |
| All silence (internal too) | `auda_remove_silence` | Keeps short padding |
| Split at silence | `auda_split_on_silence` | One file per clip |
| Isolate vocals | `auda_isolate_vocals` | Demucs, needs `audamcp[ml]` |
| Karaoke backing | `auda_karaoke` | Everything except vocals |
| Separate all stems | `auda_separate_stems` | 4 or 6 stems |
| Full mastering chain | `auda_master` | EQ → compress → widen → limit → normalize |
| LUFS normalization only | `auda_loudness_normalize` | Single gain offset |
| Peak normalization | `auda_peak_normalize` | Sample-peak based |
| Format conversion | `auda_convert` | Via ffmpeg |
| Trim to time range | `auda_trim` | start_s, end_s |
| Fade in/out | `auda_fade` | linear, log, or S-curve |
| Concatenate files | `auda_concat` | Optional gap between clips |
| Mix tracks | `auda_mix` | Per-track gains |
| Change speed | `auda_speed` | Pitch-preserved option |
| Add reverb | `auda_reverb_add` | Room/plate/hall |

## Metric Verification Pattern

Every processing tool returns `metrics_before` and `metrics_after`. The agent
should always:

1. Call `auda_analyze` before processing to establish a baseline
2. Call `auda_analyze` on the output to verify the change landed
3. Compare LUFS, true peak, RMS, and spectral centroid before/after

If the output metrics don't match expectations, adjust parameters and retry.
Common issues:
- Over-normalized (LUFS too high) → lower `--target` value
- Clipping after processing → add `auda_limiter --ceiling_db -1.0`
- Artifacts from denoise → lower `--strength` (try 0.7 instead of 0.85)
- Demucs OOM → pass `--device cpu` to force CPU processing

## Failure Modes

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: demucs` | ML deps not installed | `pip install audamcp[ml]` |
| `ModuleNotFoundError: deepfilternet` | DFN not installed | `pip install audamcp[ml-dfn]` |
| CUDA OOM | GPU VRAM too small | Pass `device="cpu"` or use shorter segments |
| Audacity bridge unreachable | mod-script-pipe disabled | Enable in Audacity 3.x: Edit → Preferences → Modules |
| `ffmpeg not found` | ffmpeg not in PATH | Install ffmpeg, add to system PATH |
| Clipping in output | Gain too high | Add `auda_limiter` as final step |
| Artifacts from denoise | Strength too high | Lower `--strength` to 0.6–0.7 |

## Reference

See `REFERENCE.md` in this skill directory for the complete tool catalog with
all parameters, defaults, and return schemas.
