---
name: fish-audio-tts
description: >-
  Produce speech and clone voices with Fish Audio hosted TTS API and its open-weight OpenAudio/Fish-Sp
  eech models for self-hosting. Use when generating narration or dialogue with Fish Audio, choosing ho
  sted versus self-hosted routes, or preparing instant/persistent voice clones. Not for cloning any vo
  ice without explicit consent - own voice or consented voices only.
---

# Fish Audio TTS

## When to use this skill
- Use when Fish Audio is the named provider or its model lineup fits the brief.
- Use when streaming narration/dialogue or persistent voice model is needed.
- Use when self-hosting open weights for privacy or cost control.

## When NOT to use this skill
- Not for unconsented voice cloning.
- Not for generic TTS with no provider preference - compare Kokoro/Chatterbox first.
- Not for music generation.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/text-to-speech/fish-audio-tts.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Consent gate: own voice or documented consent only; define scope, expiry and deletion of voice models.
2. Choose route: hosted API (REST or WebSocket streaming) for speed of integration, open-weight self-hosting for privacy/control; verify current model names live.
3. Prepare reference audio and exact transcript when cloning; mismatched transcripts degrade clones.
4. Audition short lines for timbre, language and emotion before committing to long-form renders.
5. Stream when latency matters; batch with chunking and retries when producing files.
6. Keep keys in environment variables, log model, voice id, parameters and cost per render.
7. QA intelligibility, speaker similarity against the consented reference, artefacts, loudness and disclosure of synthetic speech.

## Example
- Dialogue scene with two consented voices: audition each, render lines separately, mix with consistent loudness, archive consent records with the project.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Treating instant clones as identity proof.
- Transcript/reference mismatch.
- Model names drifting between hosted and open-weight routes.
- No disclosure that speech is synthetic.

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
