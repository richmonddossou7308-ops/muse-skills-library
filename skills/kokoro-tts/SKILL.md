---
name: kokoro-tts
description: >-
  Local and self-hosted text-to-speech with Kokoro, the ~82M-parameter open-weight Apache 2.0 model by
   hexgrad. Use when synthesizing speech offline, on-device, in the browser or on your own server with
  out per-character API cost, for narration, audiobooks or privacy-constrained pipelines. Not for voic
  e cloning or highly expressive performance - Kokoro cannot clone voices.
---

# Kokoro TTS (Local / Self-Hosted)

## When to use this skill
- Use when audio must stay off cloud APIs or cost per character must be zero.
- Use when high-volume narration, audiobooks or prototyping with preset voices.
- Use when in-browser or on-device synthesis via ONNX/kokoro-js.

## When NOT to use this skill
- Not for voice cloning of a specific person.
- Not for emotional acting, whispering, laughing or wide prosody range.
- Not for languages/voices outside Kokoro's documented set - verify first.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/text-to-speech/kokoro-tts.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Decide fit first: preset voices, narrow emotional range, no cloning; if the brief needs those, route to another TTS skill.
2. Pick runtime: Python kokoro package for server/batch, kokoro-js/ONNX for browser/on-device (quantization and webgpu/wasm/cpu target), Kokoro-FastAPI for an OpenAI-compatible self-hosted endpoint.
3. Choose voice and language code deliberately; test one short paragraph before a long render and keep the chosen voice consistent across chunks.
4. Chunk long text: Kokoro handles limited phonemized tokens per pass, so split on sentence boundaries and concatenate per-chunk audio in order.
5. Control pronunciation via misaki/espeak-ng phonemization; fix names and acronyms with a pronunciation list, then re-render only affected chunks.
6. Consider voice blending only after single-voice quality is approved; record blend weights for reproducibility.
7. Normalize loudness across chunks, check joins for clicks or level jumps, and export at the documented sample rate (24kHz mono).
8. Record model version, runtime, voice, speed and chunking in a manifest so the render is reproducible.
9. QA by listening to start, middle, end and every proper noun; verify duration and that no chunk is missing or duplicated.

## Example
- Render a 10-minute French narration offline: split into sentence chunks, one preset voice, fix two proper nouns phonetically, concatenate, loudness-check, deliver WAV plus manifest.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Expecting cloning or expressive acting from preset voices.
- Feeding a whole chapter in one pass and truncating audio.
- Changing voice or speed mid-document.
- Trusting version/voice facts without rechecking - they are volatile.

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
