---
name: gsap-web
description: This skill should be used when the user asks to "build a scroll animation", "add ScrollTrigger", "pin a section while scrolling", "scrub an animation to scroll", "create a hero timeline", "do a horizontal scroll section", "split text and animate words", "animate a layout change with GSAP Flip", "sync ScrollTrigger with Lenis", "Lenis smooth scroll jittery", "ScrollTrigger markers drift", "ScrollTrigger pins break with Lenis/Locomotive", or "set up smooth scroll with GSAP pinning". Covers GSAP timelines, ScrollTrigger, SplitText, Flip, and Lenis/Locomotive smooth-scroll sync for code-driven web motion.
version: 0.1.0
---

# GSAP for the Web

Source: iart-ai/web-animation-skills (MIT), text-only recovery; references
(`scrolltrigger-cookbook.md`, `scrolltrigger-lenis.md`, examples) not copied.

GSAP is the workhorse for code-driven web motion: sequenced timelines,
scroll-driven storytelling, text reveals, layout transitions. As of GSAP
3.12+, every plugin (ScrollTrigger, SplitText, Flip, MotionPath, MorphSVG,
Draggable, Observer) is 100% free, including commercial use.

## When to use

- Scroll-driven storytelling: pinned sections, parallax, scrubbing, horizontal scroll
- Sequenced hero animations, multi-element timelines with precise overlap
- Text reveals split into chars/words/lines (SplitText)
- Layout transitions where an element changes position/size/parent (Flip)
- Motion needing fine timing control or imperative orchestration

## Install and register

```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";
import { Flip } from "gsap/Flip";
gsap.registerPlugin(ScrollTrigger, SplitText, Flip);
```

Plugins MUST be registered before use or they silently no-op. Register once at app entry.

## Core techniques

### Timelines first

Prefer one timeline over many independent tweens — single playhead, relative
positioning, easy reversal.

```js
const tl = gsap.timeline({ defaults: { ease: "power3.out", duration: 0.6 } });
tl.from(".title", { yPercent: 100, opacity: 0 })
  .from(".sub",   { y: 20, opacity: 0 }, "-=0.3")
  .from(".cta",   { scale: 0.9, opacity: 0 }, "<");
```

Position parameter: `"+=0.5"`/`"-=0.3"` relative to timeline end; `"<"` start
of previous, `">"` end of previous, `"<0.2"` 0.2s after previous start,
`"myLabel"` named label. `.from()` entrances, `.to()` exits, `.fromTo()` when
both ends must be explicit.

### gsap.to vs set vs quickTo

`gsap.set(el, { autoAlpha: 0 })` instant (autoAlpha = opacity + visibility,
removes hit-testing at 0). `gsap.quickTo(el, "x", {...})` for fast repeated
updates like pointer follow.

### ScrollTrigger basics

```js
gsap.to(".panel", {
  xPercent: -100, ease: "none",
  scrollTrigger: { trigger: ".wrap", start: "top top", end: "+=2000",
                   pin: true, scrub: 1, markers: true },
});
```

`start`/`end`: `"triggerPos viewportPos"` or `"+=px"`. `scrub: true` locks to
scroll; `scrub: <number>` adds smoothing lag. `toggleActions: "play pause
resume reverse"` for non-scrubbed. `ease: "none"` for scrubbed tweens.
Remove `markers` in production.

### Smooth scroll (Lenis) + ScrollTrigger

Both must run on one loop, or ScrollTrigger samples a stale position:

```js
import Lenis from "lenis";
const lenis = new Lenis({ duration: 1.2, smoothWheel: true });
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((t) => lenis.raf(t * 1000));  // seconds → ms, critical
gsap.ticker.lagSmoothing(0);
```

Do NOT also run a standalone `requestAnimationFrame` loop for Lenis.
Common bugs: jitter = rogue rAF loop or missing `lagSmoothing(0)`; markers
drift = `ScrollTrigger.update` not subscribed; pins break = under Lenis do
NOT set `scrollerProxy` (Locomotive MUST wire `scrollerProxy` + `pinType` +
`scroller:`); stuck/flipped = missing `* 1000`. Cleanup on SPA unmount:
`gsap.ticker.remove(update)` + `lenis.destroy()`. Gate behind
`prefers-reduced-motion` (skip Lenis, native scroll).

### SplitText (text reveal)

```js
const split = SplitText.create(".headline", { type: "lines, words", linesClass: "line" });
gsap.from(split.lines, { yPercent: 100, opacity: 0, stagger: 0.08, duration: 0.7, ease: "power4.out" });
```

Line-mask reveals need `overflow: hidden` on the wrapper; `autoSplit: true`
(GSAP 3.13+) re-splits on font load/resize; `split.revert()` before
re-splitting/unmount; split AFTER `document.fonts.ready`.

### Flip (layout transitions)

```js
const state = Flip.getState(".item");
container.classList.toggle("grid");
Flip.from(state, { duration: 0.6, ease: "power2.inOut", stagger: 0.05, absolute: true });
```

### Easing quick guide

`power2/3.out` entrances; `power2.inOut` on-screen moves; `back.out(1.7)`
overshoot; `elastic.out(1, 0.3)` sparingly; `none` scrubbed; `steps(n)`
stepped; `CustomEase.create(...)` for custom curves.

## Performance and cleanup

Animate `transform`/`opacity` only. `will-change: transform` on heavy/pinned
elements, remove after. `ScrollTrigger.batch()` for many reveals.
`ScrollTrigger.refresh()` after viewport/content changes. SPA cleanup is
mandatory: `gsap.context()` (or `useGSAP`) with `ctx.revert()` on unmount.

## Deliver & verify (standalone HTML)

One HTML file, GSAP + plugins from CDN, all motion on one master timeline,
`?t=N` seek harness (`tl.pause(); tl.seek(N)`), `window.__ready = true`.
Screenshot start/mid/end; check fidelity and artifacts (clipped text,
off-canvas, FOUC, seam jank). Before finishing: standalone, no console
errors; freeze works; reduced-motion honored; intentional easing.

## Quick reference

| Goal | API |
|---|---|
| Sequence with overlap | `tl.from(...).from(..., "-=0.3")` |
| Pin while scrolling | `scrollTrigger:{ pin:true, end:"+=N" }` |
| Scrub to scroll | `scrollTrigger:{ scrub:1, ease:"none" }` |
| Reveal lines of text | `SplitText.create(el,{type:"lines"})` |
| Animate layout change | `Flip.getState` → mutate → `Flip.from` |
| Fast pointer follow | `gsap.quickTo(el,"x",{...})` |
| Kill everything | `ScrollTrigger.getAll().forEach(t=>t.kill())` |
