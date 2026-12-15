---
name: three-text-troika-3d-eval
description: Use when verifying that troika-three-text SDF 3D text was actually implemented correctly. Adversarial audit, not a summary.
pairs_with: three-text-troika-3d
---

# Eval: Troika 3D Text with SDF Rendering

## What this audits
The most commonly shipped failure: text appears but is either not using troika (falls back to TextGeometry with heavy meshes), sync() is called per-frame tanking performance, fonts are WOFF2 (silently fail or fall back to system font), text instances are never disposed, or no screen-reader-accessible DOM mirror exists for the WebGL-rendered text.

## Evidence required
- Source files for text creation, layout, and disposal
- A running instance in a browser with DevTools open
- Network tab showing font file load (format, size)
- Performance recording of 5 seconds of the render loop
- Elements panel to check for visually-hidden accessible text mirror
- `renderer.info` output for draw call and geometry count

## Automated checks
```js
// Paste in DevTools console

// 1. Check that troika Text instances exist (not TextGeometry)
const scene = window.__scene || window.scene;
let troikaCount = 0;
let textGeoCount = 0;
scene.traverse(obj => {
  if (obj.textRenderInfo !== undefined) troikaCount++;
  if (obj.geometry?.type === 'TextGeometry') textGeoCount++;
});
console.assert(troikaCount > 0, 'FAIL: No troika Text instances found');
console.assert(textGeoCount === 0, 'WARNING: TextGeometry found alongside troika');
console.log(`Troika instances: ${troikaCount}, TextGeometry instances: ${textGeoCount}`);

// 2. Check font format in network tab
// FAIL if any .woff2 font loaded for troika (it cannot decompress WOFF2)
performance.getEntriesByType('resource')
  .filter(r => r.name.match(/\.(woff2)$/i))
  .forEach(r => console.warn('FAIL: WOFF2 font loaded:', r.name));

// 3. Check for accessible DOM mirror
const hiddenText = document.querySelectorAll('[aria-live], .sr-only, [class*="visually-hidden"]');
console.assert(
  hiddenText.length > 0,
  'FAIL: No visually-hidden accessible text element found'
);

// 4. Check draw calls relative to text count
const info = renderer.info || window.__renderer?.info;
if (info) {
  console.log(`Draw calls: ${info.render.calls}, Triangles: ${info.render.triangles}`);
  // troika: ~2 triangles per Text instance (one quad). TextGeometry: hundreds per letter.
}
```

```bash
# Static source checks
# Check for sync() calls -- should NOT be inside animate/render loop
grep -n "sync()" src/**/*.{js,ts,tsx} | head -20
# FAIL if sync() appears inside requestAnimationFrame or useFrame callback

# Check for disposal
grep -n "\.dispose()" src/**/*.{js,ts,tsx} | grep -i "text" || echo "FAIL: No text disposal found"

# Check font format
grep -rn "\.woff2" src/**/*.{js,ts,tsx} && echo "FAIL: WOFF2 font reference found"
```

## Manual inspection protocol
1. Open the scene. Zoom the camera very close to the text surface. FAIL if edges become jagged/pixelated (indicates TextGeometry or canvas texture, not SDF rendering).
2. Zoom the camera very far from the text. FAIL if text becomes blurry or aliased. SDF text should remain crisp at any distance.
3. Open Performance tab, record 5 seconds. Look for recurring sync() or font-related worker activity. FAIL if sync() fires every frame (visible as repeated "troika" worker messages in the timeline).
4. Inspect the Elements panel. Search for visually-hidden text content matching the 3D text. FAIL if no accessible DOM mirror exists.
5. Resize the browser window. FAIL if text becomes stretched or the canvas does not resize.
6. If text uses a custom material (MeshStandardMaterial), verify it responds to scene lights. FAIL if text is unlit (troika's default material is MeshBasicMaterial, which ignores lights).
7. Navigate away and back (in an SPA). Check renderer.info.memory.geometries. FAIL if geometry count grows on each navigation (indicates text instances are not disposed).

## Scoring rubric
| # | Criterion | 0 | 1 | 2 | Weight |
|---|---|---|---|---|---|
| 1 | SDF rendering used | TextGeometry or canvas texture | Troika imported but misconfigured | Troika Text with correct SDF rendering | 3 |
| 2 | Font format correct | WOFF2 (broken) | System font fallback (no custom font) | TTF/OTF/WOFF loaded correctly | 2 |
| 3 | sync() usage | Called per-frame in render loop | Called on text change but not throttled | Called only on actual content/layout change | 3 |
| 4 | Text disposal | No dispose calls | Partial (text removed from scene but not disposed) | Full dispose() on unmount with material cleanup | 2 |
| 5 | Accessibility | No DOM mirror, no ARIA | Canvas has aria-hidden but no text mirror | Visually-hidden DOM element with matching text content | 2 |
| 6 | Resize handling | No resize handler | Handler updates renderer but not camera | Full resize with renderer, camera, DPR | 1 |
| 7 | Custom material integration | Material assigned but text unlit or color wrong | Material works but troika color override conflicts | Material correct, color = null when using material's color | 2 |
| 8 | Layout properties | No layout (default everything) | Some layout (fontSize, anchor) | Full layout: maxWidth, alignment, lineHeight, letterSpacing | 1 |
| 9 | Font preloading | No preload, visible pop-in | Font loads but no preload call | preloadFont() or equivalent used, no pop-in | 2 |
| 10 | Performance | >100 draw calls for text alone | Reasonable but some waste | 1 draw call per Text instance, no per-frame sync | 2 |

**Total: 20 points. Ship threshold: 15+. Below 10 is a no-ship.**

## Common false passes
1. **Text looks fine at default zoom but was never tested zoomed in.** Canvas-texture text and TextGeometry both look acceptable at a distance. Only close-up reveals the SDF advantage (or its absence).
2. **troika imported but Text never constructed.** The import alone does nothing. Check for `new Text()` or `<Text>` in JSX.
3. **sync() appears to be called correctly but is inside a useEffect with missing deps.** In R3F, a useEffect that re-runs on every render triggers sync() every frame.
4. **Font loads successfully but is the browser's fallback, not the intended font.** Troika silently falls back to a system sans-serif if the font URL 404s. Check network tab for actual font load.
5. **Disposal called on the Text but not on a separately-assigned custom material.** Custom materials must be disposed independently; Text.dispose() only cleans up its own internal resources.
6. **Text has aria-hidden="true" on the canvas but no alternative text element exists anywhere.** aria-hidden correctly hides the inaccessible canvas but does not replace it with accessible content.

## Required fixes by failure mode
| Failure | Root cause fix |
|---|---|
| Jagged text at close range | Replace TextGeometry with troika-three-text |
| sync() running per frame | Move sync() call to only fire on text/layout prop changes, not in animate loop |
| Font not loading (404 or WOFF2) | Convert font to TTF/OTF/WOFF, verify URL in network tab |
| Text unlit with custom material | Set text.color = null when using MeshStandardMaterial |
| Memory leak on navigation | Call text.dispose() in cleanup/unmount, dispose custom materials separately |
| No screen reader access | Add visually-hidden DOM element mirroring text content |
| Text pop-in on first render | Use preloadFont() during loading screen |

## Verdict format
```
Troika 3D Text Audit
Score: X / 20
| Criterion | Score | Note |
|---|---|---|
...
Blocking issues: [list]
SHIP / NO SHIP
```
