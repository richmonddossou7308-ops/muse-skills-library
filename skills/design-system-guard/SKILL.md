---
name: design-system-guard
description: Protect UI consistency by reviewing code, pull requests, components or specs against the project's actual design tokens, spacing, typography, color, radius, variants, reusable patterns, dark mode and contrast. Use before implementation when a feature risks new visual primitives. Not for inventing a replacement design system.
---
# Design System Guard
Source: skills.sh/onfloukimson/devkimson-skills/design-system-guard (adapted, standalone; no scripts, accounts or dependencies required).
## When to use
Protect UI consistency by reviewing code, pull requests, components or specs against the project's actual design tokens, spacing, typography, color, radius, variants, reusable patterns, dark mode and contrast. Use before implementation when a feature risks new visual primitives. Not for inventing a replacement design system.
## Inputs to gather first
- The concrete artifact: screens, Figma file, code, prototype, data or brief, with its current state.
- The primary user, their top task, and the decision this work must inform.
- Constraints: design system, brand, platform, regulation, deadline and what must not change.
- Evidence available and its limits: what can be verified directly and what cannot.
## Method
1. Enforce the project's actual tokens and components first; never invent a parallel system to review against.
2. Inspect theme files, CSS variables, framework/Tailwind config and token definitions before judging any value.
3. Inventory shared component libraries and variant APIs; a new variant must justify why existing variants cannot serve.
4. Check typography, spacing, color, radius, shadow and motion values against the established scales; flag arbitrary values with file:line evidence.
5. Compare tables, cards, lists, forms and navigation against representative existing patterns.
6. Verify dark mode and high-contrast behavior for every new surface, including focus rings and disabled states.
7. Check accessibility contrast for the actual foreground/background pairs introduced.
8. Classify findings: token violation, duplicate component, unjustified variant, missing state, theme break, contrast failure.
9. Generate refactoring or implementation code only when explicitly requested; otherwise report and recommend.
10. For each finding give the existing token/component to use instead, so the fix is mechanical.
11. Approve intentional exceptions only when documented with reason and scope; undocumented drift is a finding.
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
