---
name: ui-forge
description: Forge production UI from a Figma design or text/brand brief through five gated stages: Discover, Tokenize, Compose, Animate and Polish. Use when building a landing page, dashboard, mobile UI or component library from scratch or converting Figma to code with design-system consistency. Not for a small local style fix or backend work.
---
# UI Forge
Source: github.com/dxkjuanjuan/ui-forge (skills/ui-forge) (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Forge production UI from a Figma design or text/brand brief through five gated stages: Discover, Tokenize, Compose, Animate and Polish. Use when building a landing page, dashboard, mobile UI or component library from scratch or converting Figma to code with design-system consistency. Not for a small local style fix or backend work.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Stage 1 Discover: extract Figma node tree, components, variables and styles, or derive direction from product type, audience, tone and references.
2. Map Auto Layout to Flexbox, nested Auto Layout to Grid, wrap to flex-wrap; flag absolute positioning for manual responsive work.
3. Verify primary color contrast at least 4.5:1 and confirm AA/AAA target before composing.
4. Gate 1 output: product type, style direction, token source, references, stack, interaction mode and accessibility level.
5. Stage 2 Tokenize: build primitive, semantic and component tokens for color (light and dark together), type, spacing, radius, shadow and motion.
6. Validate every foreground/background pair actually used; do not defer dark-mode tokens.
7. Stage 3 Compose in strict order: layout skeleton, core blocks, reusable components, auxiliary components; never generate everything at once.
8. Scan existing components first and reuse compatible ones instead of regenerating buttons/cards.
9. Include ARIA, keyboard navigation and touch targets at least 44px in component skeletons from the start.
10. Stage 4 Animate by product type: high for landing, low for dashboards, medium for mobile, micro for libraries; always support prefers-reduced-motion.
11. Stage 5 Polish: responsive breakpoints, states, empty/loading/error, focus visibility, overflow with real content lengths.
12. Each phase has a quality gate; on failure roll back one phase, retry at most twice, then report and ask.
13. Skip a phase only with evidence: recent design direction, compatible token system, or compatible component library.
14. Deliver component tree, token file, file structure and gate results, not just code.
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
