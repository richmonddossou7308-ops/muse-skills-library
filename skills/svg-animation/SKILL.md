---
name: svg-animation
description: This skill should be used when the user asks to "animate an SVG", "make a line draw itself on", "do a stroke draw-on / signature animation", "morph one shape into another", "move an element along a path", "animate an icon/logo", or "animate an SVG gradient or filter". Covers stroke-dashoffset draw-on, path morphing, motion-along-path, and animated icons/gradients/filters via CSS, SMIL, and GSAP.
version: 0.1.0
---

# SVG Animation

Source: iart-ai/web-animation-skills (MIT), text-only recovery; reference
`references/svg-techniques.md` was not copied.

Crisp, lightweight, infinitely scalable vector motion — ideal for icons,
illustrations, logos, and data marks. SVG can be animated three ways: CSS
(declarative, simple), SMIL (`<animate>` inside the SVG), and JS (GSAP/Web
Animations, for control and morphing). Choose per task.

## When to use

- Stroke "draw-on" of icons, illustrations, signatures, maps
- Shape/path morphing and animated icon state changes (menu ↔ close, play ↔ pause)
- Moving an element along a path (motion path)
- Animated gradients, filters (glow, displacement), and animated logos

## Core techniques

### Stroke draw-on (the staple)

Draw the dash array as long as the path, offset it fully (invisible), then
animate the offset to 0.

```css
.path {
  stroke-dasharray: var(--len);
  stroke-dashoffset: var(--len);
  animation: draw 1.4s ease forwards;
}
@keyframes draw { to { stroke-dashoffset: 0; } }
```

Getting the length: JS `const len = path.getTotalLength();` then set `--len`;
or no-JS trick `pathLength="1"` with `stroke-dasharray: 1; stroke-dashoffset: 1;`
animated to `0`. Reverse (erase) by animating offset back to `len`. Stagger
multiple paths with `animation-delay`. Direction follows the path's point
order; reverse it in the editor or negate the offset sign if it draws backwards.

### Morphing one path into another

Paths interpolate point-by-point, so a naive morph requires both `d`
attributes to have the **same number and type of commands**. Robust approaches:

- **GSAP MorphSVG** (free as of GSAP 3.12) — handles mismatched point counts:
  `gsap.registerPlugin(MorphSVGPlugin); gsap.to("#start", { morphSVG: "#end", duration: 0.8, ease: "power2.inOut" });`
  Convert shapes first with `MorphSVGPlugin.convertToPath("circle, rect, ...")`.
- **Flubber** — standalone interpolators without GSAP, good with React/Framer
  Motion: `interpolate(pathA, pathB, { maxSegmentLength: 2 })`, feed `t` into a tween.
- Hand-authored icon toggles: identical command structure, animate `d`
  directly via Web Animations or CSS `path("...")`.

### Motion along a path

- **GSAP MotionPath** (preferred — control, alignment, scrub):
  `motionPath: { path: "#track", align: "#track", autoRotate: true, alignOrigin: [0.5, 0.5] }`.
  `autoRotate` orients to the tangent; `align` makes coordinates relative to the path.
- **SMIL** (no JS): `<animateMotion dur="3s" repeatCount="indefinite" rotate="auto"><mpath href="#track"/></animateMotion>`.
- **CSS** offset-path: `offset-path: path("M10,80 C...");` with
  `@keyframes move { to { offset-distance: 100%; } }` and `offset-rotate: auto`.

### Animated gradients and filters

Gradients: animate `gradientTransform` (SMIL `animateTransform` translate for
a sheen sweep) or stop offsets. Filters: animate `feDisplacementMap` `scale`
for gooey/wobble, `feGaussianBlur` `stdDeviation` for focus pulls,
`feColorMatrix`/`feFlood` for glow. Filters are paint-heavy — animate
sparingly, prefer `transform`/`opacity`.

## Implementation choice (pick fast)

| Need | Use |
|---|---|
| Single declarative draw/fade | CSS |
| Self-contained, no JS bundle | SMIL (`<animate*>` in the SVG) |
| Coordinated, scrubbable, scroll-tied | GSAP |
| Mismatched-point morph | GSAP MorphSVG or Flubber |
| Path following with rotation | GSAP MotionPath / CSS offset-path |

SMIL caveat: not in IE/old Edge, historically deprecation-flagged; for max
reach or scroll-syncing prefer CSS or JS. Fine for self-contained icon assets
in evergreen browsers.

## Authoring and optimization

- SVGO: keep `viewBox`, drop editor metadata, disable `cleanupIds`/
  `removeViewBox` and ID-renaming plugins; disable `mergePaths`/
  `convertShapeToPath` if animating individual sub-paths.
- Inline the SVG in the DOM (not `<img src>`) so CSS/JS can reach internals.
- Explicit `viewBox`, no fixed `width`/`height`, so the asset scales fluidly.
- Draw-on needs actual strokes (`fill:none; stroke:...`), not filled outlines.
- Respect `prefers-reduced-motion`: gate looping/large motion, keep static final state.

## Deliver & verify (standalone HTML)

One HTML file: inline `<svg>`, one driver (CSS `@keyframes`, GSAP CDN, or
SMIL), plus a `?t=N` seek harness matching the driver (SMIL:
`svg.pauseAnimations(); svg.setCurrentTime(N)`; CSS: negative
`animationDelay` + paused; GSAP: `tl.pause(); tl.seek(N)`). Screenshot
start/mid/end; check fidelity (draw direction, clean morph endpoints) and
artifacts (viewBox clipping, stale dashoffset, FOUC, morph-seam jank). Before
finishing: standalone, no console errors; deterministic freeze; reduced-motion
honored; intentional easing, no accidental `linear` draw-on.
