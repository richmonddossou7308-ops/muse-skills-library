---
name: work-with-design-systems
description: Inspect, build or extend a design system inside Figma, optionally syncing tokens to code. Inspect mode is a read-only audit with WCAG checks, component scoring, detached-instance detection and handoff docs; build mode creates components with variable bindings and slot composition. Use for 'audit my design system' or 'create design system components'. Not for assembling one screen from an existing system.
---
# Work With Design Systems
Source: skills.sh/natdexterra/work-with-design-systems/work-with-design-systems (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Inspect, build or extend a design system inside Figma, optionally syncing tokens to code. Inspect mode is a read-only audit with WCAG checks, component scoring, detached-instance detection and handoff docs; build mode creates components with variable bindings and slot composition. Use for 'audit my design system' or 'create design system components'. Not for assembling one screen from an existing system.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Choose mode first: inspect (read-only report) or build (create/fix/extend); pause between inspect and build for the user's decision.
2. Load Figma Plugin API rules before any write call; color ranges, font loading and layout sizing errors are the common failures.
3. Inspect: inventory variable collections, modes, text/effect styles, components, variants and library publication status.
4. Score components on naming, variant completeness, variable binding, auto layout, states, documentation and accessibility.
5. Detect detached instances, hardcoded fills/text, missing modes and components that duplicate an existing pattern.
6. Check WCAG contrast for text and essential UI in every mode, not only the default mode.
7. Build: create variables before components; bind fills, spacing, radius and typography to variables, never raw values.
8. Use slot-based composition for flexible components instead of multiplying variants.
9. Write structured component descriptions: purpose, variants, states, usage and accessibility notes.
10. Validate after building: re-read nodes, check bindings resolved, modes switch correctly, instances resize without breaking.
11. Optional code sync only on explicit request: export tokens.css plus an audit script and AI rules file for the codebase.
12. Report separates confirmed defects from recommendations, with counts and affected components.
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
