---
name: comfyui-media-workflows
description: >-
  Build and run ComfyUI node-graph workflows for image, video and audio generation with reproducible s
  eeds, model/checkpoint management and API submission. Use when ComfyUI is named, when a local/open-w
  eight pipeline (FLUX, Wan, LTX, ControlNet, LoRA) must be wired, or when a workflow JSON must be deb
  ugged. Not for one-click hosted generation with no local GPU or model management.
---

# ComfyUI Media Workflows

## When to use this skill
- Use when node graph for image/video/audio generation must be built or fixed.
- Use when local models, LoRAs or ControlNet with seed reproducibility.
- Use when workflow submitted via ComfyUI API from an agent.

## When NOT to use this skill
- Not for hosted API generation with no local setup.
- Not for editing finished video timelines.
- Not for training a base model from scratch.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/production/runtime-assembly/comfyui-media-workflows.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Inventory GPU VRAM, installed models/checkpoints, custom nodes and versions before designing the graph; missing nodes are the top failure.
2. Start from a known-good minimal graph (load checkpoint, prompt, sampler, decode, save), run it, then add one stage at a time.
3. Pin seeds, sampler, steps, CFG and model files in a manifest; a workflow without these is not reproducible.
4. Separate prompt craft from graph debugging: change one variable per run and keep outputs labelled.
5. For video, budget frames/resolution against VRAM and time; render a short low-res proof before the full clip.
6. Submit via API with queue polling, timeouts and output retrieval; never assume a queued job succeeded.
7. QA outputs for artefacts, identity/consistency, audio sync if present, and archive workflow JSON with the deliverable.

## Example
- Image-to-video proof: minimal graph runs, add ControlNet, 2-second low-res proof approved, then full render with archived JSON and seed.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Giant graph built before any node is tested.
- Missing custom nodes/models discovered at render time.
- Seed/settings not recorded, result cannot be reproduced.
- Full-length render before a short proof.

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
