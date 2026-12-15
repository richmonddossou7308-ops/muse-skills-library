---
name: audit-design-system
description: Analyze, audit, inventory, and document an existing Figma design system through the Figma MCP server — components, variables, tokens, patterns, design debt, usage rules, causal relationships — and create design-system documentation pages in Figma on request. Use when the user asks to audit, inventory, map, document, or find debt in a Figma file, page, frame, component set, or selection. Read-only by default; modify Figma only when the user explicitly asks. Not for designing or building screens — that is design-screens; not for repairing broken variable bindings — that is figma-fix-variable-bindings.
---

# Figma Audit Design System

Source: schudarin/chudarin-design-skills (MIT), text-only recovery; bundled
reference files (analysis framework, checklists, token taxonomy, governance,
documentation structure) were not copied.

Use this skill to analyze real Figma files and help build a tokenized design
system grounded in actual layouts, components, variables, and product flows.

## Operating mode

Work read-only by default. Inspect files, pages, frames, components,
instances, variables, screenshots, libraries, styles, layout structure, and
usage patterns. A read-only `use_figma` script is inspection: run it without
asking; read-only means it only returns data and sets nothing.

Do not create, edit, delete, rename, move, or reorganize Figma content unless
the user explicitly asks. Analyze/audit/find/compare/document/propose/
recommend → stay read-only. Create/add/insert/update/modify/rename/organize/
publish → write tools allowed, but do not modify source product screens
unless specifically asked. Do not analyze the codebase or Code Connect mappings.

## Primary objective

Build design-system knowledge from evidence, not assumptions. For every
important finding, connect: product scenario, user intent, interface
decision, component or pattern, token dependency, design-system rule,
evidence from Figma, confidence level.

## MCP workflow

Load `references/analysis-framework.md` at the start of any file audit (scope
map, file-map table, inventory method, P0–P3 prioritisation) — not copied here.

1. Determine scope: file, page, frame, selection, component set, or flow.
2. Inspect metadata, design context, screenshots, variables, libraries, components.
3. Build a file map.
4. Build a component inventory.
5. Build a token inventory.
6. Build a pattern inventory.
7. Detect repeated UI decisions and infer causal relationships.
8. Separate components, variants, states, patterns, templates, local exceptions, design debt.
9. Recommend tokenization only when a value has repeatable semantic meaning.
10. Produce the requested output or prepare Figma documentation pages.

Tool order when applicable: `get_metadata`, `get_design_context`,
`get_screenshot`, `get_variable_defs`, `get_libraries`,
`search_design_system`, then read-only `use_figma` for what they don't return
(component descriptions/properties, collections, modes, scopes, code syntax,
bindings, unbound fills, unstyled text). Before the first call, load your
tool's Figma API instructions (`figma-use` or MCP resource
`skill://figma/figma-use/SKILL.md`) plus `figma-plugin-api-rules`. If a tool
is unavailable, use the closest available and state what could not be inspected.

## Evidence rules

Each important conclusion: Figma page/frame, node/component name, observed
value or variable, repeated usage count, screenshot reference when useful,
source (script or screenshot), confidence (high/medium/low).

A screenshot shows what is drawn; descriptions, properties, bindings, scopes,
code syntax and modes live in the panel, so findings about them rest on a
script read. Without a script, such findings are low confidence and listed as
not inspected. High: 3+ examples plus component/variable evidence. Medium:
2–3 examples, partial structure. Low: one example or insufficient structure.
Label recommendations; never present them as existing facts.

## Classification rules

Classify every repeated UI element as: primitive token, semantic token,
component token, component, component variant, component state, pattern,
template, local exception, or design debt.

Recommend a component candidate only when it passes the new-component gate
and meets at least one: appears in 3+ places; multiple states; multiple
variants; supports a critical flow; used across product areas; accessibility
implications; should be governed centrally.

## Component analysis

Document purpose, product scenarios, user intent, anatomy, variants, states,
properties, token dependencies, accessibility requirements, usage rules,
do/don't examples, Figma examples, design debt, recommendations.

Check states for interactive components: default, hover, pressed, focused,
disabled, loading, selected, error, success, warning, empty, skeleton.

## Pattern analysis

Component = reusable UI unit with properties, variants, states. Pattern =
reusable solution to a user/product problem, composed of several components.
Template = page/layout structure for a screen type. Example: Input =
component; Search with filters = pattern; Catalog page = template.

## Tokenization methodology

Three layers: primitive (raw values: `color.blue.500`, `space.4`,
`radius.md`, `motion.duration.fast`), semantic (interface roles:
`color.bg.canvas`, `color.text.primary`, `color.border.focus`,
`color.action.primary.bg.hover`, `color.feedback.danger.bg`), component
(`component.button.container.bg.primary.default`,
`component.input.border.color.error`).

Do not create a semantic token only because a raw value repeats. Create one
when the value has a repeatable role, needs centralized governance, appears
across components/patterns, needs mode/theme/brand switching, has
accessibility implications, or is likely to change as a design decision.
Component tokens only when the component needs independent control over
variants, states, modes, or theming. Avoid appearance-based names
(`blueButton`, `grayText`); prefer role-based names.

Figma Variables collections unless the user provides another standard:
Primitive, Semantic, Component, Typography, Motion. Modes: Light, Dark, High
contrast if required. Slash-style names: `color/bg/canvas`,
`component/button/container/bg/primary/default`.

## Figma documentation pages

Create only the pages this run fills; do not modify product screens unless
asked. Clear headings, tables, examples, source references. Existing
documentation boards set the look of new/rebuilt ones — take header, text
styles, colours, spacing and board width in full. A reference library lends
only the way of showing, never its styling over existing boards.

## Default output

Short summary, file map, component inventory, token inventory, pattern
inventory, causal map, design debt, recommended Figma documentation
structure, prioritized next actions. If documentation in Figma is explicitly
requested, create pages/frames instead of only responding in chat.

## Quality gates

Similar elements use the same tokens; variants are not duplicates; states
complete; naming consistent; no raw values where semantic tokens are needed;
token layers not mixed; accessibility states documented; design debt separated
from intentional exceptions; every major conclusion has evidence and confidence.

## Do not

Modify Figma unless explicitly asked; analyze codebase/Code Connect; invent
components without labeling recommendations; treat every repeated value as a
token; create components from one-off layout details; ignore existing
variables/styles/libraries/components; present guesses as facts; overwrite or
restructure product screens without explicit permission.
