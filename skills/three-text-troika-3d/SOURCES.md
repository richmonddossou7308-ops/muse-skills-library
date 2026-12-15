# Sources

## Corpus files examined
- `skills/primitives/three-js-fundamentals/SKILL.md` -- base scene setup, renderer configuration, color space, resize handling. Foundation for all Three.js toolkits.
- `skills/hero/hero-interactive-3d-text/SKILL.md` -- mined for the TextGeometry approach contrast (extruded meshes, physics, heavy triangle count). This toolkit is the SDF alternative to that approach.
- `skills/hero/hero-particle-text-formation/SKILL.md` -- mined for canvas text sampling technique. Troika replaces the need for canvas sampling by providing built-in text layout.
- `skills/primitives/shader-postprocessing/SKILL.md` -- checked for integration with text materials and postprocessing pipeline.
- `skills/primitives/react-three-fiber-drei/SKILL.md` -- checked for drei's Text component documentation (wraps troika internally).

## Corpus index searches
- Searched for: `troika`, `3d.?text`, `sdf.?text`, `msdf`, `text.?mesh`, `font.?3d`, `text.?geometry`, `textmesh`, `three.*text`, `font.*load`, `typeface`. No corpus files specifically about troika-three-text or SDF text rendering were found beyond the existing primitives.
- Substance 3D texturing files matched the text search but are unrelated (Adobe Substance 3D Painter workflow, not web 3D text).

## External knowledge applied
- troika-three-text v0.50 API documentation and source code.
- SDF rendering technique (Valve's original 2007 paper on distance field rendering for game text).
- opentype.js font parsing (bundled inside troika).
- drei Text component source (wraps troika-three-text with R3F integration).
