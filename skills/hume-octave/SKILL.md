---
name: hume-octave
description: >-
  Use Hume Octave for emotionally expressive speech and voice production: text-to-speech, voice design
  , voice cloning, voice conversion, streaming/realtime TTS, multilingual narration and dialogue conti
  nuity. Use when emotion direction and performance matter more than plain narration. Not for cloning 
  without explicit consent, and not for neutral bulk narration where a local model suffices.
---

# Hume Octave Expressive TTS

## When to use this skill
- Use when emotional performance, character voice or dialogue continuity is the brief.
- Use when voice design from a description rather than a preset.
- Use when streaming expressive TTS for an interactive agent.

## When NOT to use this skill
- Not for unconsented cloning or impersonation.
- Not for flat bulk narration at lowest cost.
- Not for singing/music generation.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/text-to-speech/hume-octave.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Consent and rights review before any clone or conversion; own/consented voices only.
2. Write a performance brief: emotion, pace, intimacy, age/character traits, and lines that must land hardest.
3. Audition the same line with two or three direction prompts; pick by listening, not by parameter values.
4. Lock voice and direction settings for a scene to preserve dialogue continuity across chunks.
5. Use streaming only when interactivity needs it; file production prefers batch with retries and manifests.
6. Check timestamps/lip-sync needs early if the audio drives an avatar or dub.
7. QA emotion match, artefacts, pronunciation, loudness and disclosure; keep prompts and settings with the deliverable.

## Example
- Ad voiceover with warm-to-urgent arc: audition directions per section, lock settings, render, verify emotional arc across the full take.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Over-directing every word until delivery sounds forced.
- Voice drift between chunks.
- Cloning a recognisable person without consent.
- Ignoring latency/cost of streaming for file jobs.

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
