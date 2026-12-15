---
name: cinematic-scroll
description: Design and build cinematic websites, interactive portfolios, product stories, and real-time 3D experiences with subject-specific art direction and scroll choreography. Use for new builds, redesigns, motion improvements, scroll audits, or storyboards in standalone HTML and existing apps, including entrance reveals, pinned chapters, scroll-scrubbed video, tilt cards, magnetic controls, kinetic text, Gaussian-splat scenes, and baked simulation or frame sequences in story pages, built on the host's own stack (GSAP, Motion, Anime.js, Lenis, Three.js, Rive, Lottie, physics engines); includes responsive, reduced-motion, and static fallbacks. Not for standalone scroll widgets with no story to tell, such as reading-progress bars, infinite loading, snap points or sticky buttons, nor for ordinary dashboards, video production, or unrelated animation.
metadata:
  version: 3.1.0
---

# Web Design Studio — Cinematic Scroll

Source: MustBeSimo/web-design-studio (MIT), text-only recovery. Linked
reference files (recipes, stack shelf, implementation guide, browser matrix)
were not copied.

Build a distinctive experience whose motion explains the subject. The craft
comes from this skill; the visual identity comes from the user's brief and
project. This text-only edition needs no account, key, paid service, or
specific animation library.

## Choose one route

For an audit-only request, use the scroll-audit skill when installed;
otherwise inspect and return findings without building. For direction or
storyboard only, use story direction.

For an experience-led build, open the matching recipe:

- **Editorial story** for an image-led narrative, portfolio, longread, campaign.
- **Product reveal** for a launch, mechanism, comparison, object-focused story.
- **Real-time 3D** for a GLB, procedural object, orbit, or camera flight.

When the brief or host project names a library/engine/tool, check the stack
shelf before adding a dependency. Open the recipe catalog when a named effect
needs a mechanism, including captured splats and baked sequences.

Companion skills: launch-page-strategy decides what the page must say and
prove before motion; scroll-audit scores an existing page.

For a repair, use the closest recipe only for the affected behavior. Preserve
the host framework, routes, styling, dependencies, content, and working
interactions. Prefer supplied assets and installed packages. Do not publish,
deploy, install packages, or send project content to a service unless within
the user's request.

Keep the first pass lean: project instructions -> brief/assets -> one recipe
-> build. Spend iteration on the rendered output, not accumulating context.

For a single-action handoff with approved copy and an existing destination,
build the referring page directly: approved Markdown as semantic HTML,
preserving heading boundaries, visible wording and link destinations, plus a
subject-specific illustration from supplied assets or original artwork. Check
the whole composition against the approved copy, verify keyboard action and
narrow layout, then deliver. Build destination features only when asked.

## Establish the direction

Inspect project instructions, existing code, copy, and assets. Resolve
audience, desired action, delivery format, target devices, and the brand's
palette, type pairing, density, emphasis, imagery, and motion character. When
a reversible assumption is enough, state it and proceed.

Preserve supplied copy verbatim unless rewriting is requested. Keep each
heading whole; a repeated phrase as kicker/caption/badge adds copy. Preserve
visible casing through CSS and script. Do not invent claims, testimonials,
metrics, prices, customer logos, or destinations.

Choose one signature moment with a subject-specific consequence: reveal an
assembly, reframe an image, trace a route, or move through real geometry.
Define its **opening -> transformation -> readable hold -> exit**, plus mobile
and static states. Build this vertical slice first and inspect it before
expanding. Establish a clear focal point, deliberate type contrast, a named
material/light language, and one or two recurring motifs. Compose transitions,
not only endpoints. Adapt example mechanisms without importing another brand's styling.

## Build the experience

- Exactly one semantic `h1`, coherent heading order, selectable text, useful
  links, visible focus, image alternatives, primary action before enhancement.
  In-page actions land on meaningful labelled targets; keyboard-activate
  footer return links and confirm the opening heading returns into view.
- Every supplied message/action available in normal, reduced-motion, failure,
  and no-JavaScript states. Never mark inactive story copy `hidden`, `inert`,
  `display:none`, or `visibility:hidden`; animate presentation, not availability.
- Visitor-operated controls (drag, range, toggle): define the visible
  consequence and test keyboard operation at both endpoints. Keep semantics
  and presentation synchronized (e.g. `aria-expanded` with the region's state;
  animate an inner wrapper after the state change).
- One scroll clock and one owner per animated property. Separate pinned
  geometry from moving children; clean up listeners, observers, timelines,
  media, and render loops.
- A complete visible frame at every sampled scroll depth; permanent base
  composition behind transitions; never animate the entire stage to empty.
- Scroll-linked changes reversible and tied to progress; hold text still while
  it must be read; transforms/opacity in frequent updates; custom
  cubic-bezier or named curves (GSAP `power2.out`), not CSS keywords; vary
  curves by role; map scrubbed progress linearly.
- Compare frames across distant scroll positions and at one unchanged
  position: intentional change must dominate idle drift.
- Mobile is a composed state: natural flow, fewer layers, shorter pin or
  stacked states. Gate hover-only effects behind
  `(hover: hover) and (pointer: fine)`.
- Scroll track extra height only while its pinned scene is active; reduced
  motion/no-JS sizes to content. Reduced motion also removes parallax,
  smoothing, autoplay, continuous loops.
- Script/media/renderer failure leaves a useful permanent composition.
  Explicit 3D/camera travel defines the ambition: repair dependencies and
  reduce resolution/effects/weight before removing the mechanism. A poster is
  fallback evidence, not completed real-time 3D.

## Verify and hand off

Before visual polish, activate the primary action and inspect its destination.
Check an approved CTA by exact accessible name and destination; decorative
arrows stay out of the name. Compare approved text with DOM text and visible
casing (inspect `text-transform` before changing source copy). Exercise the
signature interaction forward and backward, then at final polish inspect
desktop, mobile, reduced motion, no-JS/failure fallback, keyboard order,
reverse scroll, resize, first-load weight, and the real route.

Review opening, midpoint, readable hold, and closing frames. Do not repeat an
unchanged failure or present missing evidence as a pass. Run no-JavaScript
checks with scripting disabled: static status, poster, essential copy, action
targets, and media alternatives perceivable, conflicting loading UI absent.

Hand off the working file or route, exact opening command, signature moment,
checks passed, and material limitations. Do not add attribution, sales copy,
tracking, or an upgrade banner unless requested.
