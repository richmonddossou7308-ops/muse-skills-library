---
name: svg-motion-designer
description: "Transform static SVG files and vector graphics into animated After Effects shape layers using ExtendScript. Covers vector path conversion, Trim Paths stroke reveals, shape morphing, layer separation, gradient vector styling, and fluid motion design."
---

# SVG Motion Designer Skill

This skill specializes in translating vector illustrations, SVG designs, icons, and logos into living, editable Adobe After Effects vector shape layers with procedural animation controllers.

---

## When to Activate

- Converting SVG paths or icons into native After Effects shape layers.
- Designing write-on / line-drawing animations using **Trim Paths**.
- Creating shape morphs, liquid blobs, geometric bursts, and logo resolves.
- Separating layered vector art into staggered 2D/2.5D animation elements.

---

## Core Workflows

### 1. Native Shape Layer Construction via ExtendScript
Rather than importing flat raster graphics, construct native `ShapeLayer` objects directly in ExtendScript. Native shapes scale infinitely and support vector operators.

```javascript
// Function: Create a vector circle with stroke and fill
function createVectorCircle(comp, name, radius, strokeColor, fillColor, strokeWidth) {
    var shapeLayer = comp.layers.addShape();
    shapeLayer.name = name;

    var contents = shapeLayer.property("ADBE Root Vectors Group");
    var shapeGroup = contents.addProperty("ADBE Vector Group");
    var groupContents = shapeGroup.property("ADBE Vectors Group");

    // Add Ellipse Path
    var ellipse = groupContents.addProperty("ADBE Vector Shape - Ellipse");
    ellipse.property("ADBE Vector Ellipse Size").setValue([radius * 2, radius * 2]);

    // Add Fill
    if (fillColor) {
        var fill = groupContents.addProperty("ADBE Vector Graphic - Fill");
        fill.property("ADBE Vector Fill Color").setValue(fillColor);
    }

    // Add Stroke
    if (strokeColor && strokeWidth > 0) {
        var stroke = groupContents.addProperty("ADBE Vector Graphic - Stroke");
        stroke.property("ADBE Vector Stroke Color").setValue(strokeColor);
        stroke.property("ADBE Vector Stroke Width").setValue(strokeWidth);
    }

    return shapeLayer;
}
```

### 2. Animated Stroke Reveal (Trim Paths)
Trim Paths (`ADBE Vector Filter - Trim`) is the motion graphics standard for drawing logos, technical outlines, and UI wireframes:

```javascript
function applyTrimPathsReveal(shapeLayer, startTime, duration) {
    var contents = shapeLayer.property("ADBE Root Vectors Group");
    var trim = contents.addProperty("ADBE Vector Filter - Trim");
    
    var endProp = trim.property("ADBE Vector Trim End");
    endProp.setValueAtTime(startTime, 0);
    endProp.setValueAtTime(startTime + duration, 100);

    // Apply smooth cubic ease out
    var easeIn = new KeyframeEase(0, 33.33);
    var easeOut = new KeyframeEase(0, 85.0); // high influence for snappy reveal
    endProp.setTemporalEaseAtKey(1, [easeIn], [easeOut]);
    endProp.setTemporalEaseAtKey(2, [easeIn], [easeOut]);
}
```

### 3. Custom Bezier Path Creation
Convert arbitrary SVG path coordinate data into After Effects `Shape` objects:

```javascript
function createCustomBezierShape(comp, name, vertices, inTangents, outTangents, closed, strokeColor, strokeWidth) {
    var shapeLayer = comp.layers.addShape();
    shapeLayer.name = name;

    var myShape = new Shape();
    myShape.vertices = vertices;       // [[x1, y1], [x2, y2], ...]
    myShape.inTangents = inTangents;   // [[dx, dy], ...]
    myShape.outTangents = outTangents; // [[dx, dy], ...]
    myShape.closed = closed;

    var contents = shapeLayer.property("ADBE Root Vectors Group");
    var group = contents.addProperty("ADBE Vector Group");
    var groupContents = group.property("ADBE Vectors Group");

    var pathProp = groupContents.addProperty("ADBE Vector Shape - Group");
    pathProp.property("ADBE Vector Shape").setValue(myShape);

    if (strokeColor) {
        var stroke = groupContents.addProperty("ADBE Vector Graphic - Stroke");
        stroke.property("ADBE Vector Stroke Color").setValue(strokeColor);
        stroke.property("ADBE Vector Stroke Width").setValue(strokeWidth || 2);
    }

    return shapeLayer;
}
```

### 4. Vector Burst Generator
For explosive accents, button clicks, and graphic pops:

```javascript
function createShapeBurst(comp, pos, count, rayLength, color, startTime) {
    for (var i = 0; i < count; i++) {
        var angle = (i / count) * 2 * Math.PI;
        var dx = Math.cos(angle) * rayLength;
        var dy = Math.sin(angle) * rayLength;

        var ray = comp.layers.addShape();
        ray.name = "Burst_Ray_" + i;
        ray.property("Position").setValue(pos);

        var myShape = new Shape();
        myShape.vertices = [[0, 0], [dx, dy]];
        myShape.closed = false;

        var contents = ray.property("ADBE Root Vectors Group");
        var group = contents.addProperty("ADBE Vector Group");
        var gContents = group.property("ADBE Vectors Group");
        var path = gContents.addProperty("ADBE Vector Shape - Group");
        path.property("ADBE Vector Shape").setValue(myShape);

        var stroke = gContents.addProperty("ADBE Vector Graphic - Stroke");
        stroke.property("ADBE Vector Stroke Color").setValue(color);
        stroke.property("ADBE Vector Stroke Width").setValue(3);

        // Trim animate
        var trim = contents.addProperty("ADBE Vector Filter - Trim");
        var startProp = trim.property("ADBE Vector Trim Start");
        var endProp = trim.property("ADBE Vector Trim End");

        endProp.setValueAtTime(startTime, 0);
        endProp.setValueAtTime(startTime + 0.3, 100);

        startProp.setValueAtTime(startTime + 0.1, 0);
        startProp.setValueAtTime(startTime + 0.4, 100);
    }
}
```

---

## Animation Principles for Vector Motion
- **Overshoot & Squash/Stretch**: Always overshoot final scale to 105% before settling at 100%.
- **Staggering**: When revealing multi-part SVG illustrations, offset each layer's entrance by 2 to 4 frames (`0.06s` to `0.13s`).
- **Directional Continuity**: Outlines should lead into fills; never pop fill color before the enclosing stroke finishes drawing.
