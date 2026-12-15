---
name: minimax-hailuo-video
description: >-
  Use MiniMax first-party Hailuo video API across global and mainland-China platforms: text-to-video, 
  image-to-video, first/last-frame and subject-reference modes, with exact cost approval, async jobs a
  nd provenance. Use when designing, implementing or debugging direct Hailuo API workflows. Not for th
  e consumer Hailuo site, Video Agent templates or unrelated MiniMax modalities.
---

# MiniMax Hailuo Video

## When to use this skill
- Use when direct Hailuo API integration, not the consumer site.
- Use when first/last-frame or subject-reference video modes.
- Use when region/account routing and exact cost approval matter.

## When NOT to use this skill
- Not for consumer website generation by hand.
- Not for MiniMax music or speech - use those skills.
- Not for watermarked free avatar services.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/video-generation/minimax-hailuo-video.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Pick one service region and keep account, key, billing, host and terms together; do not mix global and mainland-China routes.
2. Route by mode: text-to-video, image-to-video, first/last frame, subject reference; verify current models and required media in live docs.
3. Build a request dossier before creating: region, model, mode, resolution, duration, unit price and pricing retrieval time, exact prompt, source file metadata, rights/disclosure plan.
4. Obtain exact cost approval, then create at most one paid task per approved attempt; treat documentation gaps as unknowns, not defaults.
5. Poll async job or handle callbacks with timeouts; preserve task id, inputs and output artifact provenance.
6. Prompt for one clear action and camera move per clip; proof with the shortest/cheapest settings first.
7. QA motion coherence, identity/subject consistency, artefacts, duration/resolution, and disclosure of AI video.

## Example
- Product image-to-video: dossier with exact cost approved, one task created, output archived with prompt, model and source image hash.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Mixing regions, keys and hosts.
- Creating paid tasks before cost approval.
- Documentation gaps filled with invented defaults.
- Long multi-action prompt in one clip.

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
