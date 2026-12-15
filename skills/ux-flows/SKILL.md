---
name: ux-flows
description: Design how users move through a product: task analysis, flow diagrams, screen/state registry, wireframes or Figma mockups, funnels and paywalls, traced to scenarios. Use when adding screens or redesigning a journey. Not for the visual design system or brand voice.
---
# UX Flows
Source: github.com/ssheleg/super-ux (ux-flows) (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Design how users move through a product: task analysis, flow diagrams, screen/state registry, wireframes or Figma mockups, funnels and paywalls, traced to scenarios. Use when adding screens or redesigning a journey. Not for the visual design system or brand voice.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Turn user stories into flows plus a maintained UI map; behavior is decided before interface code.
2. Start with task analysis: goal, entry points, steps, decisions, branches, exits and failure paths.
3. Draw the flow diagram with branches for error, empty, permission and payment states, not only the happy path.
4. Maintain a screen registry: every screen/state described once with purpose, states, coverage and resources; flows reference screens by ID.
5. Specify each screen's states: loading, empty, partial, error, success and blocked, with transitions between them.
6. Funnels and paywalls: show value before the ask, honest pricing, easy exit and recovery after decline.
7. Check reference patterns for the same journey before inventing a new one; adapt, do not copy blindly.
8. Heuristic-evaluate existing flows and trace each redesign proposal to the finding it fixes.
9. Keep flows, screens and scenarios in sync in the same change as any behavior change.
10. Deliver flow diagram, screen registry updates and open decisions with owners.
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
