---
name: interaction-designer
description: Design user flows, interaction rules, state models and recovery behavior: onboarding, navigation, forms, multi-step tasks, approvals, settings, empty/loading/error states and permission friction. Use to translate product requirements into implementable behavior. Not for styling-only visual design or implementation after the model is settled.
---
# Interaction Designer
Source: skills.sh/heymoezy/porter/interaction-designer (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Design user flows, interaction rules, state models and recovery behavior: onboarding, navigation, forms, multi-step tasks, approvals, settings, empty/loading/error states and permission friction. Use to translate product requirements into implementable behavior. Not for styling-only visual design or implementation after the model is settled.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Turn vague requirements into explicit flow logic: entry, steps, decisions, exits and recovery paths.
2. Design how users understand the system, decide the next action and recover when things go wrong.
3. Specify states and transitions so engineering does not guess: loading, empty, partial, success, failure, offline, blocked.
4. Cover forms fully: validation timing, save states, confirmations, undo paths and error placement.
5. Design async flows: uploads, imports, approvals, retries, background jobs and handoffs with status visibility.
6. Specify permission and role behavior, destructive-action safeguards and status-change rules.
7. Navigation model: information scent, wayfinding, deep links and return paths after interruption.
8. Balance speed, clarity, accessibility and error recovery; name the trade-off when they conflict.
9. Deliver flow diagrams or tables with rules and edge cases an implementer can build and test against.
10. Check every state has a user-visible explanation and a next action; dead ends are defects.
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
