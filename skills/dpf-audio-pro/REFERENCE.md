# audaMcp Tool Reference

Complete catalog of 36 MCP tools. All tools return a JSON envelope:

```json
{
  "ok": true,
  "tool": "auda_<name>",
  "input": "<path>",
  "output": "<path>",
  "processing_seconds": 1.23,
  "device": "cpu|cuda|mps",
  "metrics_before": { ... },
  "metrics_after": { ... },
  "extra": { ... }
}
```

Error responses: `{"ok": false, "tool": "...", "error": {"message": "...", "type": "...", "traceback": "..."}}`

---

## Discovery & Analysis

### `auda_health()`

Report installed components, device, and Audacity-pipe reachability. **Always call this first.**

Returns:
```json
{
  "installed_libs": {
    "torch": "2.x.x | MISSING",
    "demucs": "4.x | MISSING",
    "deepfilternet": "0.x | MISSING",
    "pedalboard": "0.9.x | MISSING",
    "librosa": "0.10.x | MISSING"
  },
  "device": {
    "resolved": "cuda|cpu|mps",
    "cuda_available": true,
    "vram_total_mb": 4096,
    "vram_free_mb": 3200,
    "reason": "CUDA available with 3200 MB free VRAM"
  },
  "audacity_bridge": {
    "reachable": true
  }
}
```

---

### `auda_analyze(input: str)`

Full signal analysis. Returns numeric metrics + qualitative read.

Returns:
```json
{
  "analysis": {
    "lufs_integrated": -14.2,
    "true_peak_db": -0.8,
    "lra_lu": 8.5,
    "rms_db": -18.3,
    "peak_db": -0.5,
    "dynamic_range_lra": 8.5,
    "bpm": 120.0,
    "spectral_centroid_hz": 2800,
    "spectral_flatness": 0.15,
    "dc_offset": 0.001,
    "read": "no obvious issues"
  }
}
```

Qualitative `read` values: "very loud (likely over-compressed)", "quiet (needs normalization for most platforms)", "clipping risk at true peak", "bright/treble-heavy", "dark/muffled".

---

### `auda_probe(input: str)`

Raw ffprobe metadata dump.

Returns:
```json
{
  "probe": {
    "format": "wav",
    "codec": "pcm_s16le",
    "sample_rate": 44100,
    "channels": 2,
    "duration_s": 180.5,
    "bitrate_bps": 1411200,
    "tags": {}
  }
}
```

---

## Repair & Cleanup

### `auda_reduce_noise(input, output?, algorithm?, strength?, noise_profile_path?, device?)`

Reduce background noise.

| Param | Default | Notes |
|-------|---------|-------|
| `algorithm` | `"spectral"` | `"spectral"` (noisereduce) or `"deepfilternet"` / `"df"` |
| `strength` | `0.85` | 0–1; raise cautiously on music (artifacts above ~0.9) |
| `noise_profile_path` | `None` | Path to pure-noise snippet for spectral learning |
| `device` | `"auto"` | `"auto"`, `"cpu"`, `"cuda"`, `"mps"` |

Returns: `metrics_before` / `metrics_after` + `{"denoise": {"algorithm": "spectral"}}`.

---

### `auda_dereverb(input, output?, preset?, device?)`

Remove room reverb via bs_roformer model.

| Param | Default | Notes |
|-------|---------|-------|
| `preset` | `"dereverb"` | `"dereverb"` (full removal) or `"deecho"` (long reflections only) |
| `device` | `"auto"` | Requires `audamcp[ml]` |

---

### `auda_deecho(input, output?, device?)`

Convenience wrapper: `auda_dereverb` with `preset="deecho"`.

---

### `auda_declick(input, output?, threshold_db?, median_window?)`

Remove clicks/pops via median-filter interpolation.

| Param | Default | Notes |
|-------|---------|-------|
| `threshold_db` | `-30.0` | Threshold for click detection |
| `median_window` | `11` | Window size for median filter |

---

### `auda_declip(input, output?, ceiling_db?)`

Reconstruct clipped samples via cubic interpolation.

| Param | Default | Notes |
|-------|---------|-------|
| `ceiling_db` | `-0.2` | Assumed clipping ceiling |

---

### `auda_decrackle(input, output?, strength?)`

Light crackle reduction via short median-filter blend.

| Param | Default | Notes |
|-------|---------|-------|
| `strength` | `0.5` | 0–1 blend factor |

---

## Silence Handling

### `auda_remove_silence(input, output?, threshold_db?, min_silence_s?, keep_padding_s?)`

Cut head, tail, AND internal silent gaps.

| Param | Default | Notes |
|-------|---------|-------|
| `threshold_db` | `-40.0` | RMS in dBFS |
| `min_silence_s` | `0.5` | Minimum gap duration to qualify |
| `keep_padding_s` | `0.05` | Padding kept each side of cuts |

Returns: `duration_before_s`, `duration_after_s`, `removed_s`.

---

### `auda_trim_silence(input, output?, threshold_db?, min_silence_s?)`

Cut leading + trailing silence only.

| Param | Default | Notes |
|-------|---------|-------|
| `threshold_db` | `-40.0` | RMS in dBFS |
| `min_silence_s` | `0.5` | Minimum silence duration |

---

### `auda_split_on_silence(input, output_dir, threshold_db?, min_silence_s?, stem_name?, output_format?)`

Segment audio at silence gaps → one file per non-silent clip.

| Param | Default | Notes |
|-------|---------|-------|
| `output_dir` | (required) | Directory for clips |
| `threshold_db` | `-40.0` | RMS in dBFS |
| `min_silence_s` | `0.5` | Minimum gap to split on |
| `stem_name` | input filename stem | Prefix for clip filenames |
| `output_format` | `"wav"` | Output format |

Returns: `{"clips": ["path1.wav", ...], "count": 5}`.

---

## Stems & Separation (Demucs)

Requires `pip install audamcp[ml]`.

### `auda_separate_stems(input, output_dir, model?, device?, output_format?)`

Separate into stems with Demucs.

| Param | Default | Notes |
|-------|---------|-------|
| `model` | `"htdemucs"` | `"htdemucs"` (4 stems), `"htdemucs_ft"` (fine-tuned), `"htdemucs_6s"` (6 stems) |
| `device` | `"auto"` | Long files auto-segmented on small GPUs |
| `output_format` | `"wav"` | Output format |

Returns: `{"model": "htdemucs", "stems": {"drums": "path", "bass": "path", "other": "path", "vocals": "path"}}`.

---

### `auda_isolate_vocals(input, output?, model?, device?)`

Convenience: Demucs → keep only vocals.

---

### `auda_karaoke(input, output?, model?, device?)`

Convenience: produce backing track (everything except vocals).

---

### `auda_isolate_drums(input, output?, model?, device?)`

Convenience: isolate drums stem.

---

### `auda_isolate_bass(input, output?, model?, device?)`

Convenience: isolate bass stem.

---

## Mastering & Dynamics

### `auda_master(input, output?, target?, highpass_hz?, low_shelf_db?, high_shelf_db?, peak_db?, comp_threshold_db?, comp_ratio?, stereo_width?, ceiling_db?)`

Full mastering chain: EQ → compress → widen → limit → loudness-normalize → limit.

| Param | Default | Notes |
|-------|---------|-------|
| `target` | `"spotify"` | `"spotify"` (-14), `"apple"` (-16), `"youtube"` (-14), `"podcast"` (-16), `"ebu"` (-23), `"atsc"` (-24), `"cd"` (-9), `"neutral"` (-18), or numeric LUFS |
| `highpass_hz` | `30.0` | High-pass filter |
| `low_shelf_db` | `0.0` | Low shelf gain (0 = bypass) |
| `high_shelf_db` | `0.0` | High shelf gain (0 = bypass) |
| `peak_db` | `0.0` | Peak EQ gain (0 = bypass) |
| `comp_threshold_db` | `-18.0` | Compressor threshold |
| `comp_ratio` | `2.0` | Compressor ratio |
| `stereo_width` | `1.15` | Mid-side width (>1 = wider) |
| `ceiling_db` | `-1.0` | Limiter ceiling |

Returns: `metrics_before` / `metrics_after` + `{"chain": [...]}`.

---

### `auda_loudness_normalize(input, output?, target?)`

Single gain offset to hit target integrated LUFS (BS.1770-4). No compression or EQ.

| Param | Default | Notes |
|-------|---------|-------|
| `target` | `"spotify"` | Same targets as `auda_master` |

Returns: `metrics_before` / `metrics_after` + `{"gain_db": 2.5, "target_lufs": -14}`.

---

### `auda_peak_normalize(input, output?, target_db?)`

Normalize sample-peak to target dBFS.

| Param | Default | Notes |
|-------|---------|-------|
| `target_db` | `-1.0` | Target peak level |

---

### `auda_compressor(input, output?, threshold_db?, ratio?, attack_ms?, release_ms?, makeup_db?)`

Single compressor (pedalboard). Defaults are gentle glue-compression.

| Param | Default | Notes |
|-------|---------|-------|
| `threshold_db` | `-18.0` | Threshold |
| `ratio` | `2.5` | Ratio |
| `attack_ms` | `15.0` | Attack time |
| `release_ms` | `180.0` | Release time |
| `makeup_db` | `0.0` | Makeup gain |

---

### `auda_limiter(input, output?, ceiling_db?, release_ms?)`

Brickwall limiter.

| Param | Default | Notes |
|-------|---------|-------|
| `ceiling_db` | `-1.0` | Ceiling |
| `release_ms` | `100.0` | Release time |

---

### `auda_eq(input, output?, highpass_hz?, low_shelf_db?, low_shelf_hz?, high_shelf_db?, high_shelf_hz?, peak_db?, peak_hz?, peak_q?)`

4-band EQ: optional HPF + low shelf + peak + high shelf. Defaults (0 dB) bypass each band.

| Param | Default | Notes |
|-------|---------|-------|
| `highpass_hz` | `0.0` | High-pass (0 = off) |
| `low_shelf_db` | `0.0` | Low shelf gain |
| `low_shelf_hz` | `120.0` | Low shelf frequency |
| `high_shelf_db` | `0.0` | High shelf gain |
| `high_shelf_hz` | `8000.0` | High shelf frequency |
| `peak_db` | `0.0` | Peak EQ gain |
| `peak_hz` | `3000.0` | Peak frequency |
| `peak_q` | `0.9` | Peak Q factor |

---

### `auda_stereo_widen(input, output?, width?)`

Widen (>1) or narrow (<1) stereo image via mid-side processing.

| Param | Default | Notes |
|-------|---------|-------|
| `width` | `1.2` | Width factor |

---

### `auda_reverb_add(input, output?, room_size?, damping?, wet_level?, dry_level?)`

Add artificial reverb. Inverse of `auda_dereverb`.

| Param | Default | Notes |
|-------|---------|-------|
| `room_size` | `0.4` | Room size |
| `damping` | `0.5` | High-frequency damping |
| `wet_level` | `0.25` | Wet signal level |
| `dry_level` | `0.75` | Dry signal level |

---

## Format & Utility

### `auda_convert(input, output, sample_rate?, channels?, bitrate?)`

Transcode / resample / change channel layout via ffmpeg.

| Param | Default | Notes |
|-------|---------|-------|
| `output` | (required) | Output path (format inferred from extension) |
| `sample_rate` | `None` | Target sample rate |
| `channels` | `None` | Target channel count |
| `bitrate` | `None` | Target bitrate (e.g. "192k") |

---

### `auda_trim(input, output?, start_s?, end_s?)`

Trim to time range.

| Param | Default | Notes |
|-------|---------|-------|
| `start_s` | `0.0` | Start time in seconds |
| `end_s` | `0.0` | End time (0 = to end) |

---

### `auda_fade(input, output?, fade_in_s?, fade_out_s?, curve?)`

Apply fade-in and/or fade-out.

| Param | Default | Notes |
|-------|---------|-------|
| `fade_in_s` | `0.0` | Fade-in duration |
| `fade_out_s` | `0.0` | Fade-out duration |
| `curve` | `"linear"` | `"linear"`, `"log"`, `"s"` (S-curve) |

---

### `auda_concat(inputs: list, output, gap_s?)`

Concatenate files end-to-end.

| Param | Default | Notes |
|-------|---------|-------|
| `inputs` | (required) | List of file paths |
| `output` | (required) | Output path |
| `gap_s` | `0.0` | Silent gap between clips |

---

### `auda_mix(inputs: list, output, gains?)`

Mix N inputs at given per-track linear gains.

| Param | Default | Notes |
|-------|---------|-------|
| `inputs` | (required) | List of file paths |
| `output` | (required) | Output path |
| `gains` | `None` | Per-track gains (default all 1.0) |

---

### `auda_speed(input, output?, factor?, preserve_pitch?)`

Change speed/tempo.

| Param | Default | Notes |
|-------|---------|-------|
| `factor` | `1.0` | >1 = faster |
| `preserve_pitch` | `True` | Keep pitch constant |

---

## Audacity Bridge (3.x only)

Requires Audacity 3.x with mod-script-pipe enabled.

### `auda_audacity_status()`

Check bridge reachability. Returns `{"status": {"connected": true, "pipe": "..."}}`.

---

### `auda_audacity_do(command, params?)`

Send a raw BatchCommand.

Example: `command="LoudnessNormalization"`, `params="Level=-14"`.

---

### `auda_audacity_import(path)`

Import a file into the open Audacity project.

---

### `auda_audacity_export(path)`

Export current selection from Audacity.

---

### `auda_audacity_apply_master(target?)`

Apply a curated mastering macro inside Audacity via mod-script-pipe.

| Param | Default | Notes |
|-------|---------|-------|
| `target` | `"spotify"` | Same targets as `auda_master` |

Sends: HighpassFilter(30) → Compressor(-18, 2, 15, 180) → LoudnessNormalization(target) → Limiter(-1).
