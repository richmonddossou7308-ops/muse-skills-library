---
name: ui-micro
description: Micro-interaction animations for UI feedback including button states, form validation, toggles, tooltips, and haptic-feel effects. Use when adding polish to interactive elements, providing user feedback, or creating delightful UI details.
---

## UI Micro-Interactions

Small, purposeful animations that enhance user experience.

## Standards Reference
| Standard | Documentation |
| --- | --- |
| W3C DTCG | designtokens.org |
| Material Design 3 | m3.material.io/foundations/interaction |
| Apple HIG | developer.apple.com/design/human-interface-guidelines |

## Quick Reference

Uses tokens from: `tokens/motion.tokens.json`, `tokens/spring.tokens.json`

### Interaction Timings
| Interaction | Duration | Easing |
| --- | --- | --- |
| Button press | 100ms | ease-out |
| Toggle switch | 200ms | spring |
| Tooltip show | 150ms | ease-out |
| Form error | 300ms | bounce |
| Checkbox | 200ms | ease-out |

## Selection Guide
```
What micro-interaction?
│
├── BUTTON STATES → Press feedback
│   ├── Scale down → tactile feel
│   ├── Ripple → material style
│   ├── Glow → highlight state
│   └── Color shift → state indication
│
├── FORM ELEMENTS → Input feedback
│   ├── Focus → highlight border
│   ├── Error → shake + red
│   ├── Success → checkmark + green
│   └── Loading → spinner in field
│
├── TOGGLES → State switches
│   ├── Switch → slide animation
│   ├── Checkbox → check draw
│   ├── Radio → fill animation
│   └── Segmented → indicator slide
│
├── FEEDBACK → User acknowledgment
│   ├── Success → checkmark pop
│   ├── Error → shake
│   ├── Warning → pulse
│   └── Info → subtle bounce
│
└── HOVER EFFECTS → Cursor feedback
    ├── Scale → grow on hover
    ├── Lift → shadow + translate
    ├── Glow → subtle highlight
    └── Underline → link indication
```

## Patterns

### Button Press
Tactile feedback on click.

**CSS:**
```css
.button {
  transition: transform 100ms ease-out, box-shadow 100ms ease-out;
  /* {motion.duration.short-2} */
}
.button:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}
.button:active {
  transform: translateY(0) scale(0.98);
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}
```

**Framer Motion:**
```jsx
<motion.button
  whileHover={{ scale: 1.02, y: -2 }}
  whileTap={{ scale: 0.98 }}
  transition={{ type: 'spring', stiffness: 400, damping: 17 }}
>
  Click me
</motion.button>
```

### Material Ripple
Expanding ripple from click point: create a span sized to the button's max dimension, positioned at the click point, `background: rgba(255,255,255,0.3)`, `border-radius: 50%`, `transform: scale(0)`, `pointer-events: none`; button `position: relative; overflow: hidden`; animate to `scale(2)`, opacity 0 over 600ms `cubic-bezier(0.4, 0, 0.2, 1)`, remove on finish.

### Toggle Switch
Smooth sliding toggle. CSS: track 52×32px, `#ccc`, radius 16px, padding 2px, `transition: background 200ms ease-out`; active background `#3b82f6`; handle 28px white circle, shadow, `transition: transform 200ms cubic-bezier(0.34, 1.56, 0.64, 1)` (spring-like), active `translateX(20px)`. Framer Motion: animate backgroundColor and handle `x: isOn ? 20 : 0` with spring stiffness 500, damping 30.

### Checkbox Animation
Checkmark draw-on effect. CSS: box 24px, 2px border `#ccc`, radius 4px; checked border/background `#3b82f6`; checkmark 6×12px white border (0 2px 2px 0), `rotate(45deg) scale(0)` → `scale(1)`, origin bottom right, 200ms `cubic-bezier(0.34, 1.56, 0.64, 1)`. SVG: set strokeDasharray/offset to path length, animate offset to 0 over 300ms ease-out, fill forwards.

### Input Focus
Enhanced focus state. CSS: input 2px border `#e5e7eb`, radius 8px, padding 12px 16px, transition border-color/box-shadow 150ms; focus border `#3b82f6`, shadow `0 0 0 3px rgba(59,130,246,0.2)`. Floating label: absolute, left 16px, top 50%, `translateY(-50%)`, color `#6b7280`, transition all 150ms ease-out; on focus / not placeholder-shown: top 0, `translateY(-50%) scale(0.85)`, white background, padding 0 4px, color `#3b82f6`.

### Error Shake
Form validation feedback.
```css
@keyframes shake {
  0%, 100% { transform: translateX(0); }
  10%, 30%, 50%, 70%, 90% { transform: translateX(-4px); }
  20%, 40%, 60%, 80% { transform: translateX(4px); }
}
.input.error {
  border-color: #ef4444;
  animation: shake 400ms ease-in-out;
}
```
JS equivalent: WAAPI keyframes translateX 0, -4, 4, -4, 4, -2, 2, 0 over 400ms ease-in-out, plus `error` class.

### Success Feedback
Confirmation animation.
```css
@keyframes success-pop {
  0% { transform: scale(0); opacity: 0; }
  50% { transform: scale(1.2); }
  100% { transform: scale(1); opacity: 1; }
}
.success-icon {
  animation: success-pop 400ms cubic-bezier(0.34, 1.56, 0.64, 1);
}
```
Complete state: icon pop (scale 0→1.2→1, opacity, 400ms spring-like, fill forwards), then message fade/rise (opacity 0→1, translateY 10px→0, 300ms, delay 200ms, ease-out).

### Tooltip Animation
Smooth tooltip appearance. CSS: absolute, opacity 0, `translateY(4px)`, transition opacity/transform 150ms, pointer-events none; visible opacity 1, translateY(0); hover delay 200ms for stability. Framer Motion: AnimatePresence, initial/exit `{opacity:0, y:4, scale:0.95}`, animate `{opacity:1, y:0, scale:1}`, duration 0.15.

### Hover Lift
Card lift on hover.
```css
.card {
  transition: transform 200ms ease-out, box-shadow 200ms ease-out;
}
.card:hover {
  transform: translateY(-4px);
  box-shadow:
    0 4px 6px rgba(0, 0, 0, 0.07),
    0 12px 24px rgba(0, 0, 0, 0.1);
}
```

### Loading Button
Button with loading state: relative, color transparent; `::after` 16px spinner centered (margin -8px), 2px transparent border with white top, radius 50%, `animation: spin 600ms linear infinite`; `@keyframes spin { to { transform: rotate(360deg); } }`.

## Reduced Motion

For `prefers-reduced-motion: reduce`:
| Full Motion | Reduced Alternative |
| --- | --- |
| Button scale | Opacity change |
| Ripple effect | Instant highlight |
| Toggle slide | Instant state change |
| Shake | Border color change |
| Tooltip animation | Instant show/hide |

**Implementation:**
```css
@media (prefers-reduced-motion: reduce) {
  .button {
    transition: opacity 100ms;
  }
  .button:active {
    transform: none;
    opacity: 0.8;
  }
  .toggle-handle {
    transition: none;
  }
  .input.error {
    animation: none;
  }
}
```

## Cross-References
- See `easing/` for spring configurations
- See `duration/` for timing standards
- See `component-animations/` for larger patterns
- See `accessibility/` for reduced motion

## References
- `references/micro-patterns.md` — Common micro-interaction patterns

> Note: token files and references/micro-patterns.md were not recovered in text-only mode.
