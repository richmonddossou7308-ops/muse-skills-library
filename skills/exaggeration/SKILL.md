---
name: exaggeration
description: Disney's principle of amplifying motion for clarity and impact. Use when determining animation intensity based on brand attitude, narrative phase, and user context. Maps multipliers to scale, distance, and timing.
---

## Exaggeration

Pushing motion beyond reality for emotional impact and visual clarity. Real-world motion is often too subtle to read on screen.

## Core Principle

**Exaggerate motion to communicate clearly. Perfect reality looks lifeless on screen; amplification creates life.**

```
Real life:     Small gesture -> Barely visible on screen
Animation:     Exaggerated gesture -> Clear, readable, emotional
```

## Token Reference

Load from: `tokens/exaggeration.tokens.json`

| Token | Multiplier | Scale Boost | Use Case |
| --- | --- | --- | --- |
| `subtle` | 1.1x | 1.05x | Enterprise, professional |
| `moderate` | 1.3x | 1.15x | Consumer apps |
| `expressive` | 1.6x | 1.30x | Playful, gaming |
| `dramatic` | 2.0x | 1.50x | Hero moments, celebrations |
| `cartoon` | 2.5x | 2.00x | Kids, character animation |

## Applying Exaggeration

### Scale
```
// Base scale change: 10%
const baseScale = 1.1;
// With exaggeration multiplier
const exaggeratedScale = 1 + (baseScale - 1) * multiplier;
// subtle (1.1x):   1 + 0.1 * 1.1 = 1.11
// moderate (1.3x): 1 + 0.1 * 1.3 = 1.13
// dramatic (2.0x): 1 + 0.1 * 2.0 = 1.20
```

### Distance
```
// Base movement: 20px
const baseDistance = 20;
// With exaggeration multiplier
const exaggeratedDistance = baseDistance * multiplier;
// subtle (1.1x):   22px
// moderate (1.3x): 26px
// dramatic (2.0x): 40px
```

### Timing (optional stretch)
```
// Base duration: 300ms
const baseDuration = 300;
// With timing stretch (usually subtle)
const stretchedDuration = baseDuration * timingStretch;
// subtle (1.0x):   300ms (no change)
// moderate (1.1x): 330ms
// dramatic (1.3x): 390ms
```

## Context Mapping

### By Use Case
| Context | Level | Rationale |
| --- | --- | --- |
| Micro-interactions | `subtle` | Frequent, shouldn't distract |
| State changes | `moderate` | Clear feedback without drama |
| Notifications | `expressive` | Needs attention |
| Celebrations | `dramatic` | Peak emotional moment |
| Errors | `moderate` | Noticeable, not alarming |
| Onboarding | `expressive` | Memorable first impression |

### By Brand Attitude
| Brand Style | Level | Examples |
| --- | --- | --- |
| Elegant/Luxury | `subtle` | Hermes, Rolex, Apple |
| Professional | `subtle`-`moderate` | Salesforce, Notion |
| Friendly | `moderate` | Mailchimp, Slack |
| Playful | `expressive` | Discord, Duolingo |
| Bold | `dramatic` | Nike, Spotify |

### By Narrative Phase
| Phase | Level | Purpose |
| --- | --- | --- |
| Introduction | `moderate`-`expressive` | Grab attention |
| Rising action | `moderate` | Build steadily |
| Climax | `dramatic` | Maximum impact |
| Resolution | `subtle`-`moderate` | Calm return |

## Implementation Presets

### CSS Custom Properties
```css
:root {
  /* Exaggeration levels */
  --exaggeration-subtle: 1.1;
  --exaggeration-moderate: 1.3;
  --exaggeration-expressive: 1.6;
  --exaggeration-dramatic: 2.0;
  /* Current level (set via JS or class) */
  --exaggeration: var(--exaggeration-moderate);
  /* Derived values */
  --scale-boost: calc(1 + (0.1 * var(--exaggeration)));
  --distance-boost: calc(20px * var(--exaggeration));
}
/* Usage */
.card-hover {
  transform: scale(var(--scale-boost)) translateY(calc(var(--distance-boost) * -1));
}
/* Brand variants */
.brand-elegant { --exaggeration: var(--exaggeration-subtle); }
.brand-playful { --exaggeration: var(--exaggeration-expressive); }
```

### GSAP
```js
import { gsap } from 'gsap';
import tokens from '../tokens/exaggeration.tokens.json';

// Exaggeration utility
function withExaggeration(baseValue, level = 'moderate', type = 'distance') {
  const config = tokens.exaggeration[level].$value;
  switch (type) {
    case 'distance':
      return baseValue * config.distanceBoost;
    case 'scale':
      return 1 + (baseValue - 1) * config.scaleBoost;
    case 'duration':
      return baseValue * config.timingStretch;
    default:
      return baseValue * config.multiplier;
  }
}

// Example: Button press with configurable exaggeration
function buttonPress(button, level = 'moderate') {
  const baseScale = 0.95;
  const baseY = 2;
  return gsap.to(button, {
    scale: withExaggeration(baseScale, level, 'scale'),
    y: withExaggeration(baseY, level, 'distance'),
    duration: 0.1,
    ease: 'power2.out'
  });
}

// Success celebration with dramatic exaggeration
function celebrate(element) {
  const level = 'dramatic';
  return gsap.timeline()
    .to(element, {
      scale: withExaggeration(1.2, level, 'scale'),
      duration: 0.2,
      ease: 'back.out(2)'
    })
    .to(element, {
      y: withExaggeration(-30, level, 'distance'),
      duration: 0.3,
      ease: 'power2.out'
    })
    .to(element, {
      scale: 1,
      y: 0,
      duration: 0.4,
      ease: 'elastic.out(1, 0.5)'
    });
}

// Contextual exaggeration based on component
function animateComponent(component, action) {
  const contextMap = {
    'button': 'subtle',
    'card': 'moderate',
    'notification': 'expressive',
    'hero': 'dramatic'
  };
  const level = contextMap[component.type] || 'moderate';
  // Apply animation with appropriate level
}
```

### Framer Motion
Use a `useExaggeration(level)` hook returning `scale(base) = 1 + (base - 1) * config.scaleBoost`, `distance(base) = base * config.distanceBoost`, `duration(base) = base * config.timingStretch`, and `multiplier`. Example card: `whileHover={{ y: -ex.distance(10), scale: ex.scale(1.02), transition: { duration: ex.duration(0.2) } }}`, `whileTap={{ scale: ex.scale(0.98) }}`. Celebration variants animate `scale: [0, ex.scaleBoost, 1]`, `rotate: [-180, 10 * ex.multiplier, 0]`, `duration: 0.6 * ex.timingStretch`, `times: [0, 0.6, 1]`, `ease: 'backOut'`.

### Remotion
Use `useExaggeration(level)` with `applyToScale`, `applyToDistance`, `applyToDuration` (rounded frames). Title reveal: spring (damping 12, stiffness 100), scale interpolated through exaggerated 1.5 → 1.1 → 1, y from exaggerated 50 → 0, opacity over 10 frames. Hero moment (dramatic): scale 0 → exaggerated 1.3 → exaggerated 0.95 → 1, y exaggerated 100 → -20 → 0 over exaggerated 30 frames.

## Realistic vs Stylized Spectrum
| Style | Exaggeration | Physics | Use Case |
| --- | --- | --- | --- |
| Photorealistic | 1.0x | Accurate | Simulation, data viz |
| Natural | 1.1x | Enhanced | Professional UI |
| Stylized | 1.5x | Adjusted | Consumer apps |
| Cartoon | 2.5x+ | Impossible | Entertainment, kids |

## Accessibility
```js
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
// Reduce exaggeration for accessibility
const exaggerationLevel = prefersReducedMotion ? 'subtle' : determinedLevel;
// Or cap maximum exaggeration
const cappedLevel = prefersReducedMotion
  ? Math.min(level, tokens.exaggeration.subtle.$value.multiplier)
  : level;
```

## Common Mistakes
1. **Uniform exaggeration** - Different contexts need different levels
2. **Always dramatic** - Save drama for meaningful moments
3. **Ignoring brand** - Exaggeration must match brand personality
4. **Inconsistent** - Same actions should have same exaggeration
5. **Overshadowing content** - Animation serves content, not vice versa

## Related Skills
- **anticipation** - Exaggeration level affects anticipation wind-up intensity
- **squash-stretch** - Exaggeration determines deformation magnitude
- **follow-through** - Exaggeration affects overshoot and settle amplitude
- **secondary-action** - Primary/secondary intensity gap follows exaggeration
- **arc-motion** - Exaggeration affects arc height and trajectory drama

> Note: tokens/exaggeration.tokens.json was not recovered in text-only mode; values above are restated.
