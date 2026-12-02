"""Side-by-side of Embers XD's flame strip/palette and ours, shaded the way the game does (palette colour at the cards'
vertex-red row, palette alpha, additive).  py -3 -I preview_compare.py <embers_strip.png> <embers_palette.png> <preview_dir>
The Embers PNGs are local decodes of the installed DDS files for comparison only; they are never shipped."""
import sys
import numpy as np
from PIL import Image, ImageDraw

es, ep, P = sys.argv[1:4]


def load(p):
    return np.asarray(Image.open(p).convert("RGBA")).astype(np.float32) / 255


E_s, E_p = load(es), load(ep)
O_s, O_p = load(P + "/mx_fireatlas06.png"), load(P + "/mx_gradflame01.png")


def shade(s, p, vr=0.2, va=0.8):
    ui = (s[..., 1] * 511).astype(int); ua = (s[..., 3] * 511).astype(int)
    rgb = p[int(vr * 127)][ui][..., :3]; a = p[int(va * 127)][ua][..., 3]
    return np.clip(np.array([0.03, 0.03, 0.04]) + rgb * a[..., None] * 1.6, 0, 1)   # base colour scale 1.6


def col(img, w=170):
    im = Image.fromarray((img * 255).astype(np.uint8)); return im.resize((w, int(im.height * w / im.width)))


cols = [col(np.dstack([E_s[..., 1]] * 3)), col(shade(E_s, E_p)), col(np.dstack([O_s[..., 1]] * 3)), col(shade(O_s, O_p))]
sheet = Image.new("RGB", (sum(c.width for c in cols) + 30, cols[0].height + 20), (60, 0, 60))
d = ImageDraw.Draw(sheet); x = 0
for c, t in zip(cols, ["Embers strip", "Embers shaded", "ours strip", "ours shaded"]):
    sheet.paste(c, (x, 20)); d.text((x + 4, 4), t, fill=(255, 255, 255)); x += c.width + 10
sheet.save(P + "/before_after_strip.png")
pp = Image.new("RGB", (512, 300), (0, 0, 0))
for i, (p, t) in enumerate([(E_p, "Embers"), (O_p, "ours")]):
    pp.paste(Image.fromarray((p[..., :3] * 255).astype(np.uint8)), (0, i * 150 + 20))
    ImageDraw.Draw(pp).text((4, i * 150 + 4), t + " palette colour (rows 0-127)", fill=(255, 255, 255))
pp.save(P + "/before_after_palette.png")
print("PREVIEW", P)
