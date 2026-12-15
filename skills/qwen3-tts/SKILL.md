---
name: qwen3-tts
description: >-
  Produce text-to-speech with Alibaba/Qwen Qwen3-TTS through DashScope/Model Studio or open-weight Qwe
  n3-TTS checkpoints. Use when Qwen3-TTS is named, when its language coverage fits, or when self-hosti
  ng the open checkpoint is preferred. Not for unconsented voice cloning; verify current model names a
  nd licences in live docs.
---

# Qwen3-TTS

## When to use this skill
- Use when Qwen3-TTS hosted or open-weight route must be chosen and wired.
- Use when multilingual narration where Qwen coverage is the reason.
- Use when self-hosted TTS on own GPU infrastructure.

## When NOT to use this skill
- Not for unconsented cloning.
- Not for preset-voice offline narration on CPU - Kokoro fits better.
- Not for speech recognition.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/text-to-speech/qwen3-tts.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Verify current checkpoint/API names, languages, licence and hardware needs in live documentation; treat all as volatile.
2. Choose hosted DashScope/Model Studio for integration speed or open weights for privacy/control.
3. Audition voices per language; do not assume quality is equal across languages.
4. Chunk long text, keep settings constant, and log model, voice, language and parameters.
5. Keep keys in environment variables and estimate cost/GPU time before batch renders.
6. QA pronunciation of names/numbers, chunk joins, loudness and synthetic-voice disclosure.

## Example
- Multilingual product narration: audition one voice per language, render chunks, compare loudness and pacing across languages before delivery.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Assuming every language sounds equally native.
- Licence terms differing between hosted and open routes.
- GPU memory surprises when self-hosting.
- No manifest, so renders cannot be reproduced.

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
