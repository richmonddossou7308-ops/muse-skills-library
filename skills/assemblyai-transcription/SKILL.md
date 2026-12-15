---
name: assemblyai-transcription
description: >-
  Transcribe audio/video with AssemblyAI, including speaker diarization and timestamped output for cap
  tions and analysis. Use when AssemblyAI is named or when diarized, timestamped transcripts are requi
  red from recorded media. Not for realtime turn-taking in a live voice agent and not for generating s
  peech.
---

# AssemblyAI Transcription

## When to use this skill
- Use when recorded interviews, calls or videos need diarized transcripts.
- Use when word timestamps feed captions, clipping or search.
- Use when language detection or transcript quality options must be configured.

## When NOT to use this skill
- Not for live barge-in voice agent STT stage.
- Not for text-to-speech generation.
- Not for translating without a transcript first.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/speech-to-text/assemblyai-transcription.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Confirm consent/privacy for recording and uploading audio; prefer the least data needed.
2. Choose options deliberately: diarization, timestamps, language, punctuation/formatting, and any domain vocabulary.
3. Upload or reference media securely; keys in environment variables, never in client code.
4. Poll or webhook the async job with timeouts and retries; store job id with the source file hash.
5. Validate transcript against audio at start, middle, end and every speaker change; fix names in a glossary pass.
6. Export in the needed shape (plain text, SRT/VTT, JSON with words) from one canonical transcript, not separate runs.
7. Record model/options, cost and duration in a manifest for reproducibility.

## Example
- Two-speaker interview to captions: diarized transcript, word timestamps, glossary fix for names, SRT exported and spot-checked against audio.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Diarization trusted blindly on overlapping speech.
- Timestamps drifting from caption needs.
- Uploading sensitive audio without consent review.
- Re-running jobs instead of reusing the canonical transcript.

## Handoff
- Report what was produced, where it is, measured specs, cost/runtime, QA performed and remaining risks.
- If a required account, key, GPU or consent is missing, stop and name the exact blocker instead of inventing a workaround.

## Pre-flight checklist
- Brief restated in one sentence, with format, duration/resolution or latency target and deadline.
- Inputs inventoried with rights/consent status; missing or unlicensed inputs named before any generation.
- Account, key, GPU or local runtime verified present without printing secret values.
- Current model names, pricing and licence rechecked in live official documentation.
- Budget cap and maximum number of paid attempts agreed before the first paid call.
- Proof/audition step defined: smallest cheap test that can fail the approach early.
- Output path, naming and manifest location decided before rendering or running.

## QA checklist
- Human checked representative samples at final size, speed and listening/viewing conditions.
- Start, middle and end inspected; joins, cuts and transitions inspected separately.
- Text, names, numbers and dates proofread character by character where they appear or are spoken.
- Loudness, duration, resolution, frame rate or latency measured, not assumed from settings.
- Artefacts checked: identity drift, hands/faces, flicker, clipped audio, duplicated or missing chunks.
- Synthetic-media disclosure and consent records attached where a person, voice or likeness is involved.
- Manifest complete enough for another agent to reproduce or debug the job without asking questions.
- Remaining defects listed honestly with severity instead of being hidden behind a success claim.
