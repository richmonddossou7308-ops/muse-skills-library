---
name: camera
description: Camera movement and cinematography animations including pan, tilt, dolly, zoom, shake, orbit, parallax, and tracking shots. Use when creating cinematic sequences, 3D scene navigation, virtual camera effects, or depth-based motion.
---

## Camera

Cinematographic camera movements and virtual camera effects.

## Standards Reference
| Standard | Documentation |
| --- | --- |
| W3C DTCG | designtokens.org |
| CSS Perspective | developer.mozilla.org/CSS/perspective |
| Three.js Camera | threejs.org/docs/#api/cameras/PerspectiveCamera |

## Quick Reference

Load from: `tokens/camera.tokens.json`

### Camera Movements
| Token | Duration | Use |
| --- | --- | --- |
| `pan.speed.slow` | 2000ms | Cinematic pan |
| `pan.speed.whip` | 150ms | Whip pan transition |
| `tilt.speed.normal` | 1000ms | Standard vertical |
| `dolly.speed.crash` | 200ms | Crash zoom |
| `zoom.speed.normal` | 800ms | Standard zoom |

### Shake Intensity
| Token | Value | Use |
| --- | --- | --- |
| `subtle` | 2px | Subtle handheld |
| `light` | 5px | Light shake |
| `medium` | 10px | Noticeable |
| `heavy` | 20px | Strong impact |
| `violent` | 40px | Extreme shake |

## Selection Guide
```
What camera movement?
│
├── PAN → Horizontal rotation
│   ├── Slow → cinematic reveal
│   ├── Normal → following action
│   └── Whip → transition/cut replacement
│
├── TILT → Vertical rotation
│   ├── Up → reveal height/power
│   └── Down → reveal ground/detail
│
├── DOLLY → Move toward/away
│   ├── In → intimacy, focus
│   ├── Out → reveal context
│   └── Crash → impact, emphasis
│
├── ZOOM → Change focal length
│   ├── In → attention, drama
│   ├── Out → disengage, broaden
│   └── With dolly → vertigo effect
│
├── ORBIT → Circle around subject
│   ├── Slow → product showcase
│   └── Fast → action, energy
│
├── TRACKING → Follow subject
│   ├── Smooth → steady follow
│   └── Lag → natural feel
│
├── CRANE → Vertical movement
│   ├── Up → reveal, establish
│   └── Down → descend into scene
│
├── SHAKE → Handheld/impact
│   ├── Subtle → documentary feel
│   ├── Medium → action sequence
│   └── Heavy → explosion, impact
│
└── PARALLAX → Depth layers
    └── Layers move at different speeds
```

## Patterns

### Pan Movement
Horizontal camera rotation. CSS: scene `perspective: 1000px; perspective-origin: center center`; view `transform-style: preserve-3d; transition: transform 2s ease-out` (pan.speed.slow); pan-left `rotateY(-15deg)`, pan-right `rotateY(15deg)`. Framer Motion: outer perspective 1000, animate rotateY to panAngle, duration 2, easeOut. GSAP: `gsap.to('.camera-view', {rotateY: -15, duration: 2, ease: 'power2.out'})`.

### Whip Pan Transition
Fast pan used as scene transition.
```css
.whip-pan {
  animation: whip-pan-out 0.15s ease-in forwards;
  /* {motion.camera.pan.speed.whip} */
}
@keyframes whip-pan-out {
  0% {
    transform: translateX(0) rotateY(0);
    filter: blur(0);
  }
  100% {
    transform: translateX(-100%) rotateY(-30deg);
    filter: blur(8px);
  }
}
.whip-pan-in {
  animation: whip-pan-in 0.15s ease-out forwards;
}
@keyframes whip-pan-in {
  0% {
    transform: translateX(100%) rotateY(30deg);
    filter: blur(8px);
  }
  100% {
    transform: translateX(0) rotateY(0);
    filter: blur(0);
  }
}
```

### Dolly Zoom / Vertigo Effect
Combined dolly and zoom for unsettling effect. Canvas/WebGL `VertigoEffect(initialFov, duration)`, intensity 1.5: dolly in while zooming out (or vice versa) keeps subject same size but changes perspective — `camera.position.z = targetZ + 100 * (1 - eased)`, `camera.fov = initialFov + 30 * eased`, updateProjectionMatrix, easeInOut. Three.js + GSAP: tween camera.position.z by -50 over 1.5s power2.inOut, onUpdate set fov = initialFov × (initialZ / camera.position.z).

### Camera Shake
Impact or handheld shake effect.
```css
@keyframes camera-shake {
  0%, 100% { transform: translate(0, 0) rotate(0deg); }
  10% { transform: translate(-5px, -5px) rotate(-0.5deg); }
  20% { transform: translate(5px, -3px) rotate(0.5deg); }
  30% { transform: translate(-3px, 5px) rotate(0deg); }
  40% { transform: translate(5px, 5px) rotate(0.5deg); }
  50% { transform: translate(-5px, 3px) rotate(-0.5deg); }
  60% { transform: translate(3px, -5px) rotate(0deg); }
  70% { transform: translate(-5px, 3px) rotate(-0.5deg); }
  80% { transform: translate(5px, -3px) rotate(0.5deg); }
  90% { transform: translate(-3px, -5px) rotate(0deg); }
}
.shake-light {
  animation: camera-shake 0.5s ease-in-out;
  /* Intensity: {motion.camera.shake.intensity.light} = 5px */
}
.shake-heavy {
  animation: camera-shake 0.3s ease-in-out;
  /* Scale up for {motion.camera.shake.intensity.heavy} = 20px */
  --shake-scale: 4;
}
```
Procedural JS: `CameraShake(intensity, frequency, decay)` with trigger(duration) and update(deltaTime) returning x/y/rotation from Perlin-like sin/cos noise scaled by decaying intensity; usage intensity 10, frequency 50, decay 0.95, trigger 500ms, apply translate/rotate per frame.

### Parallax Layers
Depth-based movement for 2.5D effect. CSS: container perspective 1000px, overflow hidden; layers absolute inset 0, transition transform 0.1s linear; foreground `translateZ(50px) scale(0.95)`, midground `translateZ(0)`, background `translateZ(-50px) scale(1.05)`, distant `translateZ(-100px) scale(1.1)`. Mouse JS: layers with depths 1.5/1.0/0.5/0.2, intensity 0.3, translate by mouse offset × 50 × depth × intensity.

### Orbit Camera
Circular movement around a point: `OrbitCamera(centerX, centerY, radius)`, orbit(duration, arc = 360) eases angle, computes x/y on circle, applies `translate(-x, -y) rotate(-angle)` to the view; easeInOut quadratic.

### Tracking Shot
Camera following a moving subject: `TrackingCamera({smoothing: 0.1, lag: 1.0})`; setTarget, update position toward target with lag × smoothing, apply `translate(-pos.x, -pos.y)`; usage smoothing 0.1, lag 0.8, target = subject center each frame.

### Crane Movement
Vertical sweeping motion.
```css
.crane-up {
  animation: crane-rise 2s ease-out forwards;
  /* {motion.camera.crane.speed.normal} */
}
@keyframes crane-rise {
  0% { transform: translateY(0) rotateX(0); }
  100% {
    transform: translateY(-300px) rotateX(10deg);
    /* Height: {motion.camera.crane.height.medium} */
  }
}
.crane-down {
  animation: crane-descend 2s ease-out forwards;
}
@keyframes crane-descend {
  0% { transform: translateY(-300px) rotateX(10deg); }
  100% { transform: translateY(0) rotateX(-5deg); }
}
```

### Focus Pull
Depth of field rack focus. CSS simulated: layers `transition: filter 600ms ease-out` (focus.pull-speed.normal); focused layer blur(0), other blur(8px), swap classes for foreground/background. Framer Motion: animate filter blur(0px)/blur(8px) by focusLayer, duration 0.6, easeOut.

## Reduced Motion

For `prefers-reduced-motion: reduce`:
| Full Motion | Reduced Alternative |
| --- | --- |
| Camera pan/tilt | Instant cut or disabled |
| Shake | Disabled |
| Parallax | Reduced or disabled |
| Vertigo effect | Disabled |
| Orbit | Static or very slow |

**Implementation:**
```css
@media (prefers-reduced-motion: reduce) {
  .camera-view {
    transition: none;
  }
  .parallax-layer {
    transform: none !important;
  }
  .shake-light,
  .shake-heavy {
    animation: none;
  }
  .crane-up,
  .crane-down {
    animation: none;
  }
}
```
```js
const prefersReducedMotion = window.matchMedia(
  '(prefers-reduced-motion: reduce)'
).matches;
if (prefersReducedMotion) {
  // Disable camera shake
  cameraShake.intensity = 0;
  // Disable parallax
  parallaxScene.intensity = 0;
  // Use instant transitions
  orbitCamera.duration = 0;
}
```

## Cross-References
- See `position/` for basic movement primitives
- See `scale/` for zoom effects
- See `blur/` for depth of field
- See `procedural/` for procedural camera shake
- See `3d-transforms/` for 3D camera space

## References
- `references/camera-movements.md` — Cinematography terminology and techniques

> Note: tokens/camera.tokens.json and references/camera-movements.md were not recovered in text-only mode.
