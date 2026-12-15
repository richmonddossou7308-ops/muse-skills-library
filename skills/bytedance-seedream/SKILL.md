---
name: bytedance-seedream
description: >-
  Generate and edit images with ByteDance Seedream models via their documented API/gateway routes. Use
   when Seedream is named or when its text rendering, editing or multi-reference behaviour fits the br
  ief. Not for video generation (Seedance) and not when a local open-weight pipeline is required.
---

# ByteDance Seedream Image

## When to use this skill
- Use when Seedream image generation or editing is specified.
- Use when posters/graphics needing strong in-image text.
- Use when reference-guided image edits.

## When NOT to use this skill
- Not for video generation - use a Seedance skill.
- Not for local ComfyUI open-weight workflow.
- Not for unlicensed likeness of real people.

## Source and freshness
- Source: calesthio/generative-media-skills (MIT, updated 2026-07-14; facts verified in source 2026-07-10, volatile - recheck live docs) skills/providers/image-generation/bytedance-seedream.
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Verify current Seedream model names, routes, pricing, regions and licence in live docs.
2. Brief like a poster: exact text strings, layout, subject, style, aspect ratio; in-image text must be proofread character by character.
3. Generate variants, select on composition first, then fix text/details with edits rather than regenerating everything.
4. Keep reference images rights-cleared; no real-person likeness without consent.
5. Log model, prompt, references, seed/settings and cost; archive the approved variant only.
6. QA text spelling, hands/faces, brand colours, resolution for final placement, and disclosure where required.

## Example
- Event poster with exact title/date: variants generated, text proofread, one edit pass for layout, final exported at print/social sizes.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- In-image text trusted without proofreading.
- Confusing Seedream (image) with Seedance (video).
- Region/account routing ignored until calls fail.
- Regenerating whole image for a one-word fix.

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
