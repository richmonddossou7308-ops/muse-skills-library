---
name: ux-review
description: Review an existing UI for design consistency, category gaps or usability failures, or build a redesign baseline, using Audit, Evaluate or Heuristic modes with explicit evidence. Use when judgments must be supported by captured screens or dated category observations. Not for conversion/pricing negotiation or unsupported opinion.
---
# UX Review (Evidence Modes)
Source: skills.sh/jimnguyendev/jimmy-kit/ux-review (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Review an existing UI for design consistency, category gaps or usability failures, or build a redesign baseline, using Audit, Evaluate or Heuristic modes with explicit evidence. Use when judgments must be supported by captured screens or dated category observations. Not for conversion/pricing negotiation or unsupported opinion.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Choose mode by decision: Audit (extract visual patterns), Evaluate (compare with category), Heuristic (usability failures).
2. A focused review does not require the full chain; a full redesign may combine modes in order.
3. Audit mode: extract actual colors, type, spacing, components and inconsistencies from supplied or captured screenshots; filenames are not evidence.
4. Evaluate mode: compare current-state evidence with dated category observations; classify keep/change with priorities.
5. Heuristic mode: assess flow, spec or implementation and report concrete findings with severity and PASS / FAIL / UNVERIFIABLE checks.
6. Mark anything the evidence cannot prove as UNVERIFIABLE instead of guessing.
7. Apply core heuristics plus accessibility checks; widen to the full heuristic set for architect-level reviews.
8. Every judgment cites the screen, region or observation behind it; unsupported UI judgments are the failure this skill exists to stop.
9. Baseline output for redesign: current system inventory, observed coverage, inconsistencies and usability failures to fix or preserve.
10. Keep conversion and stakeholder-negotiation questions out; route them to a CRO audit.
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
