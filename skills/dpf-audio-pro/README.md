# dpf-audio-pro

Professional audio editing, repair, mastering, and stems separation skill for AI agents. Uses the **audaMcp** MCP server for all processing — 36 tools, fully local, no cloud required.

## Features

- **Analysis** — LUFS, true peak, spectral, dynamic range, BPM, channel layout
- **Repair** — Noise reduction (spectral + DeepFilterNet), reverb removal, declipping, declicking, decrackling
- **Stems** — Demucs-based vocal/drums/bass/other separation, karaoke maker
- **Mastering** — Full chain (EQ → compress → widen → limit → normalize) for Spotify, Apple, YouTube, Podcast, EBU, CD targets
- **Loudness** — ITU-R BS.1770-4 / EBU R128 measurement and normalization
- **Format** — ffmpeg-powered transcoding (wav, mp3, flac, ogg, aac, etc.)
- **Utility** — Trim, fade, concat, mix, speed, silence detection
- **Audacity Bridge** — Control Audacity 3.x remotely via mod-script-pipe

## Quick Start

```bash
# Install the MCP server (core only, ~10 MB)
pip install audamcp

# Install with ML features (for stem separation + denoising)
pip install audamcp[ml]        # Demucs (~1.3 GB)
pip install audamcp[ml-dfn]    # DeepFilterNet
pip install audamcp[ml,ml-dfn] # Everything

# Or use the bundled installer
python scripts/install_audaMCP.py --all
```

## MCP Server Registration

Add to your MCP client config:

```json
{
  "audamcp": {
    "command": "python",
    "args": ["-m", "audamcp"],
    "env": {
      "CUDA_VISIBLE_DEVICES": "0"
    }
  }
}
```

## Usage Examples

### Clean Up a Podcast Recording

```
agent> analyze recording.wav
agent> reduce_noise recording.wav -o clean.wav --algorithm spectral --strength 0.85
agent> remove_silence clean.wav -o tight.wav
agent> master tight.wav -o final.wav --target podcast
agent> analyze final.wav
```

### Master a Track for Spotify

```
agent> analyze mix.wav
agent> master mix.wav -o mastered.wav --target spotify
agent> analyze mastered.wav
```

### Extract Vocals

```
agent> isolate_vocals song.wav -o vocals.wav
agent> karaoke song.wav -o backing.wav
agent> separate_stems song.wav -o stems_dir/
```

### Audacity Bridge (3.x only)

```
agent> audacity_status()
agent> audacity_import("recording.wav")
agent> audacity_do("LoudnessNormalization", "Level=-14")
agent> audacity_export("normalized.wav")
```

## Tool Reference

See [REFERENCE.md](REFERENCE.md) for the complete tool catalog with all 36 tools, parameters, defaults, and return schemas.

## Supported Formats

**Input:** wav, mp3, flac, ogg, aac, wma, m4a, opus, aiff, caf, and more (via soundfile + ffmpeg)

**Output:** wav (default), mp3, flac, ogg, aac, opus, aiff

## Dependencies

| Package | Required | Purpose |
|---------|----------|---------|
| `audamcp` | ✅ | Core MCP server + CLI |
| `numpy` | ✅ | Numerical DSP |
| `scipy` | ✅ | Signal processing |
| `soundfile` | ✅ | Audio I/O |
| `click` | ✅ | CLI framework |
| `torch` | With `ml` | GPU-accelerated processing |
| `demucs` | With `ml` | Stem separation |
| `deepfilternet` | With `ml-dfn` | Neural denoising |
| `pedalboard` | Optional | Dynamic processing |
| `noisereduce` | Optional | Spectral noise reduction |

## License

MIT
