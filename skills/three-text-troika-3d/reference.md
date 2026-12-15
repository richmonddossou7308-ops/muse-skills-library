# Troika 3D Text Reference

## troika-three-text API
| Property | Type | Default | Description |
|---|---|---|---|
| text | string | '' | The text content to render |
| font | string/null | null | URL to a TTF, OTF, or WOFF font file. Null uses default sans-serif. |
| fontSize | number | 0.1 | Size in world units |
| color | number/string/null | 0xffffff | Text fill color. Set null to use material's color. |
| maxWidth | number | Infinity | Word wrap width in world units |
| textAlign | string | 'left' | 'left', 'center', 'right', 'justify' |
| lineHeight | number | 'normal' | Line height as multiplier of fontSize. 'normal' ~1.2. |
| letterSpacing | number | 0 | Extra space between glyphs in world units |
| whiteSpace | string | 'normal' | 'normal' (wrap) or 'nowrap' |
| overflowWrap | string | 'normal' | 'normal' or 'break-word' |
| anchorX | string/number | 0 | 'left', 'center', 'right', or 0-1 float |
| anchorY | string/number | 0 | 'top', 'top-baseline', 'middle', 'bottom', 'bottom-baseline', or 0-1 |
| textIndent | number | 0 | First-line indent in world units |
| direction | string | 'auto' | 'auto', 'ltr', 'rtl' |
| clipRect | [number,4] | null | [minX, minY, maxX, maxY] clipping rectangle in local coords |
| depthOffset | number | 0 | Z-fighting fix: shifts depth buffer value |
| curveRadius | number | 0 | Curves text around a cylinder of this radius |
| material | Material | null | Override the default MeshBasicMaterial |
| fillOpacity | number | 1 | Opacity of the text fill |
| outlineWidth | number/string | 0 | Outline thickness. Number = world units. String = percentage. |
| outlineColor | number/string | 0x000000 | Outline color |
| outlineOpacity | number | 1 | Outline opacity |
| outlineBlur | number/string | 0 | Outline blur distance |
| outlineOffsetX | number | 0 | Outline horizontal offset |
| outlineOffsetY | number | 0 | Outline vertical offset |
| strokeWidth | number | 0 | Alternative to outlineWidth, applies inside the glyph |
| strokeColor | number/string | 0x808080 | Stroke color |
| strokeOpacity | number | 1 | Stroke opacity |
| sdfGlyphSize | number | 64 | Resolution of SDF atlas per glyph. 32-128 range. |
| gpuAccelerateSDF | boolean | true | Use WebGL to generate SDF atlas |
| glyphGeometryDetail | number | 1 | Subdivision of glyph quads. Higher = smoother curves at extreme zoom. |

## Methods
| Method | Description |
|---|---|
| sync(callback?) | Triggers async text layout and SDF generation. Callback fires when ready. |
| dispose() | Frees geometry and atlas references. Must be called on teardown. |

## Static functions
| Function | Description |
|---|---|
| preloadFont({font, characters}, callback) | Pre-generates SDF atlas for specified characters. Use during loading screen. |

## createDerivedMaterial API
```js
import { createDerivedMaterial } from 'troika-three-text';
const derived = createDerivedMaterial(baseMaterial, {
  uniforms: {},
  defines: {},
  vertexDefs: '',       // GLSL prepended before main()
  vertexMainIntro: '',  // GLSL inserted at start of main()
  vertexMainOutro: '',  // GLSL inserted at end of main()
  vertexTransform: '',  // GLSL that can modify position/normal
  fragmentDefs: '',
  fragmentMainIntro: '',
  fragmentMainOutro: '',
  fragmentColorTransform: '',
  timeUniform: null,
});
```

## SDF rendering explained
Signed Distance Fields store the distance from each pixel to the nearest glyph edge. Inside the glyph, distance is negative; outside, positive. The fragment shader tests this distance against a threshold:
- `distance < 0` = inside the glyph (fill color)
- `distance > 0` = outside (discard or background)
- Anti-aliasing: `smoothstep` over a narrow band around the edge

This gives resolution-independent rendering because the distance field scales correctly at any zoom level, unlike rasterized bitmap fonts which become pixelated.

Outlines, glows, and shadows work by testing different distance thresholds:
- `distance < outlineWidth` = outline region
- `distance < outlineWidth + outlineBlur` = glow falloff region

## Font format compatibility
| Format | Supported | Notes |
|---|---|---|
| TTF (.ttf) | Yes | Best compatibility |
| OTF (.otf) | Yes | Works for most fonts |
| WOFF (.woff) | Yes | Compressed, web-optimized |
| WOFF2 (.woff2) | No | Troika cannot decompress Brotli-compressed WOFF2 |
| EOT (.eot) | No | Legacy IE format, not supported |

## Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| Text not visible | sync() not called | Call text.sync() after setting properties |
| Text shows system font | Font URL 404 or WOFF2 format | Check network tab, use TTF/OTF/WOFF |
| Text ignores scene lights | Default MeshBasicMaterial used | Assign MeshStandardMaterial via text.material |
| Text color wrong with custom material | Troika's color uniform overrides material color | Set text.color = null |
| Text appears, disappears, reappears | sync() called too frequently | Debounce sync() calls |
| Text pop-in on first render | SDF atlas generated on demand | Use preloadFont() |
| Memory grows over time | Text instances not disposed | Call text.dispose() on unmount |
| Text too large/small | fontSize in wrong units | fontSize is world units, not pixels |
| Outline looks blocky | sdfGlyphSize too low | Increase sdfGlyphSize to 128 for large display text |
| CJK characters missing | Characters not in initial atlas | Set characters prop or let troika generate on demand |
