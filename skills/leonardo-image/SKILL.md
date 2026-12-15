---
name: leonardo-image
description: >-
  Plan and integrate Leonardo AI image generation: model/style selection, prompt craft, canvas/edit wo
  rkflows and production QA. Use when Leonardo is named or when its style/element controls fit an illu
  stration or game-asset brief. Not for native SVG logo work or video generation.
---

# Leonardo Image Generation

## When to use this skill
- Use when Leonardo models/styles/elements must be chosen and wired.
- Use when illustration, concept art or game asset sets.
- Use when style-consistent image batches.

## When NOT to use this skill
- Not for editable SVG output - use Recraft.
- Not for talking-head video.
- Not for local open-weight pipeline.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/image-generation/leonardo-image.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Verify current Leonardo models, API availability, pricing and licence in live docs.
2. Match model/style to brief (photo, illustration, concept) and audition with a small batch before scaling.
3. Lock style/element settings and seed strategy across a set; record them per asset.
4. Use edit/canvas passes for targeted fixes instead of full regeneration.
5. Check resolution/upscale needs for final placement and rights for commercial use.
6. QA consistency across the set, artefacts, text if any, and palette against brand references.

## Example
- Game asset set: style audition, locked settings, batch generated, outliers regenerated, manifest archived.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Style drift across a batch.
- Upscaling artefacts discovered at delivery.
- Commercial licence assumed.
- Prompt changes and model changes made simultaneously.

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
