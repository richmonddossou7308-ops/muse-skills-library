---
name: figma-plugin-api-rules
description: Mandatory prerequisite before any programmatic Figma write. Field-tested pitfalls and patterns for the Figma Plugin API covering nodes, auto-layout, components, instances, text, variables, modes, connectors, annotations, FigJam, and the MCP tool layer, with verification recipes for silent failures. Do not load for tasks that do not touch Figma.
---

# Figma Plugin API Rules

Source: schudarin/chudarin-design-skills (MIT), recovered as text. The bundled
topic references were not copied; where this file routes to a topic, apply the
principles here and note the reference is absent rather than guessing it.

Every rule below is a real case that broke exactly this way, written as
principle, symptom, pattern. Core principle: the MCP plugin sandbox is not
desktop Figma. Fonts, library resolution, page context and multi-property
writes behave differently, and many failures are silent.

## Hard rules

1. The tool's own Figma API instructions load before the first call, always.
   This pack complements them and never replaces them. For detached bindings
   also load `figma-fix-variable-bindings`; for building screens also load
   `design-screens`. If a required skill is missing, say so before starting.
2. Inspect before mutating: read component property definitions, children and
   bounding boxes before writing.
3. Verify every id that came from a prompt or a past session with one
   read-only call before the first write. Passed-in ids are routinely off by
   a few or point at a sibling.
4. Load the topic reference before the first write that uses its API, matched
   on the identifiers in the code about to be sent, not on a guessed topic:
   instance operations, component and variant operations, variable binding
   and modes, text and font operations, layout and geometry, connectors,
   annotations, prototyping, and the MCP environment each have their own
   failure set. The match runs per script: a later script using a new API
   owes its topic read even if earlier scripts did not. Reading headings is
   not a read; the preventing pattern sits under the heading.
5. Prologue for any write batch: set the current page explicitly and load
   every font the batch touches. Both fail opaquely mid-batch when forgotten.
6. Atomic operations: never leave a node half-applied. For multi-property
   rebinds, verify the whole set landed before moving on.
7. Read the result back inside the same call, returning created and mutated
   node ids plus before and after values with variable ids resolved to names.
   A name exposes a wrong binding on sight; a raw id does not. A visual edit
   is not proven by readback: record each affected screen before the batch
   (export hash or full-scale screenshot) and compare after.
8. A thrown error rolls back the whole call, including mutations that visibly
   applied earlier in the same script. After any error, re-read state before
   re-applying, and isolate risky operations in their own call or guard.
9. The sandbox hides invisible instance children by default, unlike the
   documented API default. Hidden descendants are missing from children and
   searches, and a hidden instance reads as childless. To reach a hidden
   node, disable that skipping as the first line of the script. This includes
   nodes the same run hid: a script that hides or unhides inside an instance
   starts with skipping off.
10. Any text leaving for Figma is a publication: component descriptions,
    annotations, node and page names, text layers. No dates, people's names,
    internal code names, internal paths, or phase and version numbers. Sweep
    subtrees after transferring anything by clone.
11. New insight gets recorded: add it to the pack if it is a checkout you
    commit to; if it came with a plugin install, tell the user instead.

## Universal principles

- Node query selectors do not match names containing spaces and have no
  escape syntax. Find such nodes by exact name comparison in a predicate.
- Names are unstable, ids are not: people rename pages and sections while
  the agent works. Address by id taken from a read in this session, fall back
  to name, and throw one named error listing missing ids before mutating.
  An id also dies when the node is deleted by hand between turns.
- New frames arrive with a white fill and content clipping on. Clear the fill
  and lift the clip on structural containers immediately; clipping silently
  cuts child shadows, outside strokes and blur at the wrapper edge, which
  reads as a shadow bug on the child. Keep clipping only on the screen root
  and deliberate masks.
- Appending a child returns nothing; keep the node in a variable before
  setting its properties. Layout sizing only resolves after the node is
  inside its auto-layout parent, and fill sizing on a non-auto-layout parent
  throws and rolls back the call. Order matters: append, resize, then sizing
  modes; wrapping text combines height auto-resize with fill width.
- A fresh auto-layout frame starts at a default square size and hug sizing
  does not recompute after appending; force the collapse explicitly, but
  beware that resizing a fresh frame with new text children in the same script
  can corrupt the text sizing. Split assembly and collapse, or do not resize
  a fresh frame.
- Verify variable ids before writing: resolve each one, compare names with
  expectations, and if one resolves to nothing, enumerate collections and
  find the right id by name. Similar-looking tokens make this error invisible.
- Reading children or type-specific properties on the wrong node type throws
  instead of returning empty, and methods are properties too. Guard with a
  container-type set and membership checks before touching a property. In
  search predicates, the type check must be the first operand.
- Reads right after mutations can be stale: a live node resolves to nothing,
  a container looks empty. Re-check with a fresh scoped walk of the changed
  container, not a page-wide search, which can return a partial subtree and
  hang on large pages. Re-laying an element means deleting the old node
  first, never placing the new one on top.
- Search returns the first match in traversal order, not the most relevant.
  With repeated text, search by stable id or narrow to the right container.
  Search results are fresh wrappers each time, so compare nodes by id only.
- The current page resets to the file's first page at the start of every
  call. Appending without setting the page first silently drops nodes on the
  wrong page, and cloning a node whose source is not on the current page
  inserts the copy there too. Set the page first, or reparent the clone
  immediately and restore its coordinates, since appending does not recompute
  them for the new parent.
- Position new nodes against sibling bounding boxes, and re-check after any
  write that grows a frame. Sibling sections may have different parents, and
  raw coordinates are relative to the immediate parent, so compare using
  absolute transform values, all obtained by one method in one script.
- Delete children in descending index order, capturing references before
  mutating; ascending deletion shifts indices under you.
- Appending a node to another page moves it between pages directly when both
  are addressed by id; no clone dance is needed.
- Switching a variant can carry property overrides from the previous child
  when keys match, and fresh instances never inherit donor overrides, only
  main-component defaults. After any switch or creation, re-read and re-set
  the whole subtree's properties and check it with a screenshot; visibility,
  bindings, icons and text can inherit or reset independently.
- Imported or swapped icons keep the library's default color, and imported
  SVGs arrive with a stray frame fill and black strokes. Recolor explicitly
  after every import or swap and clear the icon frame fill.
- Swapping a component keeps the slot's size, not the new component's, and
  resizing inside an instance is silently ignored. Accept the slot size or
  swap into a matching slot; confirm ambiguous targets with the user.
- Component and variant names in shipped files are unreliable, with typos and
  inconsistent option naming. Match by structure, component key or bound
  variable, never by name string.
- Variable alias resolution is per collection, not cascading: pinning a
  semantic collection does not pin the primitive collection it aliases into,
  which then resolves to its default mode everywhere. Pin every collection
  on the consumer, or resolve through an explicit mode map in read-only
  scripts.
- Adding a mode copies values from the last existing mode, not the default.
  After adding modes, copy values explicitly from the correct donor mode for
  every new mode, including the one that seems obvious.
- Binding a color to a paint resets the paint's own opacity to full and
  returns a frozen object, so fixing opacity in the same call silently does
  nothing. Remember the opacity first, bind in one call, restore opacity on
  a plain copy in a separate call, then read back both binding and opacity.
  Cloning drops opacity the same way. Verify translucent elements by pixel
  sampling when the difference is hard to see.

## Quick scan of common mistakes

- Reading topic files once, or only their headings, instead of per script.
- Retrying font loads for a sandbox-absent licensed font, or substituting a
  fallback before asking whether it can be uploaded to the team.
- Writing to text right after changing its style without loading both fonts.
- Reading a single font name on multi-font text instead of styled segments.
- Assuming a binding applied without reading it back, or checking the
  aggregate radius key instead of the four per-corner fields.
- Treating local bindings in a library file as orphaned; they are correct.
- Deleting a component property without snapshotting instances first.
- Trusting an instance's children as an inventory; hidden descendants are
  missing, so read the main component.
- Looking up pages, variants or variables by remembered name inside a build
  script instead of resolving names first with named errors.
- Declaring a visual edit safe without a before and after comparison.
- Creating text styles and then setting font properties directly, which
  links nothing; bind the style and read back the styled count.
