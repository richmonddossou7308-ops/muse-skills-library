---
name: prototype-to-figma
description: Convert a working code prototype into a structured, reviewable Figma file: explode interaction flows into separate frames, reconcile elements to design-system components and bound variables, and annotate state transitions. Use to turn a prototype into Figma frames or specs for asynchronous review. Not for designing a new interface from a brief.
---
# Prototype To Figma
Source: skills.sh/alima-max/prototype-to-figma-skill/prototype-to-figma (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Convert a working code prototype into a structured, reviewable Figma file: explode interaction flows into separate frames, reconcile elements to design-system components and bound variables, and annotate state transitions. Use to turn a prototype into Figma frames or specs for asynchronous review. Not for designing a new interface from a brief.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Goal one is visual parity: layout, color, spacing, typography, content and icons match the rendered prototype.
2. Base frames on a headless render and serialization of the real prototype, not hand reconstruction from memory.
3. Goal two is a design-system-native result: reconcile captured elements to component instances, bound variables and text styles where the system is published.
4. Explode each interaction flow into separate frames per state: default, hover/focus where relevant, loading, empty, error, success.
5. Annotate every state transition on its node: trigger, condition, destination and side effects.
6. Name frames by flow and state so reviewers can navigate without the author present.
7. Keep a parity checklist per frame: dimensions, tokens used, text styles, icons, content strings.
8. Flag elements that could not be reconciled to the system as explicit gaps, not silent primitives.
9. Adapt output to the Figma client capabilities available; state what could not be created natively.
10. Deliver frame index, flow map, annotation list and unresolved parity gaps.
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
