---
name: design-screens
description: Use when designing, building, or changing a product screen, flow, or component in Figma, an HTML prototype, or product code, including new screens, states, redesigns, and edits to approved work. Not for auditing an existing design system without changing screens.
---

# Design Screens

Source: schudarin/chudarin-design-skills (MIT), recovered as text. The bundled
reference files (setup, state, briefs, ux rules, checks, audit-existing) were
not copied; this file keeps the core workflow only.

## Start from the project, not from assumptions

- The process is universal; everything product-specific is discovered in the
  project. First read the project design record (`.design/design.md`, or the
  legacy `.claude/design.md`). If it is an index of several products, match
  the task to exactly one product row, by file key first, then by task
  markers. Zero or several matches: ask which product, in one line, and wait.
- Before touching Figma, have a link to the frame or page concerned, from the
  request or from the design record. Guessing the file and page is the most
  expensive mistake available: everything after it is built in the wrong place.
- A from-scratch product has no file yet; say where it will be created (plan,
  drafts, named project) in the same message as the first phase, before any
  typography or palette is proposed.

## Where style comes from

- Design system exists: the design system is law; skip direction, typography
  and palette phases.
- No design system but screens exist: derive style from the existing screens.
- Neither: use external references curated by the user; nothing is skipped.
- Record signature traits and approved screenshots in the design record; they
  are the evidence later edits are judged against.

## Medium and mode

- Mediums: Figma (components and variables via the Plugin API, read back every
  binding written), HTML prototypes (served pages outside the product, one
  folder per round, review panel for versions, sizes, themes, scenarios), or
  product code (existing components and tokens, checked against the live DOM,
  computed styles and screenshots across widths and themes).
- Draft mode skips checks for fast rough takes and is marked as unchecked;
  picking a draft switches the task to Design mode.
- Design mode adds an independent read-only critic that did not build the
  screen. Four checks run before the user sees anything: completeness (brief
  and states), accuracy (node properties or DOM/computed styles, tap targets,
  bindings), product style (signature traits, approved screenshots, system
  components, generic defaults), and composition (full-scale screenshots for
  alignment, dead zones, flow consistency).

## Improving a product that already ships

- Capture and audit the current interface before redrawing anything. The audit
  is the baseline every later "this is better" claim is measured against.
- Audit notes are fallible: re-read a note against the screen before designing
  to it, and correct the note when a decision is reversed, so the caption
  never praises a state that no longer exists.

## Default deliverable: one screen

- One screen, done right. Variants only when the user asked in words, when the
  product has no chosen direction yet (discovery), or when there is a genuine
  fork, which is named to the user in one line before building.
- A brief must point to a source to clone, not describe anatomy: a cloned node
  guarantees identical spacing, styles and bindings, while a text description
  invites authoring from scratch, which drifts.

## Working a screen

1. Gather the style source: design record, design system, existing screens,
   or references.
2. Write the brief and check it; carry into it the UX rules that apply to what
   this screen contains (forms, lists, empty states, errors).
3. Build: intent in words first, then the screen, then self-critique and a
   revision pass.
4. Run the checks as a separate read-only pass against node properties or the
   live page, before showing anything. The builder glancing at its own
   screenshot is step 3, not the check.
5. Show the user.
6. Expect the user to hand-finish; the resulting screenshot becomes the saved
   reference. Verify a saved screenshot agrees with a readback of one changed
   property before treating it as the reference; when readback and render
   disagree, the file wins and the render is stale.

## Editing an approved screen

- One element at a time, never a batch of fixes applied together: a wrong
  batch reverts entirely to the saved screenshot.
- A visual difference from grid or convention may be a signature trait, not a
  defect. Without the signature-traits list and saved screenshot, changing
  visual properties is blocked, not cleared: ask about the specific property,
  or fill the list first.
- A property the user did not name is not part of the request. Solve the named
  problem without touching radius, shape, spacing or alignment; if an unnamed
  property truly must change, ask first.
- Approved copy is not silently rewritten under cover of a UI fix; extend the
  same caution to geometry and control shape.

## Skill stack and models

- Load the tool's own Figma API instructions and `figma-plugin-api-rules`
  before any Figma write. Add exactly one visual skill matched to the task
  type if one is actually available in the session; never invent a substitute
  and never install anything to get one. If none is found, say so in one line
  and carry on with the design system and checks.
- Composition, critique and synthesis want the strongest reasoning model;
  mechanics (variables, clones, renames) can use a cheaper one. If the needed
  model is unavailable, stop and ask before switching: approval to keep going
  is not approval to downgrade.

## Red flags: stop

- Calling things identifiable defects without the signature-traits list open.
- Batching element confirmations to save time.
- Treating a silent model swap or tool substitution as low-stakes.
- Assuming an empty constraints list means nothing is off-limits.
- Presenting the link before the critic's verdict exists.
