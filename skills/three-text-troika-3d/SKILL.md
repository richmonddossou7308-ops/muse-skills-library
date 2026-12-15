---
name: three-text-troika-3d
description: Use when rendering high-quality, resolution-independent 3D text in a Three.js or R3F scene using troika-three-text and SDF rendering. Builds a complete text system with layout, styling, custom materials, and performance handling.
category: three
pairs_with: three-text-troika-3d-eval
---

# High-Quality 3D Text with Troika and SDF Rendering

## What this builds
A production-grade 3D text rendering system using troika-three-text that displays crisp, resolution-independent text in a Three.js scene. Unlike Three.js's built-in TextGeometry (which extrudes font outlines into heavy triangle meshes), troika uses Signed Distance Field (SDF) rendering on a single quad per glyph, giving you sharp text at any camera distance with a fraction of the geometry cost.

- SDF-based glyph rendering: crisp at any zoom level, no jagged edges, no LOD management
- Standard .ttf/.otf/.woff font loading with automatic SDF atlas generation
- Full text layout engine: word wrap, alignment, line height, letter spacing, max width
- Custom Three.js materials applied to text (ShaderMaterial, MeshPhysicalMaterial with envMap)
- Outline, stroke, drop shadow, and glow effects via SDF distance manipulation
- Text anchoring for precise positioning relative to scene objects
- Proper disposal and font caching
- R3F integration via drei's Text component (which wraps troika internally)

## When to use / when not to
- Use when you need text inside a 3D scene that must look crisp at all distances and angles.
- Use when text needs to interact with 3D lighting, reflections, or postprocessing.
- Use for HUD/label text in a 3D scene that must track world-space positions.
- Use for animated text (per-character transforms, color transitions) in a 3D context.
- Do NOT use for extruded, volumetric 3D letterforms with depth, bevels, and side faces. That requires Three.js TextGeometry or a pre-modeled font. See `hero-interactive-3d-text`.
- Do NOT use for DOM-overlaid text positioned over a canvas. CSS text is always cheaper and more accessible.
- For basic Three.js scene setup, see `three-js-fundamentals`.

## Stack decision
| Dependency | Version | Why | Cheaper alternative |
|---|---|---|---|
| troika-three-text | 0.50+ | The standard SDF text renderer for Three.js. Used internally by drei's Text. Handles font parsing, SDF generation, layout, and rendering. | Three.js TextGeometry + FontLoader (heavy meshes, no SDF, jagged at distance, ~100x more triangles). |
| three | 0.169+ | Troika extends Three.js's Mesh class and integrates with its material/renderer pipeline. | N/A |
| @react-three/drei (R3F) | 9+ | Provides Text (troika wrapper) and Text3D (TextGeometry wrapper). If you are in R3F, use Text for SDF text. | Direct troika-three-text API in vanilla Three.js. |

Cheaper alternative: canvas texture with `ctx.fillText()` mapped onto a PlaneGeometry. Zero dependencies, but text becomes blurry when zoomed in (raster, not SDF), and you must manually handle resolution and re-rendering on text change.

## Architecture
```
troika-three-text internals:
  Font file (.ttf/.otf/.woff)
    |
    v
  Font parser (opentype.js bundled inside troika)
    |
    v
  SDF atlas generator (runs in Web Worker)
    |   Generates a texture atlas of glyph SDFs
    v
  Text layout engine
    |   Computes glyph positions, line breaks, alignment
    v
  Instanced quad geometry
    |   One quad per visible glyph, positioned by layout
    v
  SDF fragment shader
    |   Renders crisp edges from distance field
    v
  Three.js Mesh (extends Mesh, assignable material)

Your code:
  1. Create Text instance (or <Text> in R3F)
  2. Set text, font, fontSize, color, layout props
  3. Call sync() to trigger async layout (auto in R3F)
  4. Text appears in scene as a regular Mesh
  5. On update: change properties, call sync() again
  6. On teardown: call dispose()
```

## Build it: step by step

### Phase 1: Install and basic text
```bash
npm install troika-three-text@0.50 three@0.169
```
```js
import * as THREE from 'three';
import { Text } from 'troika-three-text';

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, innerWidth / innerHeight, 0.1, 100);
camera.position.set(0, 0, 5);

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
renderer.outputColorSpace = THREE.SRGBColorSpace;
document.body.appendChild(renderer.domElement);

const text = new Text();
text.text = 'Hello World';
text.fontSize = 0.5;
text.color = 0xffffff;
text.anchorX = 'center';
text.anchorY = 'middle';
text.position.set(0, 0, 0);

text.sync(() => {
  console.log('Text ready');
});

scene.add(text);

function animate() {
  requestAnimationFrame(animate);
  renderer.render(scene, camera);
}
animate();
```

### Phase 2: Font loading and text layout
```js
const text = new Text();
text.font = '/fonts/Inter-Bold.woff';

text.text = 'The quick brown fox jumps over the lazy dog';
text.fontSize = 0.3;
text.maxWidth = 4;
text.textAlign = 'left';     // 'left', 'center', 'right', 'justify'
text.lineHeight = 1.4;
text.letterSpacing = 0.02;
text.whiteSpace = 'normal';  // 'normal' (wrap) or 'nowrap'
text.overflowWrap = 'break-word';

text.anchorX = 'center'; // 'left', 'center', 'right', or 0-1 float
text.anchorY = 'top';    // 'top', 'top-baseline', 'middle', 'bottom', 'bottom-baseline'

text.sync();
scene.add(text);
```

### Phase 3: SDF effects (outline, shadow, glow)
```js
const styledText = new Text();
styledText.text = 'STYLIZED';
styledText.fontSize = 0.8;
styledText.font = '/fonts/Inter-Black.woff';

// Sharp outline (stroke)
styledText.outlineWidth = 0.02;
styledText.outlineColor = 0x000000;
styledText.outlineOpacity = 1.0;
styledText.outlineBlur = 0;

// Soft glow effect
styledText.outlineWidth = 0.08;
styledText.outlineColor = 0x00aaff;
styledText.outlineOpacity = 0.6;
styledText.outlineBlur = 0.04;

// Drop shadow (offset outline)
styledText.outlineOffsetX = 0.01;
styledText.outlineOffsetY = -0.01;
styledText.outlineWidth = 0.015;
styledText.outlineColor = 0x000000;
styledText.outlineOpacity = 0.5;
styledText.outlineBlur = 0.01;

// Outline-only text (no fill)
styledText.fillOpacity = 0;
styledText.outlineWidth = 0.01;
styledText.outlineOpacity = 1;

styledText.sync();
scene.add(styledText);
```

### Phase 4: Custom materials on text
```js
import { createDerivedMaterial } from 'troika-three-text';

const text = new Text();
text.text = 'METAL';
text.fontSize = 1;
text.font = '/fonts/Inter-Black.woff';

// Apply a PBR material for environment reflections
text.material = new THREE.MeshStandardMaterial({
  metalness: 1.0,
  roughness: 0.2,
});
// Disable troika's color override to use the material's own color
text.color = null;

// Derived material: extend a base material with custom shader code
// troika injects its SDF uniforms automatically
const baseMat = new THREE.MeshStandardMaterial({
  metalness: 0.8,
  roughness: 0.3,
});
const derivedMat = createDerivedMaterial(baseMat, {
  uniforms: {
    uTime: { value: 0 },
  },
  vertexDefs: `uniform float uTime;`,
  vertexMainOutro: `
    float wave = sin(position.x * 4.0 + uTime * 2.0) * 0.05;
    gl_Position.y += wave;
  `,
});
text.material = derivedMat;

// Update in render loop
function animate() {
  derivedMat.uniforms.uTime.value = performance.now() / 1000;
  renderer.render(scene, camera);
  requestAnimationFrame(animate);
}
```

### Phase 5: Per-character animation
```js
// For per-character transforms, create individual Text instances
const word = 'ANIMATE';
const chars = word.split('');
const charMeshes = [];
const spacing = 0.45;
const totalWidth = chars.length * spacing;

chars.forEach((char, i) => {
  const t = new Text();
  t.text = char;
  t.fontSize = 0.6;
  t.font = '/fonts/Inter-Bold.woff';
  t.anchorX = 'center';
  t.anchorY = 'middle';
  t.color = 0xffffff;
  t.position.x = i * spacing - totalWidth / 2 + spacing / 2;
  t.sync();
  scene.add(t);
  charMeshes.push(t);
});

function animate(time) {
  const t = time / 1000;
  charMeshes.forEach((mesh, i) => {
    mesh.position.y = Math.sin(t * 3 + i * 0.5) * 0.1;
    mesh.rotation.z = Math.sin(t * 2 + i * 0.3) * 0.05;
  });
  renderer.render(scene, camera);
  requestAnimationFrame(animate);
}
requestAnimationFrame(animate);
```

### Phase 6: R3F integration with drei
```tsx
import { Canvas } from '@react-three/fiber';
import { Text, OrbitControls, Environment } from '@react-three/drei';

function Scene() {
  return (
    <Canvas camera={{ position: [0, 0, 5], fov: 50 }}>
      <Environment preset="studio" />
      <OrbitControls />

      <Text
        font="/fonts/Inter-Bold.woff"
        fontSize={0.5}
        color="white"
        anchorX="center"
        anchorY="middle"
        maxWidth={4}
        textAlign="center"
      >
        Hello from R3F
      </Text>

      <Text
        font="/fonts/Inter-Black.woff"
        fontSize={1}
        anchorX="center"
        anchorY="middle"
        position={[0, -1.5, 0]}
      >
        METAL
        <meshStandardMaterial metalness={1} roughness={0.15} color="#ffffff" />
      </Text>

      <Text
        font="/fonts/Inter-Bold.woff"
        fontSize={0.4}
        color="#ffffff"
        outlineWidth={0.02}
        outlineColor="#00aaff"
        outlineBlur={0.01}
        position={[0, 1.5, 0]}
        anchorX="center"
        anchorY="middle"
      >
        Outlined Text
      </Text>
    </Canvas>
  );
}
```

### Phase 7: Billboard text (always faces camera)
```js
const label = new Text();
label.text = 'Label';
label.fontSize = 0.15;
label.color = 0xffffff;
label.anchorX = 'center';
label.anchorY = 'bottom';
label.position.set(2, 3, 0);
scene.add(label);

// In render loop
function animate() {
  label.lookAt(camera.position);
  renderer.render(scene, camera);
  requestAnimationFrame(animate);
}
// In R3F: wrap with <Billboard><Text ...>Label</Text></Billboard>
```

### Phase 8: Font preloading
```js
import { preloadFont } from 'troika-three-text';

// Preload during loading screen to avoid text pop-in
await new Promise((resolve) => {
  preloadFont(
    {
      font: '/fonts/Inter-Bold.woff',
      characters: 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,!?',
    },
    resolve,
  );
});
// Now Text instances using this font appear immediately on sync()
```

### Phase 9: Disposal
```js
function disposeText(textMesh) {
  textMesh.parent?.remove(textMesh);
  textMesh.dispose();
  if (textMesh.material && textMesh.material !== textMesh._defaultMaterial) {
    textMesh.material.dispose();
  }
}

// Dispose all on teardown
textInstances.forEach(disposeText);
```

## The full reference implementation
```js
import * as THREE from 'three';
import { Text, preloadFont } from 'troika-three-text';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

export function createTextScene(container, fontUrl) {
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x0a0a0f);

  const camera = new THREE.PerspectiveCamera(
    50, container.clientWidth / container.clientHeight, 0.1, 100
  );
  camera.position.set(0, 0, 6);

  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.setSize(container.clientWidth, container.clientHeight);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  container.appendChild(renderer.domElement);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;

  scene.add(new THREE.AmbientLight(0xffffff, 0.5));
  const dirLight = new THREE.DirectionalLight(0xffffff, 1.5);
  dirLight.position.set(3, 5, 4);
  scene.add(dirLight);

  const textInstances = [];

  const headline = new Text();
  headline.text = 'TROIKA';
  headline.font = fontUrl;
  headline.fontSize = 1.2;
  headline.color = 0xffffff;
  headline.anchorX = 'center';
  headline.anchorY = 'middle';
  headline.outlineWidth = 0.03;
  headline.outlineColor = 0x2244aa;
  headline.outlineBlur = 0.015;
  headline.sync();
  scene.add(headline);
  textInstances.push(headline);

  const subtitle = new Text();
  subtitle.text = 'SDF Text Rendering';
  subtitle.font = fontUrl;
  subtitle.fontSize = 0.25;
  subtitle.color = 0x888899;
  subtitle.anchorX = 'center';
  subtitle.anchorY = 'top';
  subtitle.letterSpacing = 0.05;
  subtitle.position.y = -0.8;
  subtitle.sync();
  scene.add(subtitle);
  textInstances.push(subtitle);

  const ro = new ResizeObserver(() => {
    const w = container.clientWidth;
    const h = container.clientHeight;
    renderer.setSize(w, h);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
  });
  ro.observe(container);

  let raf;
  function animate() {
    raf = requestAnimationFrame(animate);
    const t = performance.now() / 1000;
    headline.position.y = Math.sin(t * 0.5) * 0.05;
    controls.update();
    renderer.render(scene, camera);
  }
  animate();

  return function dispose() {
    cancelAnimationFrame(raf);
    ro.disconnect();
    controls.dispose();
    textInstances.forEach(t => t.dispose());
    renderer.dispose();
    container.removeChild(renderer.domElement);
  };
}
```

## Tuning the feel
| Parameter | Value | Rationale |
|---|---|---|
| fontSize | 0.2-2.0 world units | For a camera at z=5 with fov=50, fontSize 0.5 fills roughly 10% of viewport height. |
| letterSpacing | 0-0.05 | Tight tracking (0) for body text. 0.02-0.05 for uppercase display text. Negative for very tight display. |
| lineHeight | 1.2-1.6 | 1.2 for tight headlines. 1.4-1.5 for readable body. Above 1.6 looks too loose. |
| outlineWidth | 0.005-0.05 | Relative to fontSize. 0.01 is thin stroke. Above 0.05 is heavy. |
| outlineBlur | 0-0.03 | 0 for sharp. 0.01-0.02 for soft glow. Above 0.03 is diffuse halo. |
| sdfGlyphSize | 64 (default) | 32 for small body text. 128 for large display needing extra crispness. Higher = more VRAM. |
| Billboard lookAt rate | every frame | For labels tracking world objects. For static labels, compute once. |

## Variants

### 1. World-space label system
Many small Text instances billboarded to face camera. For data viz labels, hotspots, map markers.

### 2. Kinetic typography (scroll-driven)
Individual character Text instances driven by scroll progress. Combine with GSAP ScrollTrigger.

### 3. Metallic/reflective display text
Text with MeshPhysicalMaterial receiving environment reflections. Requires scene.environment from `three-environment-hdri-reflections`.

### 4. Long-form paragraph text in 3D
Text with maxWidth, textAlign 'justify', lineHeight 1.5. For museum exhibits, VR reading surfaces.

### 5. Animated counter/ticker
Text content updates frequently. Call text.text = newValue; text.sync(). Troika handles re-layout efficiently.

## Performance budget
| Metric | Target | Notes |
|---|---|---|
| SDF atlas generation | < 100 ms per font | One-time, runs in Web Worker. Preload to avoid pop-in. |
| Glyph count per Text | < 5000 chars | Above this, layout is noticeable. Split into multiple instances. |
| Text instances in scene | < 50 | Each is one draw call. |
| Atlas VRAM | 1-4 MB per font | Grows with unique characters. CJK fonts can be large. |
| sync() frequency | Only on change | Never per-frame. |

Cut first: reduce sdfGlyphSize to 32 for small text. Limit unique fonts. Use DOM for non-essential labels.

## Accessibility
- WebGL text is invisible to screen readers. Provide a visually-hidden DOM element mirroring the text content.
- For prefers-reduced-motion, freeze per-character animation but keep text visible and readable.
- Color contrast against scene background must meet WCAG AA (4.5:1 body, 3:1 large). Test via screenshot.
- Text at steep 3D angles becomes unreadable. Clamp rotation or billboard.

```js
const ariaDiv = document.createElement('div');
ariaDiv.setAttribute('aria-live', 'polite');
ariaDiv.textContent = text.text;
ariaDiv.style.cssText = 'position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)';
container.appendChild(ariaDiv);
```

## Anti-slop rules
1. Do NOT use Three.js TextGeometry when you need flat/billboard text. It generates thousands of triangles for geometry you never see the side of.
2. Do NOT call sync() every frame. It triggers async layout computation.
3. Do NOT load WOFF2 fonts with troika. It does not support WOFF2 decompression. Use TTF, OTF, or WOFF.
4. Do NOT set fontSize in pixel units. Troika works in world-space units.
5. Do NOT forget to dispose Text instances. Each holds geometry and atlas references.
6. Do NOT use more than 3 different fonts in one scene. Each generates a separate SDF atlas.
7. Do NOT place important text at extreme 3D angles where it becomes unreadable.
8. Do NOT use fillOpacity 0 without outlineWidth > 0. Text becomes invisible.
9. Do NOT animate text.text with full string replacement at 60fps. Batch updates to every 2-3 frames for tickers.
10. Do NOT use troika for labels that could be CSS positioned elements. CSS text is always crisper and more accessible.

## Integration notes
- Composes with `three-js-fundamentals` for scene/camera/renderer/render loop.
- Composes with `three-environment-hdri-reflections` for metallic/reflective text materials needing scene.environment.
- Composes with `hero-interactive-3d-text` (that toolkit uses TextGeometry for extruded 3D letters; this one uses troika for flat SDF text).
- Composes with `hero-particle-text-formation` for transition effects where particles form into text positions.
- Conflict: troika's internal material is a modified MeshBasicMaterial that ignores scene lights. Set a custom MeshStandardMaterial and text.color = null to fix.

## Ship checklist
- [ ] Font file is TTF, OTF, or WOFF (not WOFF2)
- [ ] Font preloaded during loading screen
- [ ] sync() only called when text or layout props change
- [ ] Text instances disposed on unmount/route change
- [ ] Visually-hidden DOM mirror for screen reader accessibility
- [ ] prefers-reduced-motion freezes per-character animation
- [ ] fontSize in world-space units, not pixels
- [ ] anchorX/anchorY set deliberately
- [ ] Color contrast against background meets WCAG AA
- [ ] Resize handler updates renderer and camera
- [ ] Custom material tested (color override disabled if needed)
- [ ] No more than 3 unique fonts in scene
