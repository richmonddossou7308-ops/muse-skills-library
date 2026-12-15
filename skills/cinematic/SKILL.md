---
name: cinematic
description: Film and video-style animations including letterboxing, fades to black, title cards, lower thirds, slow motion, Ken Burns, and film grain effects. Use when creating video intros, documentary-style content, or cinematic UI transitions.
---

## Cinematic

Film-style animation effects for video and cinematic content.

## Standards Reference
| Standard | Documentation |
| --- | --- |
| W3C DTCG | designtokens.org |
| Remotion | remotion.dev/docs |
| After Effects | adobe.com/products/aftereffects |

## Quick Reference

Load from: `tokens/cinematic.tokens.json`

### Fade Durations
| Token | Value | Use |
| --- | --- | --- |
| `to-black.fast` | 500ms | Quick fade out |
| `to-black.normal` | 1000ms | Standard fade |
| `to-black.dramatic` | 3000ms | Dramatic ending |
| `hold.normal` | 1000ms | Hold on black |

### Title Card
| Token | Value | Use |
| --- | --- | --- |
| `fade-in` | 800ms | Title appear |
| `hold` | 2000ms | Title visible |
| `fade-out` | 600ms | Title exit |

## Selection Guide
```
What cinematic effect?
│
├── LETTERBOX → Aspect ratio
│   ├── Subtle → 5% bars
│   ├── Standard → 2.35:1 ratio
│   └── Animated reveal
│
├── FADES → Scene transitions
│   ├── Fade to black → ending/transition
│   ├── Fade to white → flashback/dream
│   ├── Cross dissolve → scene blend
│   └── Dip to black → clear transition
│
├── TITLES → Text graphics
│   ├── Title card → centered text
│   ├── Lower third → name/info bar
│   └── Credits roll → scrolling text
│
├── SPEED → Timing effects
│   ├── Slow motion → dramatic emphasis
│   ├── Speed ramp → impact moment
│   └── Time freeze → pause
│
├── OVERLAYS → Visual effects
│   ├── Film grain → texture
│   ├── Vignette → focus
│   ├── Light leaks → warmth
│   └── Color grade → mood
│
└── CAMERA → Movement effects
    ├── Ken Burns → photo animation
    ├── Rack focus → depth
    └── Dolly zoom → vertigo
```

## Patterns

### Letterbox Animation
Cinematic aspect ratio bars.
```css
.letterbox {
  position: fixed;
  left: 0;
  right: 0;
  height: 0;
  background: black;
  z-index: 1000;
  transition: height 800ms cubic-bezier(0.4, 0, 0.2, 1);
  /* {motion.cinematic.letterbox.transition.normal} */
}
.letterbox-top { top: 0; }
.letterbox-bottom { bottom: 0; }
.cinematic-mode .letterbox {
  height: 12%; /* {motion.cinematic.letterbox.height.standard} */
}
```
JS: `setLetterbox(height, duration = 800)` animates both bars' height with WAAPI, easing `cubic-bezier(0.4, 0, 0.2, 1)`, fill forwards; on `setLetterbox(12)`, off `setLetterbox(0)`.

### Fade to Black
Classic scene ending.
```css
.fade-overlay {
  position: fixed;
  inset: 0;
  background: black;
  opacity: 0;
  pointer-events: none;
  z-index: 9999;
}
.fade-to-black .fade-overlay {
  animation: fade-black 1000ms ease-in forwards;
  /* {motion.cinematic.fade.to-black.normal} */
}
@keyframes fade-black {
  to { opacity: 1; }
}
/* With hold */
.fade-through-black .fade-overlay {
  animation:
    fade-black 1000ms ease-in forwards,
    hold 1000ms 1000ms forwards,
    fade-in 1000ms 2000ms ease-out forwards;
}
@keyframes hold {
  from, to { opacity: 1; }
}
@keyframes fade-in {
  to { opacity: 0; }
}
```
JS: async `fadeToBlack(duration = 1000, hold = 1000)` — fade overlay to opacity 1 (ease-in), hold, fade back at 0.8× duration (ease-out), awaiting each WAAPI `finished`.

### Cross Dissolve
Blend between two scenes: relative container, absolute scenes inset 0; outgoing `dissolve-out 1000ms ease-in-out forwards` (opacity 1→0), incoming `dissolve-in 1000ms ease-in-out forwards` (0→1).

### Title Card
Centered title with fade: fixed inset 0 flex center, black background, z-index 1000; title white 4rem weight 300 letter-spacing 0.2em uppercase, opacity 0, animations `title-in 800ms ease-out 500ms forwards`, `title-out 600ms ease-in 3300ms forwards` (fade-in/hold/fade-out tokens). Multi-line: stagger each line opacity/translateY(10px→0), 800ms, delay 500 + i×200ms, ease-out, fill forwards.

### Lower Third
Name/title graphic bar: fixed bottom 15%, left 5%, `translateX(-100%)`, opacity 0; visible `lower-third-in 400ms ease-out forwards` to translateX(0)/opacity 1; exiting `lower-third-out 300ms ease-in forwards` to translateX(-50px)/opacity 0. Bar 4px wide, `#3b82f6`, margin-right 16px; name 1.5rem weight 600; title 1rem opacity 0.8.

### Ken Burns Effect
Pan and zoom on still images.
```css
.ken-burns { overflow: hidden; }
.ken-burns img {
  animation: ken-burns 8000ms ease-in-out infinite alternate;
  /* {motion.cinematic.ken-burns.duration.normal} */
}
@keyframes ken-burns {
  from { transform: scale(1) translate(0, 0); }
  to {
    transform: scale(1.2) translate(-5%, -5%);
    /* {motion.cinematic.ken-burns.zoom-range.normal} */
  }
}
```
JS randomized: zoomRange 0.2, panRange 10, random start/end scale and x/y, WAAPI ease-in-out fill forwards, default 8000ms.

### Film Grain
Animated noise texture overlay: fixed inset 0, pointer-events none, z-index 9998, opacity 0.08 (moderate intensity); `::before` inset -200%, SVG noise background, `animation: grain 50ms steps(1) infinite`; grain keyframes translate in steps (0,0; -5%,-5%; 5%,5%; -10%,5%; 5%,-5%; -5%,10%; 10%,-5%; -5%,-10%; 5%,5%; -10%,-5%).

### Vignette
Focus-drawing edge darkening: fixed inset 0, pointer-events none, z-index 9997, radial-gradient ellipse transparent 0–60% to rgba(0,0,0,0.4) 100%, transition opacity 500ms. Animated variant fades opacity and sets gradient intensity dynamically.

### Speed Ramp
Variable speed playback: a `SpeedRamp` class over a timeline, normalSpeed 1, slowSpeed 0.25 (dramatic slow-motion token), rampDuration 500ms; `slowDown()`/`speedUp()` ramp `playbackRate` with easeInOut over requestAnimationFrame, resolving at progress 1.

### Flash Frame
Impact/transition flash: fixed inset 0 white, opacity 0, pointer-events none, z-index 9999; `.flash` runs `flash 200ms ease-out`; keyframes opacity 0% 0, 20% 1, 100% 0.

## Reduced Motion

For `prefers-reduced-motion: reduce`:
| Full Motion | Reduced Alternative |
| --- | --- |
| Letterbox animation | Instant letterbox |
| Fade transitions | Faster fade or cut |
| Ken Burns | Static image |
| Film grain | Static or disabled |
| Speed ramps | Normal speed only |

**Implementation:**
```css
@media (prefers-reduced-motion: reduce) {
  .letterbox {
    transition-duration: 0.01ms;
  }
  .ken-burns img {
    animation: none;
  }
  .film-grain::before {
    animation: none;
  }
  .fade-to-black .fade-overlay {
    animation-duration: 200ms;
  }
}
```

## Cross-References
- See `camera/` for camera movements
- See `compositing/` for layer effects
- See `blur/` for depth of field
- See `opacity/` for fade patterns

## References
- `references/film-techniques.md` — Cinematography techniques

> Note: tokens/cinematic.tokens.json and references/film-techniques.md were not recovered in text-only mode.
