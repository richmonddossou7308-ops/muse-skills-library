---
name: cartesia-sonic
description: >-
  Use Cartesia Sonic for low-latency streaming text-to-speech, typically inside realtime voice agents.
   Use when time-to-first-audio matters, when a Pipecat/LiveKit pipeline needs its TTS stage, or when 
  Cartesia voices are specified. Not for offline bulk narration where local TTS is cheaper, and not fo
  r unconsented cloning.
---

# Cartesia Sonic TTS

## When to use this skill
- Use when realtime agent needs fast first audio chunk.
- Use when streaming TTS stage in a voice pipeline.
- Use when Cartesia voice catalogue is specified.

## When NOT to use this skill
- Not for bulk audiobook rendering at lowest cost.
- Not for unconsented voice cloning.
- Not for batch transcription.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/text-to-speech/cartesia-sonic.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Measure time-to-first-audio in your pipeline, not from marketing numbers; network hops dominate.
2. Stream tokens/clauses into TTS so speech starts on the first clause; keep replies short.
3. Pick and lock a voice id; audition with real agent sentences, including numbers and names.
4. Handle interruption: cancel in-flight TTS immediately on barge-in and flush buffered audio.
5. Keep keys in environment variables; log latency, characters and cost per call.
6. Fallback plan: define behaviour when TTS times out mid-call (short apology line, retry, or cascaded backup).
7. QA with live conversation: latency, barge-in stop time, pronunciation, and no clipped first syllable.

## Example
- Voice agent greeting plus tool result: first audio under target, interruption stops speech cleanly, fallback line ready on timeout.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Batch TTS endpoint inside a realtime loop.
- Long replies delaying first audio.
- Buffered audio continuing after barge-in.
- Voice chosen from a demo sentence unlike real traffic.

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
