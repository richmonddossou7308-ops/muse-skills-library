---
name: 60fps-animation
description: This skill should be used when the user asks to "fix janky CSS animation", "make animation 60fps", "stop layout thrashing", "animate width/height/top/left smoothly", "convert animation to transform", "animate box-shadow performantly", "animate height auto", "FLIP animation", or "why is my scroll/hover animation choppy".
version: 0.1.0
---

# Performant Web Animation

Source: iart-ai/web-animation-skills (MIT), text-only recovery; reference
`references/patterns-and-profiling.md` was not copied.

Eliminate the #1 cause of janky web animation: animating properties that force
the browser to recalculate layout (reflow) or repaint on every frame. The
browser renders in stages — **layout → paint → composite**. Animating `width`,
`height`, `top`, `left`, `margin`, `padding`, `box-shadow`, or `filter`
re-runs layout and/or paint each frame, blocking the main thread. Animating
**`transform`** and **`opacity`** runs entirely on the compositor (often the
GPU), skipping layout and paint, which is what makes animation smooth at
60/120fps.

## When to use

Use when an animation stutters or drops frames, when a hover/scroll effect
feels heavy, when animating size/position/shadow, when a layout change needs
to animate smoothly (cards reordering, an element moving between containers),
when animating `height: auto`, or when reviewing animation code for
performance.

## Core rule: animate only transform and opacity

| Animating (expensive) | Triggers | Replace with (cheap) |
|---|---|---|
| `width` / `height` | Layout + Paint | `transform: scaleX()/scaleY()` (+ FLIP for true size) |
| `top` / `left` / `margin` | Layout + Paint | `transform: translate()` |
| `box-shadow` | Paint | Animate `opacity` of a pseudo-element holding the shadow |
| `filter: blur()` | Paint (heavy) | Cross-fade two layers via `opacity`, or accept sparingly |
| `background-position` | Paint | `transform: translate()` on a child layer |
| `color` / `background` | Paint | Often acceptable; or cross-fade layers |

### Position and size via transform

```css
/* BAD: animates layout every frame */
.box { transition: left 300ms, width 300ms; left: 0; width: 100px; }
.box:hover { left: 200px; width: 200px; }
/* GOOD: compositor-only */
.box {
  transition: transform 300ms ease;
  transform: translateX(0) scaleX(1);
  transform-origin: left center;
}
.box:hover { transform: translateX(200px) scaleX(2); }
```

`scaleX` distorts inner content (text stretches). For true resizing without
distortion, use **FLIP**.

## Cheap box-shadow via pseudo-element opacity

Animating `box-shadow` repaints a large blurred region every frame. Instead
paint the shadow once on a `::after`, then animate only its `opacity`.

```css
.card { position: relative; }
.card::after {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  box-shadow: 0 12px 28px rgba(0,0,0,0.35);
  opacity: 0;
  transition: opacity 300ms ease;
  pointer-events: none;
}
.card:hover::after { opacity: 1; }
```

The blurred shadow is rasterized once; hovering only changes a compositor
opacity — smooth at any frame rate.

## FLIP: animate layout changes cheaply

FLIP (First, Last, Invert, Play) animates a *layout* change (reorder, resize,
move between containers) using only `transform`. Measure where the element was
(First) and will be (Last), apply an inverting transform so it visually
appears unmoved, then animate the transform back to identity (Play). The DOM
ends in its real final layout; the motion is pure compositor work.

```js
function flip(el, mutate) {
  const first = el.getBoundingClientRect();   // First
  mutate();                                    // change the DOM/layout
  const last = el.getBoundingClientRect();     // Last
  const dx = first.left - last.left;
  const dy = first.top - last.top;
  const sx = first.width  / last.width;
  const sy = first.height / last.height;
  el.animate(
    [
      { transformOrigin: 'top left',
        transform: `translate(${dx}px, ${dy}px) scale(${sx}, ${sy})` }, // Invert
      { transformOrigin: 'top left', transform: 'none' },               // Play
    ],
    { duration: 300, easing: 'cubic-bezier(0.2, 0, 0, 1)' }
  );
}
// usage: animate an element moving to a new grid position
flip(card, () => targetContainer.appendChild(card));
```

The Web Animations API `animate()` runs the transform on the compositor. For
many elements, batch all `getBoundingClientRect()` reads *before* any mutation.

## Animating height: auto

```css
/* Modern (Chrome 129+/supporting browsers) */
.panel {
  interpolate-size: allow-keywords;
  height: 0;
  overflow: clip;
  transition: height 300ms ease;
}
.panel.open { height: auto; }
```

```css
/* Robust fallback today: CSS grid 1fr -> 0fr */
.wrapper {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows 300ms ease;
}
.wrapper.open { grid-template-rows: 1fr; }
.wrapper > .content { overflow: hidden; min-height: 0; }
```

Keep the grid technique as the cross-browser default; use
`interpolate-size: allow-keywords` / `calc-size(auto, size)` where supported.

## Avoid layout thrashing (batch reads, then writes)

Reading a layout property after a write forces a *synchronous* reflow.
Interleaving reads and writes in a loop can run dozens of forced reflows per
frame. Batch all reads first, then all writes; for frame-synced work, read in
a `requestAnimationFrame` callback.

## will-change: use sparingly

`will-change: transform` promotes an element to its own compositor layer ahead
of time, but every promoted layer costs GPU memory. Apply just before the
animation, remove it after (`will-change: auto`) when idle, never blanket-apply
to many elements, and never leave it permanently on large/numerous nodes.

## Deliver & verify (standalone HTML)

The deliverable is **one self-contained `.html`** that opens directly in a
browser. Verification is two-pronged: the frame must look right *and* be cheap
to produce (compositor-only).

- One `.html`, deps via CDN if any, animation driven by CSS
  transitions/`@keyframes` or the Web Animations API.
- A freeze mechanism so a screenshot lands on a deterministic frame:
  CSS `@keyframes` → `?t=N` sets `animationDelay`/`animationPlayState: paused`;
  WAAPI/JS → `anim.pause(); anim.currentTime = N*1000`.
- Open headless at start / mid / end, screenshot each; confirm no clipped or
  stretched text and FLIP lands on the real layout.
- Confirm compositor-only: DevTools Performance shows no purple "Layout" or
  green "Paint" band per frame, only "Composite Layers"; FPS overlay stays 60.

Before finishing: opens standalone with no console errors; only
`transform`/`opacity` animate per frame; screenshotted at start/mid/end;
holds 60fps; `prefers-reduced-motion` honored.

## Quick reference

| Goal | Do this |
|---|---|
| Move element | `transform: translate()` |
| Resize without distortion | FLIP with `transform` |
| Shadow on hover | Animate `opacity` of shadow pseudo-element |
| Expand to content height | grid `0fr→1fr`, or `interpolate-size: allow-keywords` |
| Many elements moving | Batch `getBoundingClientRect` reads, then writes |
| Smooth animation start | `will-change` just-in-time, remove when idle |

## Gotchas

- `scaleX/scaleY` stretches text and children; use FLIP when content must stay crisp.
- `transform` percentages are relative to the element's own box, not the parent.
- Overusing `will-change` or `translateZ(0)` creates too many layers and *hurts* performance.
- `filter` and `backdrop-filter` are still expensive; cross-fade via opacity.
- The grid `1fr→0fr` content must have `overflow: hidden` and `min-height: 0`.
- Always gate non-essential motion behind `@media (prefers-reduced-motion: reduce)`.
