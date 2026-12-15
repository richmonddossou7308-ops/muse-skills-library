---
name: html-motion-engine
description: "Bridge web-native animation technologies (HTML5, CSS3, GSAP, Canvas, Cursor trails, Web UI mockups) with Adobe After Effects. Covers local browser previewing, transparent PNG sequence / WebM rendering, and automated asset ingestion into AE timelines via ExtendScript."
---

# HTML & Web Motion Engine Skill

This skill defines the pipeline for utilizing web animation libraries (GSAP, CSS `@keyframes`, WebGL, HTML/Canvas) to generate complex, fluid, or procedural motion graphics that are computationally difficult in native ExtendScript, and bringing them seamlessly into After Effects.

---

## When to Activate

- Creating modern browser UI interactions, cursor clicks, hover states, and app mockups.
- Building complex kinetic typography or layouts using GSAP (`SplitType` / `Flip` / `Draggable`).
- Generating web-native particle clouds, fluid ribbons, or interactive DOM cards.
- Rendering web animations to transparent frames (PNG sequences or ProRes 4444) and auto-importing into AE.

---

## Pipeline Architecture

```text
1. Code Web Scene (HTML / CSS / JS / GSAP)
       ↓
2. Preview in Headless Chrome / Puppeteer or Local Browser
       ↓
3. Capture Exact Frame-by-Frame (Transparent PNG Sequence)
       ↓
4. Auto-Import to After Effects via ExtendScript (FootageItem)
       ↓
5. Place in Comp with Native Tracking, Camera, and Color Grade
```

---

## Reusable Web Engine Template (GSAP + Canvas)

Save as an HTML file in `AE-AI-Studio/engines/html-css/template.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Motion Engine Preview</title>
  <style>
    body {
      margin: 0;
      background: transparent;
      overflow: hidden;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }
    .hud-card {
      width: 480px;
      padding: 32px;
      background: rgba(15, 23, 42, 0.85);
      backdrop-filter: blur(16px);
      border: 1px solid rgba(56, 189, 248, 0.3);
      border-radius: 16px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5), 0 0 30px rgba(56, 189, 248, 0.15);
      color: #F8FAFC;
    }
    .hud-header {
      font-size: 14px;
      text-transform: uppercase;
      letter-spacing: 2px;
      color: #38BDF8;
      margin-bottom: 12px;
    }
    .hud-value {
      font-size: 48px;
      font-weight: 800;
      letter-spacing: -1px;
    }
  </style>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
</head>
<body>
  <div class="hud-card" id="card">
    <div class="hud-header">Core Quantum Reactor</div>
    <div class="hud-value" id="counter">0%</div>
  </div>

  <script>
    const tl = gsap.timeline();
    tl.from("#card", { scale: 0.8, opacity: 0, duration: 1, ease: "power4.out" })
      .to("#counter", {
        innerHTML: "100%",
        duration: 2.5,
        snap: { innerHTML: 1 },
        ease: "power2.inOut"
      }, "-=0.5");
  </script>
</body>
</html>
```

---

## After Effects ExtendScript Ingestion Script

Once frames are rendered or video is generated, import it directly into the active AE composition:

```javascript
function importWebRenderSequence(comp, folderPath, frameRate, layerName) {
    var importOptions = new ImportOptions();
    var firstFile = new File(folderPath + "/frame_0000.png");
    
    if (!firstFile.exists) {
        alert("Render sequence file not found at: " + firstFile.fsName);
        return null;
    }

    importOptions.file = firstFile;
    importOptions.sequence = true;
    importOptions.forceAlphabetical = true;

    var footage = app.project.importFile(importOptions);
    footage.mainSource.conformFrameRate = frameRate || 30;

    // Add into composition
    var layer = comp.layers.add(footage);
    layer.name = layerName || "WebMotion_RenderSequence";
    layer.blendingMode = BlendingMode.NORMAL;
    
    return layer;
}
```

---

## Best Practices
- **Strict Frame Timing**: In web animation, do not rely on `requestAnimationFrame` wall-clock time when recording frames. Step time programmatically (`tl.time(frame / fps)`) to ensure zero dropped frames or temporal jitter.
- **Alpha Transparency**: Always test on a checkered background to guarantee pure premultiplied or straight alpha channels.
- **Resolution Matching**: Always generate the web viewport at 1:1 pixel parity with the AE comp (`1920x1080` or `3840x2160`).
