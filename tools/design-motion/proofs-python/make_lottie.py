"""Generate a Lottie animation with python-lottie (PyPI: lottie) + GIF export if possible."""
import json, os
from lottie import objects
from lottie.objects import Animation, ShapeLayer
from lottie.objects.shapes import Ellipse, Rect, Fill, Stroke, Transform
from lottie.utils.color import Color
from lottie.exporters import exporters

OUT = os.path.dirname(os.path.abspath(__file__))
anim = Animation(60)  # 60 frames
anim.width, anim.height = 720, 720
anim.frame_rate = 30
anim.name = "MotionProof"

# Bouncing / scaling circle
layer = ShapeLayer()
layer.name = "circle"
group = objects.shapes.Group()
ellipse = Ellipse()
ellipse.size.value = objects.NVector(220, 220)
fill = Fill(Color(0.1, 0.75, 0.95))
group.add_shape(ellipse)
group.add_shape(fill)
tr = Transform()
group.add_shape(tr)
layer.add_shape(group)
# animate position: keyframes
layer.transform.position.add_keyframe(0, objects.NVector(160, 360))
layer.transform.position.add_keyframe(30, objects.NVector(560, 180))
layer.transform.position.add_keyframe(60, objects.NVector(160, 360))
layer.transform.scale.add_keyframe(0, objects.NVector(60, 60))
layer.transform.scale.add_keyframe(30, objects.NVector(130, 130))
layer.transform.scale.add_keyframe(60, objects.NVector(60, 60))
anim.add_layer(layer)

# Rotating rounded square
layer2 = ShapeLayer()
layer2.name = "square"
g2 = objects.shapes.Group()
rect = Rect()
rect.size.value = objects.NVector(180, 180)
rect.rounded.value = 30
g2.add_shape(rect)
g2.add_shape(Fill(Color(0.95, 0.35, 0.55)))
g2.add_shape(Transform())
layer2.add_shape(g2)
layer2.transform.position.value = objects.NVector(360, 480)
layer2.transform.rotation.add_keyframe(0, 0)
layer2.transform.rotation.add_keyframe(60, 360)
anim.add_layer(layer2)

json_path = os.path.join(OUT, "lottie-proof.json")
with open(json_path, "w") as f:
    json.dump(anim.to_dict(), f)
print("JSON:", json_path, os.path.getsize(json_path), "bytes")
data = json.load(open(json_path))
print("valid JSON, layers:", len(data.get("layers", [])), "w/h:", data.get("w"), data.get("h"),
      "fr:", data.get("fr"), "ip/op:", data.get("ip"), data.get("op"))
print("exporters loader:", exporters)
# Try GIF export (needs cairo/gif extras; report honestly)
try:
    from lottie.exporters.gif import export_gif
    gif_path = os.path.join(OUT, "lottie-proof.gif")
    export_gif(anim, gif_path)
    print("GIF:", gif_path, os.path.getsize(gif_path), "bytes")
except Exception as e:
    print("GIF export unavailable:", type(e).__name__, e)

# SVG frame export (pure python, no glaxnimate/Qt needed unlike GIF)
try:
    from lottie.exporters.svg import export_svg
    svg_path = os.path.join(OUT, "lottie-proof-frame30.svg")
    export_svg(anim, svg_path, frame=30)
    print("SVG frame30:", svg_path, os.path.getsize(svg_path), "bytes")
except Exception as e:
    print("SVG export unavailable:", type(e).__name__, e)
