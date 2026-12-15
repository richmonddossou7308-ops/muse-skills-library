---
name: tencent-hunyuanvideo
description: >-
  Orchestrate video generation with Tencent HunyuanVideo across hosted API routes and local open-weigh
  t checkpoints. Use when HunyuanVideo is named, when self-hosting video generation is required, or wh
  en hosted-versus-local must be decided. Not for image-only generation or consumer-site-only workflow
  s.
---

# Tencent HunyuanVideo

## When to use this skill
- Use when HunyuanVideo hosted or local route decision.
- Use when self-hosted open-weight video generation.
- Use when API integration with async video jobs.

## When NOT to use this skill
- Not for still image generation.
- Not for talking avatar with lip-sync as main need.
- Not for no GPU and no hosted account.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/video-generation/tencent-hunyuanvideo.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Verify current model names, API routes, licence and hardware requirements in live docs; all drift quickly.
2. Choose hosted for integration speed or local weights for privacy/control, budgeting VRAM and render time honestly.
3. Proof with short duration and lower resolution; approve motion and prompt before full renders.
4. One action and one camera move per clip; chain clips in editing for longer stories.
5. Log model/checkpoint, prompt, seed, settings, cost/GPU time and output provenance.
6. QA motion coherence, artefacts, identity consistency, duration/resolution and AI disclosure.

## Example
- Local proof clip on own GPU: VRAM/time measured, prompt approved at low res, final render archived with checkpoint and seed.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- VRAM/time underestimated for local renders.
- Licence differences between hosted and open routes.
- Multi-action prompt collapsing motion.
- No provenance manifest.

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
