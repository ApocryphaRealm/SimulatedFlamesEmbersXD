"""Build the two flame textures Embers XD's 'Embers HD' flame cards read, from our simulated campfire.

  py -3 -I build_textures.py <proj.npz> <temp_proj.npz> <out_dir> [--texconv PATH] [--seed N]

Inputs are the side-view projections written by vdb_project.py (run inside Blender) from our own EmberGen campfire
export (C:/JangaFX/exports/campfire_logs_temp; exports are ours to use, the .ember preset never leaves the machine).

How Embers XD (Embers HD flames) draws a fire, read from its 3.3.0 meshes (2026-12-01):
  - crossed/bent BSTriShape cards, BSEffectShaderProperty, additive (SRC_ALPHA, ONE), Soft_Effect, view-angle falloff;
  - source texture textures/EmbersHD/mx_fireatlas06.dds: a 512x4096 greyscale strip of flame shapes, wrap addressing;
  - a BSEffectShaderPropertyFloatController scrolls V Offset 0 -> 1 linearly every 4-9 s, so the shapes rise through
    the cards (no frame grid, no flip controller);
  - Greyscale_To_PaletteColor/Alpha with textures/EmbersHD/gradients/mx_gradflame01.dds (512x128): the shader looks the
    colour up at (texture green, base colour red x vertex red) and the alpha at (texture alpha, base alpha x vertex
    alpha x falloff) - Community Shaders Effect.hlsl v1.8.4 lines 790-799. The cards' vertex red is 0..64 (rows 0-32).
So our strip replaces the shapes and our palette replaces the colours; the meshes stay Embers XD's own.
"""
import argparse, os, subprocess, tempfile
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("proj"); ap.add_argument("temp_proj"); ap.add_argument("out")
ap.add_argument("--texconv", default=r"D:\modlists\Njordlinger\tools\Skyking Toolkit\runtime\texconv.exe")
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--shapes", type=int, default=12)
ap.add_argument("--floor", type=float, default=0.14)
ap.add_argument("--gamma", type=float, default=1.25)
ap.add_argument("--target-mean", type=float, default=0.21)   # Embers' strip: alpha mean 55/255 inside its flames band
a = ap.parse_args()
rng = np.random.default_rng(a.seed)

fl = np.load(a.proj)["views"].astype(np.float32)        # (frames, 4 views, Z, W)
te = np.load(a.temp_proj)["views"].astype(np.float32)
fs, ts = np.percentile(fl, 99.5), np.percentile(te, 99.5)
grey_all = 1.0 - np.exp(-(0.45 * te / ts + 0.55 * fl / fs) * 1.6)
grey_all = np.clip((grey_all - a.floor) / (1 - a.floor), 0, 1) ** a.gamma    # drop the hot-gas haze, sharpen the tongues

W, H = 512, 4096
canvas = np.zeros((H, W), np.float32)
nfr = grey_all.shape[0]
pick = [(int(12 + i * (nfr - 24) / a.shapes), i % 4) for i in range(a.shapes)]
y = 0.0
pitch = H / a.shapes
for fr, view in pick:
    g = grey_all[fr, view]
    rows = np.where(g.max(1) > 0.03)[0]; cols = np.where(g.max(0) > 0.03)[0]
    g = g[rows.min():rows.max() + 1, cols.min():cols.max() + 1]
    if rng.random() < 0.5:
        g = g[:, ::-1]
    w = int(rng.uniform(240, 490))
    h = int(round(g.shape[0] * w / g.shape[1] * rng.uniform(1.0, 1.25)))   # a little taller than the sim, like flame tongues
    im = np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)).clip(0, 1)
    fade = np.ones(h, np.float32); k = max(8, h // 10)
    fade[:k] = np.linspace(0, 1, k); fade[-k:] = np.linspace(1, 0, k)
    im = im * fade[:, None]
    x0 = int(rng.uniform(4, W - w - 4))
    y0 = int(y + rng.uniform(-0.08, 0.08) * pitch)
    for r in range(h):                                     # wrap vertically: the strip tiles as it scrolls
        yy = (y0 + r) % H
        canvas[yy, x0:x0 + w] = np.maximum(canvas[yy, x0:x0 + w], im[r])
    y += pitch

band = canvas[canvas.max(1) > 0.03]
canvas = np.clip(canvas * (a.target_mean / max(band.mean(), 1e-6)), 0, 1)
strip = (canvas * 255 + 0.5).astype(np.uint8)
rgba = np.dstack([strip, strip, strip, strip])

# palette: colour (u = grey, v = vertex red) and alpha (u = texture alpha, v = combined alpha); our own curve
stops = np.array([[0.00, 60, 14, 4], [0.25, 170, 45, 8], [0.45, 235, 95, 20], [0.65, 252, 150, 40],
                  [0.82, 255, 205, 90], [1.00, 255, 240, 175]], np.float32)
u = np.linspace(0, 1, 512)
col = np.stack([np.interp(u, stops[:, 0], stops[:, c]) for c in (1, 2, 3)], 1)          # (512, 3)
v = np.linspace(0, 1, 128)[:, None]
mult = np.where(v < 0.25, 0.6 + 0.4 * v / 0.25, 1.0)                                    # dimmer at the cards' edges
white = np.clip((v - 0.25) / 0.75, 0, 1) * 0.25                                          # hotter rows lean pale yellow
pal_rgb = (col[None] * mult[..., None]) * (1 - white[..., None]) + np.array([255, 245, 200]) * white[..., None]
lo = 0.25 * (1 - v) + 0.02
ramp = np.clip((u[None] - lo) / (1 - lo), 0, 1)
ramp = ramp * ramp * (3 - 2 * ramp)
pal_a = np.clip(ramp * v * 1.35, 0, 1) * 255
pal = np.dstack([pal_rgb, pal_a]).clip(0, 255).astype(np.uint8)

os.makedirs(a.out, exist_ok=True)
prev = os.path.join(a.out, "preview"); os.makedirs(prev, exist_ok=True)
Image.fromarray(rgba).save(os.path.join(prev, "mx_fireatlas06.png"))
Image.fromarray(pal).save(os.path.join(prev, "mx_gradflame01.png"))

def dds(png, rel, fmt):
    d = os.path.join(a.out, os.path.dirname(rel)); os.makedirs(d, exist_ok=True)
    r = subprocess.run([a.texconv, "-nologo", "-y", "-f", fmt, "-m", "0", "-o", d, png], capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stdout + r.stderr)
    print("DDS", os.path.join(d, os.path.basename(rel)), fmt)

dds(os.path.join(prev, "mx_fireatlas06.png"), "textures/EmbersHD/mx_fireatlas06.dds", "BC7_UNORM")
dds(os.path.join(prev, "mx_gradflame01.png"), "textures/EmbersHD/gradients/mx_gradflame01.dds", "BC3_UNORM")
print("SHAPES", pick, "strip mean", round(float(canvas.mean()), 3))
