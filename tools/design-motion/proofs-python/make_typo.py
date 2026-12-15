"""fonttools inspection + PIL 720x1280 glassmorphism title with Bebas/Montserrat."""
import os
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.expanduser("~/workspace/tools/design-motion")
FONTS = os.path.join(BASE, "fonts")
OUT = os.path.join(BASE, "proofs-python")

for name in ["BebasNeue-Regular.ttf", "Montserrat-var.ttf", "Poppins-Bold.ttf", "Inter-var.ttf"]:
    f = TTFont(os.path.join(FONTS, name))
    fam = f["name"].getDebugName(1); full = f["name"].getDebugName(4)
    glyphs = len(f.getGlyphOrder())
    print(f"{name}: family={fam!r} full={full!r} glyphs={glyphs} tables={sorted(f.keys())[:6]}")

W, H = 720, 1280
# vertical gradient background (deep navy -> teal -> violet)
img = Image.new("RGB", (W, H))
px = img.load()
top, mid, bot = (8, 12, 38), (10, 90, 110), (70, 20, 110)
for y in range(H):
    t = y / H
    if t < 0.5:
        c = tuple(int(top[i] + (mid[i]-top[i]) * t*2) for i in range(3))
    else:
        c = tuple(int(mid[i] + (bot[i]-mid[i]) * (t-0.5)*2) for i in range(3))
    for x in range(0, W, 4):
        for dx in range(4):
            px[x+dx, y] = c
# decorative blurred orbs
orb = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(orb)
od.ellipse([-120, 80, 320, 520], fill=(0, 200, 255, 110))
od.ellipse([420, 700, 860, 1140], fill=(255, 80, 180, 100))
od.ellipse([180, 420, 560, 800], fill=(255, 190, 60, 70))
img = Image.alpha_composite(img.convert("RGBA"), orb.filter(ImageFilter.GaussianBlur(70)))
# glass panel: blurred crop + white veil + border
panel = (60, 380, W-60, 900)
crop = img.crop(panel).filter(ImageFilter.GaussianBlur(18))
veil = Image.new("RGBA", crop.size, (255, 255, 255, 52))
glass = Image.alpha_composite(crop, veil)
mask = Image.new("L", crop.size, 0)
ImageDraw.Draw(mask).rounded_rectangle([0,0,crop.size[0],crop.size[1]], radius=36, fill=255)
img.paste(glass, panel[:2], mask)
d = ImageDraw.Draw(img)
d.rounded_rectangle(panel, radius=36, outline=(255, 255, 255, 200), width=3)
bebas = ImageFont.truetype(os.path.join(FONTS, "BebasNeue-Regular.ttf"), 118)
mont = ImageFont.truetype(os.path.join(FONTS, "Montserrat-var.ttf"), 40)
try:
    mont.set_variation_by_axes([700])
except Exception as e:
    print("variation:", e)
small = ImageFont.truetype(os.path.join(FONTS, "Poppins-Regular.ttf"), 25)
def center(text, font, y, fill):
    bb = d.textbbox((0, 0), text, font=font)
    d.text(((W-(bb[2]-bb[0]))/2, y), text, font=font, fill=fill)
center("MOTION", bebas, 440, (255, 255, 255, 255))
center("DESIGN", bebas, 560, (140, 240, 255, 255))
center("Typographie libre - OFL", mont, 720, (255, 255, 255, 235))
center("Bebas Neue - Montserrat - Poppins - Inter", small, 790, (255, 255, 255, 200))
center("720 x 1280 - PIL + fontTools", small, 1040, (255, 255, 255, 220))
path = os.path.join(OUT, "typo-glass-720x1280.png")
img.convert("RGB").save(path)
print("PNG:", path, img.size, os.path.getsize(path), "bytes")
