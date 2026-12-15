---
name: gemini-computer-use
description: >-
  Build and run Gemini Computer Use browser-control agents with Playwright: screenshot to function_cal
  l to action to function_response loop. Use when automating web browser tasks via the Gemini Computer
   Use model or designing a computer-use agent loop with safety confirmations. Not for deterministic P
  laywright tests with stable selectors, and not for bypassing access controls.
---

# Gemini Computer Use Browser Agent

## When to use this skill
- Use when browser task steps are not known in advance and need visual grounding.
- Use when Gemini Computer Use model must drive Playwright actions.
- Use when agent loop with screenshots, actions and confirmations must be designed.

## When NOT to use this skill
- Not for stable deterministic flows - plain Playwright is cheaper and safer.
- Not for bypassing login walls, paywalls or bot protections.
- Not for unattended purchases or irreversible actions without confirmation.

## Source and freshness
- Source: am-will/codex-skills gemini-computer-use (skills.sh directory listing, 2025-2026).
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Define task, allowed domains, max steps, budget and stop conditions before the loop starts.
2. Loop explicitly: screenshot, model function_call, validate action against allowlist, execute via Playwright, return function_response with new screenshot.
3. Require human confirmation before irreversible or sensitive actions: submit, pay, delete, send, change permissions.
4. Keep credentials out of prompts and screenshots where possible; use session state and variables, never hardcode secrets.
5. Handle popups, cookie banners and CAPTCHA by pausing for a human, not by evasion.
6. Log every step (screenshot hash, action, result) so failures are replayable and auditable.
7. Verify completion from page state or extracted evidence, not from the model's claim alone.
8. QA on a harmless task first, then the real task supervised, before any unattended scheduling.

## Example
- Research task on allowed domains: agent navigates, extracts evidence with screenshots, stops at a login wall and asks the human instead of bypassing.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Unbounded loop with no step/cost limit.
- Model claim accepted as proof of completion.
- Sensitive action executed without confirmation.
- Secrets visible in screenshots/logs.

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
