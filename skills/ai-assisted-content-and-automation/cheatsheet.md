# AI-Assisted Content and Automation: Cheatsheet

Figures are rules of thumb; re-measure in your context. "Position" = judgment, not fact.

## Brief (ch01)
Task -> context (audience, market, goal) -> constraints -> output format -> "ask me what you need first" (capped).
Outline approved -> one section per prompt -> review. Exact item counts. Count words and numbers outside the model.

## Where Do Instructions Live? (ch02)
| Need | Container |
|---|---|
| One-off | Plain chat |
| Client context, voice, plan | One project or folder per client |
| One narrow repeated task, shared | Custom assistant (check data settings) |
| Stable personal preferences | Short global instructions |
| Repeatable procedure with checks | Skill with a "use when" description |
Voice = real approved texts -> analysis -> voice document -> bad-sentence test -> corrections. Countable rules -> script, not prompt.

## Verify (ch03)
Source opened and the exact detail found. No figure or date only from the assistant. Extraction numbers recomputed. Sensitive topics -> expert review. Agreement between assistants is a hint, not proof.

## Pipeline (ch04)
Signals -> ideas -> dedupe -> draft with rules -> checks -> **approval** -> draft/schedule -> verify live -> measure -> reuse.
Gates: scripted checks first, rubric second, person last. Classifier = filter, never sole decider on money or customers.

## Automation (ch05)
| Question | Choose |
|---|---|
| Fixed, repeatable, low risk | Workflow with model calls at named points |
| Variable, tolerant of error | Agent with guardrails (or agent as one node) |
Queue table with states · approve row -> publish one row at a time · async: create, wait, poll with attempt cap · error branch · test account, far-future schedule, delete test posts · spend cap.
Autonomy ladder: read-only -> draft -> sandbox -> real low-risk reversible. Producer and checker separate; check real state, not the agent's summary.

## Generated Media (ch06)
Script -> characters/style -> key frames -> short test clip -> clips -> audio/edit; approve each. Written consent for every real face and voice; no third parties, celebrities, brand marks. Disclose per platform/country (check). Rights for music, images, fonts. Real photos for product, team, premises. Alt text describes. Safe zones; compare export to preview.

## Where May It Go? (ch07)
| Class | Public/shared chat | Paid plan or API | Own hardware |
|---|---|---|---|
| Public | yes | yes | yes |
| Internal | no | check terms | yes |
| Client/personal | no | only with terms and consent checked | preferred |
| Restricted | no | explicit consent + professional advice | preferred |
Keys: keychain or ignored env file; never chat, repo, sheet, screenshot, page code; rotate if exposed. Third-party skills, extensions, scripts = untrusted until read. Read-only first; delete, pay, publish need confirmation. Consumer subscription is not an API.

## Risk Table (ch08, risk only)
Mass automated messages · scraping against terms · link schemes · forced indexing · fake reviews · unconsented likeness -> **do not do**; use the safe alternative in ch08.

## Reading a Success Story (ch08)
Self-reported? Promotional? Absolute numbers and sample? Single account? Dated tool or price? -> treat as an order of magnitude to test with your own small pilot.

## Images and Reports (ch09, ch10)
Concept with reason (three options, a person picks) -> same prompt fields every time. Compare methods on real client material: brand, product, text, artefacts, time, **cost per approved image** (failed attempts included). Real product over an empty scene; text on layers; zoom check; series side by side. Reports: one context per client, no invented numbers, gaps named, rendered pages looked at. Extraction: quoted source sentence per item, "not stated" allowed, check found/missed/invented on hand-annotated cases.

## Unattended Runs (ch10, ch11)
| Rule | Why |
|---|---|
| Read freely, write only through a person | Wrong writes are hard to undo |
| "If X fails, stop and report" | No improvised workarounds |
| Status line per run; missing status = failure | A dead schedule looks like a quiet day |
| Set the time zone; confirm next run | Defaults differ |
| Webhook: verify signature and timestamp | URL is a secret, replay is possible |
| Test passes = set-up only; read live run history after one interval | Samples differ from real data |
| Filters on cleaned text, fallback branch, deliberate backfill | Dirty data breaks matches |
| Delivery = provider status events, not "send accepted" | Sends can fail later |
Automate first: frequent, rule-based, cheap if wrong, delay costs money. Standardise first; keep relationship, money, contract, dispute and rare tasks manual.

## Idea and Plan (ch12)
Own archive or own sentences first. Criteria and scoring grid **before** generating; count clusters, not items; model attacks the finalists; person rewrites. Quality per idea rises, variety falls: measure both. Two-stage approval with the client; no publishing connection until manual approval works.

## Policy and Disclosure (ch12; verify current text)
AI use is allowed; mass-produced low-value pages are abuse. Page test: real experience, verified facts, something new. Fewer pages, sample read before bulk. Disclose realistic synthetic people or events; not needed for obvious fiction or script help. Replies on money, blame or personal data: a person decides. No invented reviews or testimonials.

## Does AI Belong Here? (ch13)
Error cost? Fixed rule enough? Identical answer needed? Any yes -> person or deterministic step. Offers and prices from a rules catalogue; limits in code; approvals logged. Predictive model: one decision, control, baseline, held-out test, monitoring.

## Drafts, Monitors and Clips (ch14, ch09)
Model drafts, person decides and sends; client tools read-only first. Ask for a claim list and match each claim to a source or product sheet; no confidential client data to external services without a check. Objections: five prepared answers plus a handover rule. Price monitor: record capture time, beat the cache, compare the field with the live page. Extracted text: proofread character by character. Auto-cut clips: review every cut and caption. Image prompt: subject, medium, style, light, colours, texture; describe, do not negate; style strength low for precise briefs.

## Before Publishing
- [ ] Facts opened at source
- [ ] Rights and consent held
- [ ] Voice and banned-phrase check run
- [ ] Person approved the draft
- [ ] Live account checked after scheduling
