---
name: accessible-animation
description: This skill should be used when the user asks to "respect prefers-reduced-motion", "honor reduced motion", "make my animations accessible", "fix vestibular / motion-sickness issues", "add a useReducedMotion hook", "gate GSAP / Framer Motion / Lenis for reduced motion", or "meet WCAG 2.3.3 / C39". Provides tiered (not all-or-nothing) reduced-motion patterns in CSS and JS.
version: 0.1.0
---

# Accessible Animation (Reduced Motion, Tiered)

Source: iart-ai/web-animation-skills (MIT), text-only recovery; reference
`references/patterns.md` was not copied.

Honor `prefers-reduced-motion: reduce` as a *graceful degradation*, not a kill
switch. The OS-level setting signals that *vestibular-triggering* motion causes
nausea, dizziness, or migraines. Remove the dangerous motion while keeping
orientation cues.

## When to use

Use when adding or auditing animation in a web UI, when a user reports motion
sickness or WCAG findings, or when integrating animation libraries (GSAP,
Framer Motion, Lenis smooth scroll, Anime.js, CSS keyframes) into an
accessible product.

## The core principle: tier motion, do not nuke it

Removing *all* animation is a common over-correction: instant state changes
make elements teleport and remove affordances (focus rings, loading spinners).
Sort every animation into three tiers:

- **Tier 1 — Remove entirely (vestibular triggers).** Parallax; large-area
  slides/translates across the viewport; scale/zoom of large elements; 3D
  rotation and spin; continuous auto-playing carousels and marquees;
  smooth-scroll hijacking (Lenis/Locomotive); scroll-jacked pinned scenes;
  motion-path animation; anything that moves a large portion of the screen or
  implies depth/self-motion.
- **Tier 2 — Soften / shorten.** Replace movement with a short opacity fade
  (≤200ms). Keep the *fact* of a transition, strip the displacement. Replace a
  600ms slide-in-from-left with a 150ms cross-fade.
- **Tier 3 — Always keep.** Opacity fades, color/background transitions,
  focus-ring transitions, loading indicators, and motion *essential* to
  meaning (WCAG allows essential animation).

## CSS layer: media-query gating

Write motion as the default, then override under the reduce query. Prefer a
global safety net plus targeted overrides.

```css
/* Do NOT set 0s blindly — it can break JS waiting on transitionend. Use 0.01ms. */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

Layer *intentional, tiered* overrides on top so Tier 3 motion survives:

```css
.card { transition: transform 400ms ease, opacity 400ms ease, background-color 200ms ease; }
@media (prefers-reduced-motion: reduce) {
  .card { transition: opacity 150ms ease, background-color 150ms ease; } /* Tier 2+3 */
  .parallax-layer { transform: none !important; }  /* Tier 1: remove */
  .hero-zoom { animation: none !important; }       /* Tier 1: remove */
}
```

Use the *positive* query `(prefers-reduced-motion: no-preference)` to opt
motion IN — the safest pattern for elaborate effects: static/visible by
default, animate only when allowed.

## JS layer: matchMedia gating

CSS cannot gate JS-driven animation (GSAP timelines, Framer's `animate`,
canvas/WebGL, Lenis). Read the same signal via `matchMedia` and react to live
changes (users toggle the OS setting without reloading).

```js
const REDUCE_QUERY = '(prefers-reduced-motion: reduce)';
export function prefersReducedMotion() {
  return typeof window !== 'undefined' && window.matchMedia
    && window.matchMedia(REDUCE_QUERY).matches;
}
export function onReducedMotionChange(cb) {
  const mq = window.matchMedia(REDUCE_QUERY);
  const handler = (e) => cb(e.matches);
  mq.addEventListener('change', handler);
  return () => mq.removeEventListener('change', handler);
}
```

Library gating: GSAP via `gsap.matchMedia()` with `motionOK`/`motionReduce`
conditions (full move vs 0.15s fade); Lenis — do not instantiate at all when
reduced.

## React: a `useReducedMotion` hook

State from `matchMedia`, synced in `useEffect` after hydration (initialize SSR
state to `false` to avoid hydration mismatch), `change` listener with cleanup.
In Framer Motion, branch `initial`/`transition` on the hook: reduced →
opacity-only, 0.15s; otherwise movement + 0.5s. Framer Motion also ships its
own `useReducedMotion()`.

## WCAG mapping

- **2.3.3 Animation from Interactions (AAA).** Interaction-triggered motion
  must be disable-able unless essential; honoring `prefers-reduced-motion` is
  the standard technique.
- **C39 (CSS technique).** Use the `prefers-reduced-motion` query to prevent motion.
- **2.2.2 Pause, Stop, Hide (A).** Auto-playing motion >5s must offer
  pause/stop regardless of the media query.

## Deliver & verify (standalone HTML)

One HTML file with full motion AND tiered reduced-motion overrides, a seek
harness (`?t=N`) plus `?reduce=1` to force the reduced path. Screenshot BOTH
states mid-animation (Playwright `--reduced-motion=reduce` for the CSS layer)
and confirm Tier-1 gone, Tier-2 a short fade, Tier-3 surviving. Before
finishing: no console errors; no teleporting; >5s auto-motion has a pause
control; reduced fades ≤200ms; `0.01ms` not `0s`.

## Quick reference

| Motion type | Tier | Reduced behavior |
|---|---|---|
| Parallax / depth | 1 | Remove (`transform: none`) |
| Large slide / translate | 1 | Remove or replace with fade |
| Scale / zoom (large) | 1 | Remove |
| Spin / 3D rotate | 1 | Remove (`animation: none`) |
| Auto carousel / marquee | 1 | Stop + pause control (2.2.2) |
| Smooth-scroll (Lenis) | 1 | Don't instantiate |
| Small slide / pop-in | 2 | Cross-fade ≤200ms |
| Opacity fade | 3 | Keep (shorten if long) |
| Color / focus-ring transition | 3 | Keep |
| Loading spinner | 3 | Keep (essential feedback) |

## Gotchas

- `animation-duration: 0s` can break `animationend`/`transitionend` listeners; use `0.01ms`.
- The global `*` reset alone over-removes Tier 3; layer intentional overrides.
- Forgetting `animation-iteration-count: 1` leaves infinite spins churning.
- No media query covers JS/canvas/WebGL — gate with `matchMedia`.
- Without a `change` listener the page keeps a stale preference.
- SSR: reading `matchMedia` during render throws/mismatches; sync in an effect.
- Auto-playing motion needs a visible pause control even with reduced-motion off.
