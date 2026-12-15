---
name: topaz-video-enhancement
description: >-
  Enhance and upscale video with Topaz Video AI workflows: upscaling, denoising, deinterlacing, frame 
  interpolation and restoration, with model selection by source defect. Use when Topaz is named or arc
  hival/low-resolution footage must be restored for delivery. Not for generating new scenes or editing
   story structure.
---

# Topaz Video Enhancement

## When to use this skill
- Use when upscale/restore low-resolution or archival footage.
- Use when denoise, deinterlace or frame-rate conversion.
- Use when delivery resolution above source resolution.

## When NOT to use this skill
- Not for generating new AI scenes.
- Not for colour grading as the main task.
- Not for fixing bad composition or acting.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/video-enhancement/topaz-video-enhancement.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Diagnose source first: resolution, interlace, noise, compression, frame rate; choose enhancement model by defect, not habit.
2. Test on a representative 5-10 second segment including faces, text and motion before processing the whole file.
3. Compare before/after at 100 percent zoom and in motion; reject plastic skin, invented text or temporal flicker.
4. Budget render time and storage; enhanced intermediates are large.
5. Keep original untouched, log model/settings, and deliver from the enhanced master.
6. QA sync of audio, frame count/duration, artefacts at scene cuts, and final codec/resolution specs.

## Example
- Archival 480p clip to 1080p delivery: test segment approved, full enhance, audio sync and duration verified against original.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Processing whole file before a test segment.
- Over-smoothing faces and text.
- Frame interpolation artefacts on fast motion.
- Overwriting the only original.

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
