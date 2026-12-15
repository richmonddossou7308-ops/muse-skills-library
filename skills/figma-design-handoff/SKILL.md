---
name: figma-design-handoff
description: Figma-to-code handoff: Figma Variables to DTCG design tokens, component spec extraction, Dev Mode inspection, Auto Layout to CSS Flexbox/Grid mapping and visual regression. Use when converting Figma to code, documenting component specs or comparing production UI with Figma. Not for designing screens inside Figma from scratch.
---
# Figma Design Handoff
Source: github.com/stu-github/orchestkit (figma-design-handoff) (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Figma-to-code handoff: Figma Variables to DTCG design tokens, component spec extraction, Dev Mode inspection, Auto Layout to CSS Flexbox/Grid mapping and visual regression. Use when converting Figma to code, documenting component specs or comparing production UI with Figma. Not for designing screens inside Figma from scratch.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Pipeline: design with Variables/Auto Layout, extract specs in Dev Mode, export tokens, build components, run visual QA.
2. Convert Figma Variables to W3C DTCG JSON with $type, $value, $description and aliases such as {color.blue.600}; keep nested structure, never flat key-values.
3. Transform tokens with a token build (for example Style Dictionary) to CSS custom properties and framework theme; automate sync, never hand-copy values.
4. Map variable modes (light/dark) to theme toggles or media queries, not duplicate token files.
5. Extract component props, variants and states as a typed spec matching Figma property names.
6. Use Dev Mode measurements for spacing, typography and asset export; never eyeball values.
7. Auto Layout mapping: direction to flex-direction, gap/padding to gap/padding, fill container to flex:1, hug to fit-content, min/max width preserved.
8. Use Grid for genuinely two-dimensional layouts, Flexbox for one-dimensional flows.
9. Visual QA compares production screenshots with Figma frames for color/token mode, spacing drift, type, and missing hover/focus/disabled states.
10. Anti-patterns: hardcoded colors/spacing/type, skipping Dev Mode, manual token sync, ignoring modes, screenshot-only QA.
11. Record decisions: DTCG format, token pipeline, color space, layout mapping, QA tool, spec format, mode handling.
12. Hand off with component status, token version, known deviations and the exact frames/states covered.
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
