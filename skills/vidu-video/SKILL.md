---
name: vidu-video
description: >-
  Generate short AI videos with Vidu, including reference-to-video and image-to-video workflows for ch
  aracter/subject consistency. Use when Vidu is named or multi-reference consistency is the deciding f
  eature. Not for long-form generation in one pass or unconsented likeness use.
---

# Vidu Video Generation

## When to use this skill
- Use when Vidu reference-to-video with consistent character/subject.
- Use when image-to-video short clips.
- Use when multi-reference scene generation.

## When NOT to use this skill
- Not for feature-length single generation.
- Not for real-person likeness without consent.
- Not for audio-only production.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/video-generation/vidu-video.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Verify current Vidu models, reference limits, pricing, watermark and licence terms in live docs.
2. Prepare clean, rights-cleared reference images: consistent identity, varied angles only if the model supports them.
3. Prompt action, camera and environment separately; keep one main action per clip.
4. Proof cheap/short first, check identity consistency frame by frame, then final render.
5. Archive references, prompt, model, settings, cost and output together.
6. QA identity drift, hands/faces, motion artefacts, aspect ratio and disclosure.

## Example
- Character reference set to 5-second action clip: identity checked across frames, final render with manifest.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Inconsistent references teaching drift.
- Watermark/licence terms unchecked.
- Too many actions per clip.
- References without rights clearance.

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
