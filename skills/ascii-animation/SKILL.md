---
name: ascii-animation
description: This skill should be used when the user asks to "make an ASCII animation", "build a terminal/CLI intro or loader", "convert an image or video to ASCII art", "add an ASCII shader/post-effect to a canvas or Three.js scene", "create retro/hacker text-character motion", or "animate text characters with a brightness ramp". Covers generative ASCII fields, image/video/3D-to-ASCII, and animated character art for both web and terminal.
version: 0.1.0
---

# ASCII Animation

Source: iart-ai/web-animation-skills (MIT), text-only recovery; reference
`references/rendering.md` and script `scripts/img-to-ascii.mjs` were not copied.

Render motion entirely with text characters. ASCII output is extremely
lightweight, distinctive, and works in browsers (`<pre>`/canvas), terminals
(ANSI), and over any 3D scene (Three.js `AsciiEffect`).

## When to use

- Terminal/CLI intros, loaders, banners, retro/hacker aesthetic
- Convert an image, video frame, or 3D scene into animated ASCII
- ASCII post-effect over an existing canvas/WebGL render
- Generative text fields (plasma, sine waves, noise, tunnels)

## Core concept: the brightness ramp

Map luminance (0..1) to a character whose ink density matches, dark-to-light.
Index with `Math.round(lum * (ramp.length - 1))`.

- Short (10): ` .:-=+*#%@`
- Standard 70-level (Paul Bourke), best for photos:
  `$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,"^`'. `
  (reverse for dark-on-light)

Luminance from sRGB: `const lum = (0.2126*r + 0.7152*g + 0.0722*b) / 255;`
Invert for dark text on light background: `lum = 1 - lum`.

## Character cell aspect correction (the #1 gotcha)

Monospace cells are taller than wide — roughly **0.5 width:height**. Sampling
a square grid stretches vertically. Sample fewer rows:
`rows = Math.round(cols * (imgH / imgW) * 0.5)`.

## Web rendering: `<pre>` vs canvas

- **`<pre>` + textContent**: simplest, one string with `\n` per row, fine to
  ~120×60 at 30fps. `white-space: pre; font-family: monospace; line-height: 1;`
- **Canvas `fillText`**: per-character color, larger grids, 60fps; draw each
  char at `x * cellW, y * cellH`.

Generative plasma: sum of sines over (x, y, t), normalize to 0..1, map
through the ramp, write `pre.textContent` each `requestAnimationFrame`.

## Image / video to ASCII

Draw the source to a small offscreen canvas at `cols × rows`
(`willReadFrequently: true`), `getImageData`, map each pixel's luminance to a
character, newline every `cols`. For video, repeat per frame from `<video>`.

## 3D-to-ASCII with Three.js

```js
import { AsciiEffect } from 'three/addons/effects/AsciiEffect.js';
const effect = new AsciiEffect(renderer, ' .:-=+*#%@', { invert: true });
effect.setSize(innerWidth, innerHeight);
document.body.appendChild(effect.domElement);
// in loop: effect.render(scene, camera);  // NOT renderer.render
```

## Terminal / CLI animation

ANSI loop: hide cursor (`ESC + '?25l'`), move home (`ESC + 'H'`, cheaper than
clearing with `ESC + '2J'`), print frame, throttle to 12–24 fps, restore
cursor and clear on exit (`SIGINT`). Truecolor: `\x1b[38;2;R;G;Bm`, reset `\x1b[0m`.

## Deliver & verify (standalone HTML)

One HTML file: render target, ramp, rAF loop inline (Three.js CDN if used).
Drive frames from injectable time and a fixed seed; `?t=N` renders exactly
one frame at simulated time N. Screenshot at 3 times; check ramp direction,
motion evolution, no vertical stretch, correct invert, no clipped grid, wait
for monospace font. Reduced motion: stop/slow the loop, static frame.

## Quick reference

| Need | Approach |
|---|---|
| Simple generative field | `<pre>` + `textContent`, sine/noise → ramp |
| Photo fidelity | 70-level Bourke ramp, sRGB luminance weights |
| Per-char color / 60fps | Canvas `fillText` per cell |
| Video | `<video>` → offscreen canvas → `getImageData` per frame |
| 3D scene | Three.js `AsciiEffect.render(scene, camera)` |
| Terminal | ANSI `\x1b[H` home + throttle 12–24fps, hide cursor |
| Aspect fix | `rows = cols * imgAspect * 0.5` |
