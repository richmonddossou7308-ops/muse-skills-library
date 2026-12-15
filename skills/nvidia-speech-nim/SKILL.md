---
name: nvidia-speech-nim
description: >-
  Use NVIDIA Speech NIM microservices for self-hosted speech production: ASR/STT, TTS, speech translat
  ion and speech-to-speech pipeline design with Riva client integration. Use when speech must run on o
  wn GPU infrastructure with deployment, sizing, licensing and privacy review. Not for a quick hosted 
  TTS call with no infrastructure to operate.
---

# NVIDIA Speech NIM

## When to use this skill
- Use when self-hosted ASR/TTS on NVIDIA GPUs is required.
- Use when privacy/licensing review for speech pipelines.
- Use when GPU/runtime sizing and production QA planning.

## When NOT to use this skill
- Not for one-off voiceover file.
- Not for no GPU infrastructure available.
- Not for unconsented voice cloning.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/speech-and-voice/nvidia-speech-nim.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Define workload: languages, concurrency, latency target, audio hours, and privacy boundary before sizing GPUs.
2. Verify current NIM containers, model licences and hardware support in live NVIDIA docs; treat versions as volatile.
3. Prototype with the Riva client against one service, measure latency/throughput on representative audio.
4. Plan deployment: container runtime, GPU allocation, scaling, health checks, logging without retaining sensitive audio.
5. QA transcription word error rate and TTS intelligibility on domain vocabulary, not demo sentences.
6. Document licence, data retention and fallback to a hosted provider if the self-hosted path fails.

## Example
- Call-centre transcription on own GPUs: size for peak concurrency, benchmark WER on real calls, deploy with health checks and retention policy.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Sizing from peak marketing throughput.
- Licence review skipped until production.
- Retaining raw audio by default.
- No fallback when GPU capacity saturates.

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
