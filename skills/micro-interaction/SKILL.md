---
name: micro-interaction
description: This skill should be used when the user asks to "add a hover/press effect", "animate a toggle or switch", "build an animated like button", "make a toast/snackbar slide in", "animate a drawer or modal", "animate list reordering or add/remove", "do a shared-element layout transition", or "polish UI feedback". Covers UI motion with Framer Motion (motion/react) and modern CSS.
version: 0.1.0
---

# Micro-interactions (UI Motion)

Source: iart-ai/web-animation-skills (MIT), text-only recovery; references
`references/framer-motion-recipes.md` and `references/css-recipes.md` not copied.

Small, functional motion that makes an interface feel responsive and alive:
hover/press/focus feedback, toggles, toasts, drawers, and list/layout
animation. The goal is feedback and continuity, not decoration.

## When to use

- Hover/press/focus feedback; toggles, checkboxes, like/heart buttons
- Toasts/snackbars, drawers, modals, tooltips, accordions (enter/exit)
- List add/remove/reorder; shared-element ("magic move") layout transitions
- Loading → success → error state transitions

## Principles (apply to all of it)

- Duration: UI micro-interactions live in **100–250ms**. Over ~400ms feels laggy.
- Animate `transform` and `opacity` only — GPU-composited. Avoid
  `width/height/top/left`; use `scale` or layout animation.
- Give **instant** press feedback: `scale: 0.96` on tap with a fast spring.
- Asymmetric timing: enter slightly slower (ease-out), exit faster (ease-in).
- Respect `prefers-reduced-motion`: keep opacity, drop large movement.
- Easing defaults: entrances `cubic-bezier(0.16, 1, 0.3, 1)`; tasteful
  overshoot `cubic-bezier(0.34, 1.56, 0.64, 1)`; standard move
  `cubic-bezier(0.4, 0, 0.2, 1)`.

## Framer Motion (motion/react) essentials

As of v11+, import from `motion/react` (`framer-motion` still works).

### Gestures and springs

```jsx
import { motion } from "motion/react";
<motion.button
  whileHover={{ scale: 1.03 }}
  whileTap={{ scale: 0.96 }}
  whileFocus={{ boxShadow: "0 0 0 3px rgba(59,130,246,.5)" }}
  transition={{ type: "spring", stiffness: 400, damping: 30 }}
/>
```

Higher `stiffness` = faster; higher `damping` = less bounce. 400/30 is a
snappy UI default; `damping: 12` for visible bounce.

### Enter / exit with AnimatePresence

Exit animations require `AnimatePresence` wrapping conditionally-rendered
children, each with a stable `key`, and `initial`/`animate`/`exit` props
(e.g. opacity 0/y 8 → 1/0 → 0/8, 0.2s, ease `[0.16, 1, 0.3, 1]`). For
toasts/lists use `mode="popLayout"` so removed items don't hold space exiting.

### Layout animation (the superpower)

`layout` automatically animates position/size changes using transforms —
reordering, expanding cards, grid↔list:
`<motion.li layout transition={{ type: "spring", stiffness: 500, damping: 40 }} />`.
Shared-element transition: same `layoutId` on two elements, Framer Motion
animates between them as one mounts and the other unmounts ("magic move").

Gotcha: plain `layout` distorts `border-radius` and text during scale. Add
`layout` to direct children that should counter-scale, prefer
`borderRadius`/`boxShadow` as motion values, or `layout="position"`.

## Pure CSS path (no JS, including discrete properties)

```css
.toast {
  transition: opacity 0.2s ease, transform 0.2s ease;
  transition-behavior: allow-discrete;
}
.toast[hidden] { display: none; }
@starting-style {
  .toast { opacity: 0; transform: translateY(8px); }
}
```

`@starting-style` defines before-open values; `transition-behavior:
allow-discrete` lets `display`/`overlay` participate so exits run before
removal. Baseline in Chrome/Edge/Safari; provide a no-animation fallback.
Always include a reduced-motion guard (`0.01ms` durations under
`prefers-reduced-motion: reduce`).

## State, not just decoration

Loading → success → error should be one continuous motion (button morphs
spinner → checkmark), not a jump cut. Keep the element mounted and animate
between states so the eye tracks the same object.

## Deliver & verify (standalone HTML)

One HTML file: markup plus CSS transitions/`@starting-style`, or an inline
module importing React + `motion` from CDN. Interactions are state-driven:
pin a deterministic state with `?state=open` (CSS `[data-state="open"]` or
controlled prop), screenshot idle/hover/open, check press feedback reads
instant, exit runs before unmount, no `layout` distortion, toast not holding
space, no FOUC/jank. Before finishing: standalone, no console errors;
reduced-motion honored; enter ease-out / exit ease-in; durations 100–250ms.

## Quick reference

| Need | Approach |
|---|---|
| Press feedback | `whileTap={{ scale: 0.96 }}` spring 400/30 |
| Enter/exit | `AnimatePresence` + `initial/animate/exit` |
| Reorder / resize | `layout` prop (spring) |
| Magic move | shared `layoutId` |
| Toast stack | `AnimatePresence mode="popLayout"` |
| No-JS enter | `@starting-style` + transition |
| Animate to display:none | `transition-behavior: allow-discrete` |
| Accessibility | `prefers-reduced-motion` guard always |
