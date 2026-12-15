---
name: ui-regression
description: Verify requested UI works from entry to outcome across changed surface and dependencies, with a coverage ledger separating functional behavior, rendered quality and runtime health. Use to verify UI changes, test screens/actions, run regression QA or validate a release. Not for open-ended bug hunting or unrelated product audits.
---
# UI Regression
Source: skills.sh/fcakyon/claude-codex-settings/ui-regression (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Verify requested UI works from entry to outcome across changed surface and dependencies, with a coverage ledger separating functional behavior, rendered quality and runtime health. Use to verify UI changes, test screens/actions, run regression QA or validate a release. Not for open-ended bug hunting or unrelated product audits.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Scope to the changed surface and its dependencies; do not expand a small edit into a full product audit.
2. Identify target URL/build, environment, screens, actions, roles, locales and dimensions before testing.
3. Confirm effective URL, candidate revision, browser, viewport, pixel ratio and data source; mark unknown revisions explicitly.
4. Keep a coverage ledger: screen/state, expected outcome, observed result, evidence; track function, rendering and runtime separately as pass/fail/unverified.
5. Inventory before testing and update as results arrive; passing interactions never approve unchecked visuals.
6. Exercise real UI, API and persistence together in an authorized environment; mocked success is not integration proof.
7. Use fixtures or isolated environments for loading, empty, failure and recovery states; never inject failures into production.
8. Use dedicated test accounts; QA alone does not authorize payments, emails or production mutations.
9. When credentials or browser access block a check, record the exact boundary and continue independent checks.
10. Compare baselines only at matching content, state and dimensions.
11. Report coverage honestly: inventoried actions accounted for, blocked checks named, no silent omissions.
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
