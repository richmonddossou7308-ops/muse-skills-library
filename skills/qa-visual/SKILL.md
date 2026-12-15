---
name: qa-visual
description: Visual regression testing: screenshot comparison, pixel diffs, golden-file management and WCAG accessibility checks that catch layout shifts, z-index bugs, invisible controls and contrast failures. Use for UI appearance testing and screenshot diffs. Not for functional E2E flow testing or performance audits.
---
# Visual QA
Source: skills.sh/victorzhuk/go-ent/qa-visual (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Visual regression testing: screenshot comparison, pixel diffs, golden-file management and WCAG accessibility checks that catch layout shifts, z-index bugs, invisible controls and contrast failures. Use for UI appearance testing and screenshot diffs. Not for functional E2E flow testing or performance audits.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Two layers: pixel diff for exact comparison, accessibility audit for WCAG compliance; neither replaces the other.
2. Capture baselines deterministically: fixed viewport, device pixel ratio, fonts loaded, animations settled, seeded data.
3. Compare with a diff tool and threshold; review diffs by region so anti-aliasing noise does not hide real shifts.
4. Manage golden files deliberately: update baselines only with a reviewed reason, never to make a red build green.
5. Cover states, not only happy path: hover, focus, loading, empty, error, disabled, long content, small viewport.
6. Run accessibility checks with explicit WCAG tags and CI exit-code behavior; report violations with element and rule.
7. Authenticated capture uses dedicated test accounts and isolated environments.
8. New project: capture baselines first and store large images appropriately (dedicated branch or LFS).
9. Report capture command, comparison command and CI gate together so the check is reproducible.
10. Classify failures: layout shift, overlap/z-index, invisible control, contrast, truncation, theme break.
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
