---
name: browser-use-to-stagehand
description: >-
  Migrate browser-use (Python) browser-automation scripts to Stagehand v3 (TypeScript) on Browserbase.
   Use when converting, porting or rewriting a browser-use Agent script to Stagehand act/extract/obser
  ve/agent primitives, or moving agentic browsing to Browserbase with more determinism. Not for writin
  g a fresh Stagehand app from scratch or for browser-use MCP servers (no Stagehand equivalent).
---

# Browser-use to Stagehand Migration

## When to use this skill
- Use when a browser-use Agent(task=...) script must become TypeScript Stagehand v3.
- Use when you must choose determinism per step instead of copying an opaque agent loop.
- Use when allowed_domains, sensitive_data or output schemas must be mapped explicitly.

## When NOT to use this skill
- Not for fresh browser automation with no browser-use source.
- Not for browser-use running as an MCP server - flag out of scope.
- Not for generic Playwright tests with stable selectors.

## Source and freshness
- Source: browserbase/skills skills/browser-use-to-stagehand/SKILL.md (MIT, snapshot Stagehand 3.6.x / browser-use 0.13.x, 2026-06).
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Gate scope: MCP-server use has no equivalent; embedded use converts only the browser-use surface, preserving app glue.
2. Detect variant: legacy pre-0.12, stable, or Rust beta (browser_use.beta imports); ChatBrowserUse alone is not a beta tell.
3. Inventory tasks, model, browser config, structured output, secrets, guardrails, custom actions and initial_actions before writing code.
4. Decide determinism per step: known URL = page.goto; repeatable action = observe once then replay act(action); reading = extract with zod schema; open-ended only = stagehand.agent with tightened maxSteps/systemPrompt.
5. Verify exact signatures against installed @browserbasehq/stagehand types or docs.stagehand.dev/v3; installed version wins over any snapshot.
6. Emit runnable TypeScript: AI methods on the instance (stagehand.act/extract/observe, never page.act), page via stagehand.context.pages()[0], model as provider/model string, init() and close() in finally.
7. Pass secrets via variables and process.env, never hardcoded and never inside action strings.
8. Write a migration summary: variant, determinism choices, anything needing human review, recommended next step such as a Browserbase Context for auth reuse.
9. Offer trace-assisted rewriting only for opaque or flaky scripts, and run nothing without the user's go-ahead.

## Example
- Input: Agent(task='log in and download the latest invoice'). Output: goto login, act with variables for credentials, observe+cache the invoices link, extract invoice rows with a zod schema, summary flagging lost allowed_domains.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Copying v2 syntax (page.act, stagehand.page, modelName) from old posts.
- Translating every step into act() and paying an LLM call per click.
- Silently dropping allowed_domains - Stagehand has no domain firewall.
- Inventing Browserbase/Stagehand options instead of checking live docs.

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
