---
name: page-transition-animation
description: This skill should be used when the user asks to "animate page or route transitions", "add a page transition or crossfade between views", "animate route changes in Next.js App Router", "use the View Transitions API", "AnimatePresence exit doesn't fire on navigation", or "Framer Motion exit animation not working". Covers enter/exit page-transition animation with the View Transitions API and Framer Motion, for Next.js App Router and general SPA routing.
version: 0.1.0
---

# Page Transition Animation (Next.js App Router)

Source: iart-ai/web-animation-skills (MIT), text-only recovery; reference
`references/full-examples.md` was not copied.

Implement page enter/exit transitions in the Next.js **App Router**, and fix
the single most common failure: **Framer Motion `AnimatePresence` exit
animations never fire on navigation**. The reason is structural — Next.js
unmounts the old route's content and mounts the new one almost immediately.
`AnimatePresence` can only animate an exit if the exiting element stays mounted
under a persistent wrapper long enough. Two approaches solve this: a
pathname-keyed `AnimatePresence` with the **FrozenRouter** pattern, or the
**View Transitions API** (native / `next-view-transitions`).

## When to use

Use when adding animated page transitions in a Next.js App Router app, when a
Framer Motion `exit` prop does nothing on route change, when an old page
disappears instantly instead of animating out, when choosing between Framer
Motion and the View Transitions API, or when debugging why `AnimatePresence`
won't animate between routes.

## Why exit doesn't fire (the core problem)

`AnimatePresence` detects removal of a direct keyed child. On navigation:

1. The wrapper must persist. If `AnimatePresence` lives in a component that
   itself unmounts, nothing is left to run the exit.
2. The child's key must change per route so it sees "old removed, new added".
3. During the overlap, the outgoing subtree must still render its old content —
   but the App Router has already swapped the route context. FrozenRouter fixes this.

## Solution A: template.tsx + keyed AnimatePresence + FrozenRouter

`template.tsx` remounts on every navigation (unlike `layout.tsx`, which
persists), giving each route a fresh instance — ideal for per-route enter
animations. Combine with a pathname-keyed `AnimatePresence` and FrozenRouter:

- `mode="wait"` finishes the exit before mounting the new page (default mode
  overlaps/crossfades).
- `initial={false}` skips the enter animation on first load (optional).
- `key={pathname}` makes each route a distinct presence.
- FrozenRouter snapshots `LayoutRouterContext` so the outgoing subtree renders
  the previous route's content throughout the exit. Without it, exit skips or
  shows the wrong content.

Note: `LayoutRouterContext` is a Next.js internal; its import path can change
between versions — first thing to fix after an upgrade.

## Solution B: native View Transitions API

The browser captures before/after snapshots — no per-element exit components.
For App Router navigations, `next-view-transitions` integrates the API with
client navigation. Choose View Transitions for simple cross-page fades/morphs
and shared-element transitions (`view-transition-name`) with minimal JS;
choose Framer Motion for fine-grained, orchestrated, interruptible, or
staggered exits. Support is uneven — always guard
`if (document.startViewTransition)`.

## AnimatePresence debug checklist

When exit still won't fire, verify in order:

1. Wrapper stays mounted — in `template.tsx` or a layout-level client component.
2. Stable, changing key — `key={pathname}`; no/unchanging key → no exit.
3. Direct motion descendant — the `exit` element must be a `motion.` component
   child of `AnimatePresence`.
4. `mode="wait"` if old and new should not overlap.
5. FrozenRouter present if the outgoing page flashes new content.
6. `'use client'` on every file using `AnimatePresence`/`usePathname`/`motion`.
7. Single child at a time under `mode="wait"`.

## Deliver & verify (standalone HTML)

Prove the transition shape in one HTML file — two stub "pages" toggled,
animated with `motion` from CDN or `document.startViewTransition` +
`::view-transition` CSS. Pin a phase with `?view=b` / `?phase=exit`,
screenshot source/mid/destination, check exit actually runs, direction/
crossfade matches, no content flash, double mount, FOUC, or jank. Before
finishing: standalone, no console errors; deterministic freeze;
`prefers-reduced-motion` honored (slide → short crossfade); entrances
ease-out, exits ease-in, durations ~0.2–0.4s.

## Quick reference

| Need | Approach |
|---|---|
| Per-route enter animation | `app/template.tsx` (remounts each nav) |
| Exit animation on nav | keyed `AnimatePresence mode="wait"` + FrozenRouter |
| Outgoing page shows old content | FrozenRouter (snapshot `LayoutRouterContext`) |
| Detect route change | `usePathname()` as the key |
| Simple cross-page fade/morph | View Transitions API / `next-view-transitions` |
| Shared-element transition | `view-transition-name` CSS |
| Skip first-load animation | `initial={false}` |

## Gotchas

- `layout.tsx` persists and will NOT remount per route — use `template.tsx`.
- Omitting FrozenRouter flashes the new route's content mid-exit or skips exit.
- `LayoutRouterContext` import path may change across Next versions.
- Without `key={pathname}`, `AnimatePresence` never triggers exit.
- `mode="wait"` on slow exits makes navigation feel laggy — tune ~0.2–0.4s.
- View Transitions API lacks full support; guard `document.startViewTransition`.
- Every transition file needs `'use client'`.
