---
name: recraft-image-design
description: >-
  Build Recraft API workflows for raster graphics and native SVG artwork, routing across Recraft model
   generations for vectorization and canvas edits. Use when Recraft is named, when editable SVG/logo/i
  con output is required, or when brand-style raster generation must be integrated. Not for photoreali
  stic video generation.
---

# Recraft Image Design

## When to use this skill
- Use when native SVG, logo, icon or vector illustration output.
- Use when Recraft API integration or model routing decision.
- Use when style-consistent brand graphics set.

## When NOT to use this skill
- Not for photoreal video or talking avatars.
- Not for photo editing of real product shots only.
- Not for 3D asset generation.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/image-generation/recraft-image-design.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Verify current Recraft models, endpoints, pricing and licence in live docs; model generations drift.
2. Choose raster versus native SVG by downstream editability: SVG when shapes/text must stay editable.
3. Write prompts with subject, style, palette, composition and negative constraints; generate a small contact sheet first.
4. Lock style references/settings across a set so icons/illustrations match.
5. Check SVG validity, text rendering and scalability at final sizes; simplify paths if files bloat.
6. Keep keys in environment variables, log model, prompt, seed/settings and cost per asset.
7. QA at actual display size, on light and dark backgrounds, with brand palette comparison.

## Example
- Icon set in brand palette: contact sheet approved, SVG outputs validated and scaled, style settings archived for future icons.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Raster output where editable SVG was needed.
- Style drift across a set.
- Tiny text/details unreadable at final size.
- Licence/pricing assumed instead of verified.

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
