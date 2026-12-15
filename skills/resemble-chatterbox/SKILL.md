---
name: resemble-chatterbox
description: >-
  Use Resemble AI Chatterbox for text-to-speech and voice-cloning workflows, including local open-weig
  ht Chatterbox, Chatterbox Multilingual, Chatterbox Turbo and Resemble-hosted API routes. Use when ch
  oosing a Chatterbox variant, preparing reference-voice inputs or controlling emotion and paralinguis
  tic delivery. Not for cloning any voice without that person's explicit consent - own voice or consen
  ted voices only.
---

# Resemble Chatterbox TTS

## When to use this skill
- Use when expressive speech or zero-shot reference-voice behaviour is needed.
- Use when local/on-prem deployment versus hosted streaming must be decided.
- Use when multilingual TTS with emotion control is required.

## When NOT to use this skill
- Not for cloning a third party without documented consent.
- Not for plain preset-voice narration where Kokoro is cheaper and simpler.
- Not for watermarked free-tier avatar services.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/text-to-speech/resemble-chatterbox.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Consent gate first: clone only your own voice or a voice with explicit documented consent; record consent scope and retention.
2. Choose variant: local open-weight for privacy/control, Multilingual for language coverage, Turbo/hosted for latency and managed scaling; verify current names in live docs.
3. Prepare reference audio: clean, single speaker, no music or reverb, representative prosody; reject noisy references instead of hoping the model fixes them.
4. Set emotion/paralinguistic controls conservatively, render a short audition line, and only then batch the full script.
5. Keep API keys in environment variables; never embed keys or reference-voice files in public artifacts.
6. Check watermarking/provenance behaviour of the chosen route and disclose synthetic voice where required.
7. Chunk long scripts on sentence boundaries, keep voice and settings identical per chunk, and log every parameter.
8. QA: intelligibility, emotion match, artefacts at chunk joins, loudness consistency, and consent paperwork attached to the job.

## Example
- A consented narrator clone for a product video: audition one line at two emotion settings, approve, render chunks, disclose synthetic voice in credits.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Cloning without consent or beyond the consented scope.
- Noisy reference audio producing artefacts.
- Max emotion settings causing distortion.
- Assuming hosted and local variants sound identical.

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
