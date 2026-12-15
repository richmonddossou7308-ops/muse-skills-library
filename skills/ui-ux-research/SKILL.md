---
name: ui-ux-research
description: Research and adapt UI/UX references for new screens, multi-step flows, substantial redesigns or an explicitly requested style change, preserving the project's visual identity and producing decisions for the screen brief. Use before designing unfamiliar patterns. Not for local visual fixes, which use existing conventions without external research.
---
# UI/UX Reference Research
Source: skills.sh/mattiavalerio/mvskills/ui-ux-research (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Research and adapt UI/UX references for new screens, multi-step flows, substantial redesigns or an explicitly requested style change, preserving the project's visual identity and producing decisions for the screen brief. Use before designing unfamiliar patterns. Not for local visual fixes, which use existing conventions without external research.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Decide what needs research: user goal, platform, steps, information hierarchy and unresolved interaction decisions.
2. Read project instructions, design documentation, theme and nearby screens first; preserve framework and styling conventions.
3. Reuse research already supplied or recorded in the project before searching again.
4. Collect references by pattern problem (navigation, dense table, empty state, checkout), not by surface beauty.
5. For each reference record: pattern, why it works, context it assumes, what must change to fit this product.
6. The project's visual identity stays constant unless the user explicitly requests a style change; adopt patterns inside the existing system.
7. Extend semantic tokens or variants consistently when a new role is needed; preserve established values and language.
8. Reject references that depend on a different user expertise, data density or platform convention without adaptation notes.
9. Produce screen-brief decisions: layout structure, hierarchy, states, interaction rules and open questions.
10. Implementation, tests and review stay with the caller; this skill owns reference research and adaptation decisions.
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
