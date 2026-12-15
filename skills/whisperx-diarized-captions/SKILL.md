---
name: whisperx-diarized-captions
description: Use when multi-speaker vertical video needs word captions with speaker labels: WhisperX forced alignment + pyannote diarization for 9:16. Not for single-speaker voiceover.
---
# WhisperX Diarized Captions
Source: rhinorescuejason-cpu/ai-video-agent-skills (MIT; whisperX BSD-2-Clause; text-only recovery).
Diarization: pyannote terms + free Hugging Face read token; ask before token use, never hardcode.
## When to use / When NOT to use
- Use: interviews/podcasts/dialogues/series, who-speaks captions, karaoke timing.
- Not: single-speaker narration (faster-whisper lighter).
- Overlapping speech: flag mislabel risk instead of guessing.
## Pipeline
1. Transcribe faster-whisper backend, VAD segmentation, language explicit.
2. wav2vec2 forced alignment retimes each word precisely.
3. Alignment defaults EN/FR/DE/ES/IT; others pull HF models.
4. pyannote diarization SPEAKER_00/01; set min/max speakers when known.
5. Merge words to speakers by time overlap.
6. Flag multi-turn words for review, never force label.
7. Format vertical chunks; speaker change starts new chunk/cue.
## Formatting
- Real names only when confirmed; else neutral labels.
- Never reveal mystery speaker name before audio/picture.
- Safe zone clear bottom band/right rail; band ~56-74% height.
- Bold sans white/outline; speaker accent colour PLUS text label.
- Sidecar SRT/VTT/ASS with labels beside burned MP4.
## Chunking examples
- Speaker change mid-sentence still new cue.
- Backchannels own brief cue or sidecar-only if meaningless.
- Numbers/prices/phone proofread against script.
## Limits
- Batched inference fast; large-v2 under ~8GB GPU, CPU slower.
- Warn before large model downloads; size to machine.
- Overlap degrades transcription and diarization.
- Missing dictionary characters can lose precise timing; check names.
- Accent/noise lowers accuracy; glossary pass mandatory.
## Language note
- French alignment handles accents; verify hyphenated names.
- Consistent apostrophes in burned text.
## Verify/handoff
- Three speaker changes: label/timing/highlight match audio.
- Orphan words resolved or flagged; counts per speaker sane.
- Muted phone frames: identity + text readable.
- Deliver MP4, sidecar, word/speaker JSON, flagged cue list, model/language note.

## Speaker colour/label system
- Assign colour + initial per speaker, consistent whole video.
- Legend only when 3+ speakers and space allows.
- Colourblind-safe palette choices preferred.
## Review workflow
- Flagged overlap cues listed with timestamps.
- User confirms speaker identities before naming.
- Corrected sidecar re-burned without re-diarizing.

## Export formats
- ASS for styled burn-in, SRT/VTT sidecar portable.
- JSON word/speaker master archived.
- Language tag fr on sidecar tracks.
