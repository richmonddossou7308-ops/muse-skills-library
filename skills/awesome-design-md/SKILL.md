# Awesome Design MD

Build UI that matches a real brand design system by reading its DESIGN.md spec and applying its tokens.

Source: awesome-design-md by VoltAgent (VoltAgent/awesome-design-md on GitHub), MIT license, free. The collection holds 134 design systems extracted from public websites, each one a plain-text DESIGN.md with colors, typography, spacing, components and guardrails. The full collection is copied in `references/design-md/<brand>/DESIGN.md`. The full brand index lives in `references/brands.md`.

Use this skill when the user wants a page, app or artifact to look like a named brand, asks for a design system, or says the design looks generic and needs a real reference.

## Pick a design system

- Ask which brand the user wants, or pick the closest match and say which one was picked.

- Read `references/design-md/<brand>/DESIGN.md` for that brand before writing any UI. Popular choices in this collection are linear.app, vercel, stripe, notion, claude, apple, tailwindcss and figma.

- If the brand is not in the collection, say so and pick the closest one, or build from the closest match and say what was substituted.

- Never claim the result is the brand's official design. These are inspired interpretations of publicly visible styles.

## Apply the spec

- Copy the spec into the project only when the user asks for it, as `DESIGN.md` in the project root or in a docs folder.

- Apply the tokens directly: colors, typography scale, spacing, radii, shadows and component rules from the DESIGN.md, in that order.

- Follow the spec's guardrails, such as contrast rules, what never to do, and which fonts have no free fallback. If a font in the spec is proprietary with no fallback, use the closest free system font and say so.

- Verify anything taken from a spec against the live site when the detail matters, because the specs are snapshots and brands change.

- Do not mix tokens from two brands in one screen unless the user asks for it. One brand per screen keeps the result coherent.

## Present the result

- Name the brand used, list the tokens applied, and say what was adapted or left out.

- When the user asks for a different brand, read that brand's DESIGN.md and rebuild from its tokens instead of patching the old ones.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When no brand fits, combine the structure of one brand with the colors of another and say exactly which parts came from each.
