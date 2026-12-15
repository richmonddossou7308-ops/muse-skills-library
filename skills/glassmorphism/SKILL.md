---
name: glassmorphism
description: This skill should be used when the user asks to "add a glassmorphism effect", "frosted glass UI", "Apple liquid glass style", "frosted blur card", "translucent glass panel animation", "make a frosted nav bar", "build a glass modal/dialog", "animate a glass card on hover", or "add a refracting liquid-glass hero". Covers frosted translucent panels with backdrop-filter blur, edge/specular highlights, SVG liquid-glass refraction, motion on hover/scroll/enter, and accessible reduced-transparency fallbacks.
version: 0.1.0
---

# Glassmorphism (Frosted & Liquid Glass)

Source: iart-ai/web-animation-skills (MIT), text-only recovery; reference
`references/glass-recipes.md` was not copied.

Translucent, frosted UI: panels you can see through, blurred so the backdrop
reads as soft color, rimmed by a bright edge of light, floating on layered
shadow. The 2026 "liquid glass" evolution adds refraction plus moving
specular highlights. The goal is depth and material, not just opacity.

## When to use

- Frosted cards, nav bars, sidebars, modals/dialogs, toolbars over busy/photo backgrounds
- Login/hero panels and overlays layered above the page
- Apple-style "liquid glass" heroes: refracting surfaces with a specular sweep
- Hover/scroll/enter motion on glass — frost deepening, highlight brightening, lifting
- Content that must read as floating glass while staying legible

## The four ingredients of believable glass

Glass is never one property. Every panel needs all four:

1. **Frost** — `backdrop-filter: blur()` plus `saturate()`.
2. **Translucency** — `background` alpha ~0.08–0.18, never opaque, never clear.
3. **Edge of glass** — hairline border *brighter* than the fill, lit top-left → dim bottom-right.
4. **Depth** — layered `box-shadow`: ambient drop + `inset` top highlight + bottom shade.

```css
.glass {
  background: rgba(255, 255, 255, 0.12);
  backdrop-filter: blur(16px) saturate(160%);
  -webkit-backdrop-filter: blur(16px) saturate(160%); /* Safari */
  border-radius: 20px;
  border: 1px solid rgba(255, 255, 255, 0.25);
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.25),
    inset 0 1px 0 rgba(255, 255, 255, 0.35),
    inset 0 -1px 0 rgba(0, 0, 0, 0.12);
}
```

Frost tiers: light chrome `blur(8–12px)`/alpha `0.08–0.14`; heavy modal/login
`blur(24–40px)`/alpha `0.10–0.18`. Dark glass: fill `rgba(0,0,0,0.3)`.
**`backdrop-filter` only blurs content behind the element** — over a flat
color it does nothing; glass needs a busy backdrop (image, gradient, video).

## Specular edge highlight and anti-banding grain

A flat border is dead. Draw a masked 1px ring with a lit corner via
`::before`, and dither gradient **banding** with a faint `feTurbulence` noise
overlay via `::after` at `opacity ≤ 0.06`.

## Motion: animate the glass, not the geometry

Animate the *qualities* — frost deepening, highlight brightening, panel
lifting — so it reads as the surface "leaning into the light."

```css
.glass {
  transition: backdrop-filter .4s ease, background .4s ease,
              box-shadow .4s ease, transform .4s cubic-bezier(.16,1,.3,1);
}
.glass:hover {
  backdrop-filter: blur(24px) saturate(180%);
  background: rgba(255,255,255,.18);
  transform: translateY(-4px);
  box-shadow: 0 16px 48px rgba(0,0,0,.3), inset 0 1px 0 rgba(255,255,255,.5);
}
```

- **Entrance**: `[data-enter]` transition with `@starting-style { backdrop-filter: blur(0); opacity: 0; transform: translateY(16px) }`.
- **Specular sweep**: skewed white gradient animated across the surface.
- **Caveat**: animating blur radius re-blurs every frame — most expensive.
  If hover janks, animate `transform`/`box-shadow`/`background`, keep blur delta small or snap it.

## Liquid glass — SVG refraction (the 2026 look)

Drive `feDisplacementMap` from animated `feTurbulence`, applied via `filter`
layered over a `backdrop-filter` frost. `scale` = refraction strength (8–14
subtle, 20–30 pronounced, >40 molten). Lower `baseFrequency` = larger, slower
waves. Keep `animate` `dur` long (12–20s). Heavy — **one** hero element, not a grid.

```svg
<svg width="0" height="0" style="position:absolute"><filter id="liquid-glass">
  <feTurbulence type="fractalNoise" baseFrequency="0.008 0.012" numOctaves="2" seed="3" result="n">
    <animate attributeName="baseFrequency" dur="18s"
             values="0.008 0.012;0.012 0.008;0.008 0.012" repeatCount="indefinite"/>
  </feTurbulence>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="22" xChannelSelector="R" yChannelSelector="G"/>
</filter></svg>
```

## Performance — backdrop-filter is expensive

Limit glass count (a dozen tanks scroll FPS); promote heavy glass to its own
layer and remove `will-change` after; never stack `backdrop-filter` elements;
cap radius (>40px over large areas is worst case) and panel size.

## Accessibility — non-negotiable

```css
@media (prefers-reduced-transparency: reduce) {
  .glass { background: #1a1a2e; backdrop-filter: none; -webkit-backdrop-filter: none; }
  .glass::after { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  .glass { transition: none; }
  .liquid { filter: none; }
}
@supports not (backdrop-filter: blur(1px)) {
  .glass { background: rgba(30,30,50,.85); }
}
```

Contrast over busy backgrounds: add a semi-opaque scrim/darkening gradient
under text, verify ≥ 4.5:1 body / ≥ 3:1 large against the *brightest* backdrop region.

## Deliver & verify (standalone HTML)

One HTML file with a real busy backdrop, glass markup/CSS, inline SVG filter
if liquid. `?state=hover` forces hover look; `?t=N` freezes CSS animations
(`document.getAnimations()`) and SVG refraction (`pauseAnimations`/
`setCurrentTime`). Screenshot rest/hover and a frozen loop frame; confirm
blur + edge highlight visible, no banding, contrast holds; then verify the
reduced-transparency solid fallback renders legibly.

## Quick reference

| Need | Approach |
|---|---|
| Base frost | `backdrop-filter: blur(16px) saturate(160%)` + alpha bg |
| Edge of glass | brighter `border` + masked `::before` lit-corner ring |
| Float / depth | `box-shadow` drop + `inset` top highlight & bottom shade |
| Kill banding | `feTurbulence` noise `::after`, `opacity ≤ .06` |
| Hover motion | transition `transform`/`box-shadow`/`background`, small blur delta |
| Entrance | `@starting-style { backdrop-filter: blur(0); opacity:0 }` |
| Liquid refraction | `feDisplacementMap` ← animated `feTurbulence`, via `filter` |
| Specular sweep | skewed white gradient animated across surface |
| Safari | always pair `-webkit-backdrop-filter` |
| Reduced transparency | solid opaque panel, drop grain |
| No backdrop-filter | `@supports not (...)` opaque-enough fallback |
