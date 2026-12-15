---
name: lottie-animation
description: This skill should be used when the user asks to "add a Lottie animation", "play a .lottie or .json animation", "integrate a Bodymovin/After Effects animation on web or mobile", "control Lottie playback / segments", "make a scroll-driven Lottie", "recolor a Lottie at runtime", or "export an AE animation to Lottie". Covers dotLottie/lottie-web integration, playback control, interactivity, theming, and the AE export checklist.
version: 0.1.0
---

# Lottie Animation

Source: iart-ai/web-animation-skills (MIT), text-only recovery; reference
`references/integration-and-export.md` was not copied.

The bridge from After Effects to product: vector animation shipped as JSON (or
zipped `.lottie`), tiny and resolution-independent, played by a runtime on
web, iOS, Android, and React Native.

## When to use

- Ship a designer's AE animation to web/iOS/Android/React Native
- Looping illustrations, onboarding, empty states, animated icons
- Scroll-driven or interaction-driven playback (hover, click, cursor)
- Runtime theming/recoloring instead of re-exporting per brand

## Formats: .json vs .lottie

- `.json` — raw Bodymovin output. Human-readable, larger.
- `.lottie` — zipped container (often 60–80% smaller), bundles multiple
  animations, images, theming. Preferred for shipping. Player
  `@lottiefiles/dotlottie-web` (canvas + WASM) supersedes `lottie-web`.

Prefer dotLottie for new work; `lottie-web` only for legacy `.json` + SVG renderer.

## Core workflow (web, dotLottie)

```bash
npm i @lottiefiles/dotlottie-web        # vanilla
npm i @lottiefiles/dotlottie-react      # React wrapper
```

```js
import { DotLottie } from "@lottiefiles/dotlottie-web";
const dotLottie = new DotLottie({
  canvas: document.querySelector("#lottie"),
  src: "/hero.lottie", loop: true, autoplay: true,
});
```

React: `<DotLottieReact src="/hero.lottie" loop autoplay style={{ width: 320 }} />`;
capture the instance with `dotLottieRefCallback={setDl}` to control it.

## Playback control

```js
dotLottie.play(); dotLottie.pause(); dotLottie.stop();
dotLottie.setSpeed(1.5);
dotLottie.setMode("bounce");      // forward | reverse | bounce | reverse-bounce
dotLottie.setFrame(42);
dotLottie.setSegment(30, 90);     // constrain to a frame range
```

Events: `load` (totalFrames available), `complete`, `frame`
(`{ currentFrame }`). State-machine style: play a segment, listen for
`complete`, then `setSegment` to the idle loop.

## Scroll-driven Lottie (no GSAP needed)

Map scroll progress (0–1) to a frame: `autoplay: false`, on `load` read
`totalFrames`, on scroll (passive) compute `p` through the section and
`dotLottie.setFrame(p * (total - 1))`. For declarative hover/click/cursor/
scroll modes use `@lottiefiles/lottie-interactivity`.

## Runtime theming / recoloring

- **dotLottie themes**: embedded named themes, switch with
  `dotLottie.setTheme("dark")` / `loadTheme(...)` — no re-export.
- **Manual override**: walk `layers[].shapes[]`, patch `c.k` color arrays
  (normalized 0–1 RGBA). Brittle — prefer themes or SVG-renderer class styling.

## Mobile runtimes (parity)

iOS `lottie-ios` (`LottieAnimationView`): `.play()`, `.currentProgress`,
`.play(fromFrame:toFrame:)`. Android `lottie-android`: `setMinAndMaxFrame`,
`progress`. React Native `lottie-react-native`: `<LottieView progress={anim} />`
driven with `Animated`. Same file, same segment/progress concepts.

## Optimization

Ship `.lottie` over `.json`; lazy-load offscreen players, pause when not
visible (`IntersectionObserver`). Canvas/WASM renderer for many simultaneous
animations; SVG renderer fine for one crisp icon. Keep AE comps small: fewer
layers/keyframes, no large embedded rasters, flatten precomps. Recolor via
themes instead of a file per brand.

## Deliver & verify (standalone HTML)

One HTML file: runtime via CDN, a `<canvas>`, the `.lottie`/`.json`,
`autoplay:false`. Seek harness `?t=N` → `dl.setFrame(N)` after `load`
(lottie-web: `anim.goToAndStop(N, true)`). Screenshot first/mid/last frame;
check colors/theme, segment loops, canvas sharpness (`autoResize`/DPR), no
clipping/FOUC/jank. Reduced motion: don't autoplay loops; static frame or
play control.

## Quick reference

| Goal | Call |
|---|---|
| Play a range | `setSegment(start, end)` |
| Jump to frame | `setFrame(n)` |
| Reverse / bounce | `setMode("reverse" \| "bounce")` |
| Scroll-drive | `autoplay:false` + `setFrame(p*totalFrames)` |
| Theme swap | `setTheme("dark")` |
| Know length | `totalFrames` after `load` event |
| Declarative interactivity | `@lottiefiles/lottie-interactivity` |
