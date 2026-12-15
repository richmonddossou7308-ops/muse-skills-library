---
name: figma-fix-variable-bindings
description: Fix detached or missing variable bindings in Figma for typography, padding and spacing, corner radii, and solid fill and stroke colors. Trigger on detached styles, deleted variables, broken bindings, wrong fonts, or hardcoded padding, spacing, radius, or colors. Scan, report, and rebind only after approval.
---

# Figma Fix Variable Bindings

Source: schudarin/chudarin-design-skills (MIT), recovered as text. No bundled
reference files were copied.

## Companions required

This skill writes through the Figma Plugin API, so the tool's own Figma API
instructions must be loaded first, plus `figma-plugin-api-rules` for the
silent-failure patterns this workflow depends on: per-paint color bindings,
per-corner radii, and read-back after every write.

Nodes lose variable bindings when collections are orphaned, libraries update,
or components migrate. Scan four families, then rebind to the correct library
variables: typography on text nodes, padding and spacing on auto-layout
frames, corner radii on any node with radii, and colors on solid fills and
strokes.

## How bindings work

- Typography fields: fontFamily and fontStyle are strings, fontSize and
  fontWeight are floats, plus lineHeight and letterSpacing.
- Padding fields paddingTop, paddingRight, paddingBottom, paddingLeft,
  itemSpacing and counterAxisSpacing are floats.
- Radius fields cornerRadius and the four per-corner radii are floats. When
  corners differ, cornerRadius reads as mixed; bypass the aggregate and
  process the four per-corner properties individually. Mixed is not a skip.
- Color bindings live per paint, not on the node. A solid paint carries its
  color and opacity; the binding sits on that paint. Binding returns a new
  paint object, so clone the array, replace the entry, and reassign fills or
  strokes wholesale; mutating a paint in place silently does nothing.
- Match colors by normalized hex, rounding each channel, so float noise does
  not cause misses. Only solid paints bind; gradient, image and video paints
  are reported, never bound.
- A property can carry dual bindings, remote library plus local; the local
  one wins at render. Removing the remote binding leaves the local one in
  place, and removing a still-referenced variable silently does nothing.
  These are platform limits to report, not fight.

## Workflow and the approval gate

This skill writes to the user's file. Nothing is bound, changed or deleted
before the user has seen the scan and said apply. Scan and resolution are
read-only; applying needs an explicit go-ahead on the report; deleting
variables and collections needs its own separate confirmation, never bundled
into the apply answer.

### Phase 1: unified scan, one call

- One walk collecting all issues, every node operation guarded so one bad
  node cannot abort the scan.
- Skip the root page node's own properties; a page has no bindings, padding
  or radii, so walk only its children.
- Skip FigJam-style node types that throw on binding access, but still
  descend into their children.
- Record, per family: unstyled text nodes with their font and existing
  bindings, padding and radius values that are orphaned-local or hardcoded
  (including zero, which should bind to the None token), and paints that are
  orphaned, hardcoded, mixed, or non-solid.
- Collect orphaned local variable ids and remote bindings for phase 2.

### Phase 2: resolve library variables, one call

- Do not rely on design-system search alone; its index often misses spacing
  and rounding tokens. Enumerate library variable collections directly and
  import the variables of the relevant collections: paddings, spacing, gaps,
  roundings, radii, typography, colors, palette, brand, semantic.
- Resolve orphaned local variable ids, following alias chains, so each one
  is known by name, type, values and collection before matching.

### Report and stop

Before any write, show: per family, how many nodes, how many bind to which
token, how many have no exact match and stay untouched; the unmatched values
and hexes; how many instance nodes are skipped because their master is the
fix surface; and whether orphaned local variables would be deletion
candidates later. Ask in one line whether to apply, and wait. For a whole
page or file, offer one frame first as proof. No apply means the run ends
with the report, which is a complete outcome.

### Phase 3: apply, only after approval

Build value-to-variable maps per family and bind with these matching rules:

- Exact value matching only for padding, spacing and typography. No nearest
  match: a hardcoded 16 binds to the token whose value is 16 or not at all.
- Include zeros: 0 binds to the None token deliberately.
- Ignore negative and sub-pixel values silently. Negative spacing is a
  deliberate overlap; sub-pixel values are scale artifacts. Neither is bound
  nor reported as no-match.
- Large radii are Circle: any radius of 100 or more binds to the Circle
  token, since designers use large sentinels for fully rounded corners.
  Smaller values need exact matching. Values a workspace deliberately keeps
  unbound are read from the project design record or asked about once, then
  reported as intentionally preserved.
- Typography on dual-bound nodes: set the local value to match the library
  value so both resolve identically. Local-only or unbound nodes bind to the
  remote variable.
- Colors: exact hex match only, no nearest-color guessing. Opacity is not
  part of the match; bind the color and report opacity differences
  separately. Non-solid paints are counted for manual review.

Guards while applying:

- Never touch auto spacing, where alignment distributes space between items.
- Process per-corner radii on mixed nodes; do not report them as skipped.
- Skip instance nodes; fix the main component and report the instance count.
- Import each library variable once and cache it outside the walk.
- For colors, rebuild the paint array and reassign once per surface; leave
  paints already bound to a remote color variable alone; skip mixed fills or
  strokes and report them.

### Phase 4: cleanup, separate confirmation

Deleting orphaned local variables and collections is destructive and not
reversible from the API. Do it only when the user confirms that step by name
after seeing the apply report. Expect silent failures when anything still
references a variable.

## Pitfalls

- Team-licensed fonts absent from the sandbox cannot be loaded, but variables
  can still be bound to them.
- fontStyle is the weight name as a string; fontWeight is the numeric weight.
  Libraries typically use fontStyle.
- Page nodes throw on binding access; walk children only.
- Design-system search is incomplete for spacing and rounding; enumerate the
  library directly.
- When setting a value for a mode, iterate all modes of the collection.
- Color matching by raw float under-binds; compare normalized hex.

## Reporting

Close with counts fixed per family, what was skipped and why (auto spacing,
no exact match with the unmatched values listed, mixed surfaces, non-solid
paints, instance total), color matches whose opacity differs, errors with
node ids, and cleanup results. Call out unmatched values that look
semantically equivalent to a token but differ in value; those need a designer
decision, not an automated fix. Mention anything resolved on the fly, so the
next run benefits.
