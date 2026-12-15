---
name: taste-design-system
description: Build and audit design systems as a decision inventory: three-tier tokens (primitive, semantic, component), W3C DTCG format, spacing/type scales, color ramps, component anatomy, documentation, governance and adoption metrics. Use when creating tokens or scaffolding/auditing a component library. Not for a one-off page style.
---
# Taste Design System
Source: skills.sh/madebymustafa/design-taste/taste-design-system (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Build and audit design systems as a decision inventory: three-tier tokens (primitive, semantic, component), W3C DTCG format, spacing/type scales, color ramps, component anatomy, documentation, governance and adoption metrics. Use when creating tokens or scaffolding/auditing a component library. Not for a one-off page style.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Treat the system as an inventory of decisions: every token and component records what was decided, why, and where it applies.
2. Three tiers, never two: primitives hold raw values, semantic tokens hold meaning, component tokens alias semantics per component.
3. Products consume semantic tokens; components never reference primitives directly; chain is component to semantic to primitive to value.
4. If a layer is skipped the system forks: find and repair direct primitive use in components.
5. Write tokens in W3C DTCG JSON when the stack supports it, with types, aliases and descriptions.
6. Define spacing scale from a base unit with named inset/stack/inline roles, not arbitrary pixel values.
7. Define type scale with family, size, weight, line-height and letter-spacing per role; test with real content lengths.
8. Build color ramps per hue, then assign semantic surface/text/border/action roles per mode; validate contrast per used pair.
9. Component anatomy: parts, slots, variants, states, sizes, token bindings, accessibility contract and do/don't examples.
10. Documentation per component: purpose, when to use, when not to, props, examples, accessibility notes, changelog.
11. Governance: owner, proposal route, versioning, deprecation window and migration notes for breaking token/component changes.
12. Adoption metrics: token coverage, component usage vs one-offs, detached/hardcoded value count, exception list with expiry.
13. Audit honesty: mark unused tokens, duplicate values with different names, and components with no consuming product.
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
