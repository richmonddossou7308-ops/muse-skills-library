---
name: ux-scenarios
description: Write traced UX scenarios for a new feature or user-facing behavior change: actor, goal, preconditions, action-response steps, alternative and error paths, and acceptance evidence. Use to move to scenario-driven development. Not for an empty project without a product vision, or for visual styling.
---
# UX Scenarios
Source: github.com/ssheleg/super-ux (ux-scenarios) (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Write traced UX scenarios for a new feature or user-facing behavior change: actor, goal, preconditions, action-response steps, alternative and error paths, and acceptance evidence. Use to move to scenario-driven development. Not for an empty project without a product vision, or for visual styling.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Scenarios own truth about behavior: write them before UI, update them in the same change as behavior changes.
2. Each scenario names actor, goal, context, preconditions and the observable outcome that proves success.
3. Write steps as user action to system response pairs; every response must be visible or verifiable.
4. Include alternative paths: cancellation, backtracking, permission denial, empty data and partial completion.
5. Include error paths with recovery: what the user sees, what is preserved, how they retry or exit.
6. Trace scenarios to foundation personas/jobs and to flows/screens; orphan scenarios signal missing design.
7. Keep scenarios reusable across features; parameterize data instead of duplicating near-identical cases.
8. Acceptance evidence per scenario: screen/state, message, persisted result or metric that confirms it worked.
9. Version scenarios with the product; retired behavior retires its scenarios explicitly.
10. Audit code against the scenario base with file/line evidence when verifying implementation.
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
