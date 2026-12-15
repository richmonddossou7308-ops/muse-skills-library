# design-motion/ — design et motion design extrême (4,1 Go local)

Détail complet, versions, licences, commandes et limites :
`../REGISTRE-OUTILS.md` §8 et §16. Ici, uniquement le texte/code léger :

- `js/` — Remotion 4.0.549, HyperFrames 0.10.39, GSAP 3.15.1, three, p5,
  lottie-web, sharp, Motion Canvas 3.17.2 : `package.json` + lock épinglés,
  composition d'exemple `src/GlassTitle.jsx`, tests versions/sharp,
  `motion-canvas/` et `hyperframes-test/` (sans `node_modules`, sans le
  `gsap.min.js` vendoré, sans les AGENTS/CLAUDE générés).
- `venv-motion/requirements.txt` — Manim 0.22.1, python-lottie, ModernGL…
  (venv non inclus) ; scripts de preuve dans `proofs-python/`.
- `graphic/` — resvg/usvg, vtracer, potrace, ImageMagick, Inkscape :
  README + wrappers texte ; binaires/AppImage extraite non inclus.
- `anim3d/` — Blender 4.5.17 LTS (sha256 inclus), Natron 2.5.0, Playwright,
  VapourSynth R82, Synfig différé : README + manifest Playwright ; binaires
  non inclus. Scripts de preuve dans `proofs-anim3d/`.
- `fonts/` — textes de licence SIL OFL 1.1 seulement ; les TTF
  (Inter/Montserrat/Poppins/Bebas Neue) ne sont pas redistribués ici.
- `glslviewer/` — glslViewer 3.5.2 différé (libavcodec incompatible),
  .deb non inclus ; ModernGL+Xvfb couvre le besoin shader.
- Preuves média (proofs-js/, frames PNG, MP4…) : non incluses, résultats
  chiffrés dans le registre.
