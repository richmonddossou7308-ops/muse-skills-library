---
name: design-system-audit
description: Assess adoption, coverage, repeated patterns, deviations and documented exceptions of a named design system across a defined sample of product artifacts with an as-of boundary. Use for adoption and deviation questions. Not for defining a new system, refactoring, or claiming organisation-wide adoption from an undeclared sample.
---
# Design System Adoption Audit
Source: skills.sh/davekilleen/dex/design-system-audit (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Assess adoption, coverage, repeated patterns, deviations and documented exceptions of a named design system across a defined sample of product artifacts with an as-of boundary. Use for adoption and deviation questions. Not for defining a new system, refactoring, or claiming organisation-wide adoption from an undeclared sample.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Require a named system with a canonical component/token source before starting; without one, there is nothing to audit against.
2. Declare the artifact sample and as-of date up front: which products, screens, repos or files, and the boundary of the claim.
3. Define counting rules: what counts as adoption (instance, import, token reference), coverage denominator, and how partial use scores.
4. Measure component adoption, token adoption and pattern repetition separately; they fail for different reasons.
5. Catalogue deviations by type: hardcoded value, forked component, missing state, renamed token, undocumented exception.
6. Separate documented exceptions (with owner and expiry) from silent drift.
7. Find repeated local patterns that should be promoted into the system, with frequency and consuming teams.
8. Report coverage with the sample stated next to every percentage; never extrapolate beyond the sample.
9. Do not edit components, tokens or records during the audit; changes need a separately confirmed action.
10. Recommend by leverage: highest-frequency deviation, blocked teams, missing components causing forks.
11. Deliver adoption table, deviation register, exception list and promotion candidates with evidence links.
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
