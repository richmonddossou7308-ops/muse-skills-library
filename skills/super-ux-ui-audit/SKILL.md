---
name: super-ux-ui-audit
description: Run an evidence-based UX and UI audit of a SaaS product, web app, website or mobile app from screenshots, URLs, PDFs or Figma links, with a designer review gate before final Markdown and Excel deliverables. Use to audit, critique, score or find what is wrong with an interface or flow. Not for building the redesign or for unsupported taste opinions.
---
# Super UX UI Audit
Source: github.com/shahriar-sultan/super-ux-ui-audit (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Run an evidence-based UX and UI audit of a SaaS product, web app, website or mobile app from screenshots, URLs, PDFs or Figma links, with a designer review gate before final Markdown and Excel deliverables. Use to audit, critique, score or find what is wrong with an interface or flow. Not for building the redesign or for unsupported taste opinions.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Inventory every screen/state with stable IDs (S01, S02a) and map each to the user's top tasks before judging pixels.
2. Reconstruct key task flows across screens; many severe findings live between screens, not on them.
3. Evaluate through lenses: usability heuristics, laws of UX/cognition, visual quality, accessibility, states/errors, navigation/IA, forms, content, dark patterns, modern patterns and AI-feature quality.
4. Walk tasks as the named user first; a heuristic violation that harms no task is low priority, a task blocker matters even without a named rule.
5. Every finding needs screen ID, exact element/region, observed evidence, user impact, severity, effort, confidence and a fix a designer can start today.
6. Merge duplicates sharing one root cause into one systemic finding listing all affected screens.
7. Separate observation from inference: state what is visible, phrase abandonment or revenue effects as likely impact.
8. Score severity 0-4 from frequency x impact x persistence; bucket Fix now / Next / Later / Consider; surface high-severity small-effort quick wins.
9. Record 3-6 genuine strengths so the team knows what not to break.
10. Draft stage ends with assumptions, limits, lens coverage, snapshot, per-lens scores, findings, strengths and a designer review checklist; stop for confirmation.
11. Only after confirmation produce final report and issue sheet from one findings dataset so both deliverables agree.
12. Modes: Quick (top 10-15), Standard, Deep, Re-audit keeping old IDs, Compare with same lenses, single-screen with explicit limits.
13. Never claim hover, keyboard, performance or unseen states from static images; put unverifiable items on the checklist.
14. Check severity distribution is believable; if everything is critical, recalibrate.
## Quality criteria
- Every claim points at visible evidence: screen, element, value, file or observed behavior.
- Findings and recommendations are specific enough to sketch or implement without another meeting.
- States beyond the happy path are covered or explicitly marked unverified.
- Accessibility is checked on the actual pairs, states and paths involved, not assumed.
- Severity or priority reflects user impact and frequency, not personal taste.
## Pitfalls
- Generic advice with no named element, value or task attached.
- Inventing tokens, components, data or user behavior that the inputs do not show.
- Treating a static screenshot as proof of interaction, keyboard behavior or performance.
- Expanding scope silently; declare the boundary and what was left out.
## Deliverable
- A structured result: scope and assumptions, evidence-based findings or decisions, priorities, and next actions with owners.
- Open questions separated from conclusions, each with what would resolve it.
- A short summary a non-designer stakeholder can act on without reading the full detail.

## Worked example shape

- Context: one sentence naming product, user and task.
- Evidence: the exact screen, element, value or behavior observed.
- Impact: who is affected, how often, and what it costs them.
- Decision: the change, token, state or test that resolves it.
- Verification: how the fix or conclusion will be rechecked.
- Owner and timing: who acts, and what blocks them if anything.

## Final verification checklist

- [ ] Scope, sample and as-of boundary are stated in the output.
- [ ] Every finding or decision traces to named evidence.
- [ ] Happy path and at least the relevant failure states are covered.
- [ ] Accessibility checks match the real surfaces and modes.
- [ ] Priorities separate blockers from cosmetic issues.
- [ ] Unverified items are listed, not silently assumed.
- [ ] Next actions have owners and a recheck criterion.
