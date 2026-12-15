---
name: pika-video
description: >-
  Orchestrate short-form AI video generation with Pika: prompt craft for Pikaffects-style transformati
  ons, asset swaps, image-to-video and audio/lip-sync workflows. Use when Pika is named or its effect-
  driven short clips fit the brief. Not for long-form narrative generation or watermarked avatar servi
  ces.
---

# Pika Video Generation

## When to use this skill
- Use when Pika effects/transformations on a starting image or clip.
- Use when short social clips with a single striking effect.
- Use when asset swap or lip-sync workflow in Pika.

## When NOT to use this skill
- Not for long multi-scene film in one generation.
- Not for real footage editing.
- Not for unconsented likeness transformation.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/video-generation/pika-video.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Verify current Pika models, effects, API/site routes, pricing and watermark/licence terms in live docs; reject watermarked free routes if clean output is required.
2. Start from a rights-cleared, high-quality starting frame; effect quality follows input quality.
3. Prompt one effect and one camera behaviour per clip; storyboard multi-effect pieces as separate clips to edit together.
4. Proof at shortest duration/lowest cost, approve motion, then render final settings.
5. Keep source, prompt, model, settings and cost in a manifest with the output.
6. QA effect readability in first second, artefacts, identity drift, audio sync and platform aspect ratio.

## Example
- Product photo melting into logo reveal: proof clip approved, final render, edited with captions for vertical social.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Stacking several effects in one generation.
- Watermark discovered only at export.
- Low-resolution starting frame.
- No rights check on transformed likeness.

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
