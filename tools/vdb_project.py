"""Project our EmberGen campfire export into side-view flame images (run inside Blender for its openvdb module):
  blender -b --factory-startup --python vdb_project.py -- <vdb_folder> <out.npz> [step=1]
For each frame: the 'flames' grid (EmberGen's emissive flame channel) is integrated along X and along Y, from both
sides, with light absorbed by the 'density' grid in front of it (4 views per frame). Z is up. Output arrays are
float16, shape (frames, views, Z, W), padded to a common W. Our own exports only; no .ember file is read."""
import sys, os, re, glob
import numpy as np
try:
    import openvdb as vdb
except ImportError:
    import pyopenvdb as vdb

a = sys.argv[sys.argv.index("--") + 1:]
src, out = a[0], a[1]
step = int(a[2]) if len(a) > 2 else 1
K_ABS = float(os.environ.get("K_ABS", "40"))      # density -> optical depth per voxel
TFLOOR = float(os.environ.get("TEMP_FLOOR", "2054.5"))
TMAX = float(os.environ.get("TEMP_MAX", "6500"))

files = sorted(glob.glob(os.path.join(src, "*.vdb")), key=lambda p: int(re.search(r"(\d+)\.vdb$", p).group(1)))[::step]
BOX = ((0, 0, 0), (167, 167, 319))                # covers every frame's active box (probe 2026-12-01)
shape = tuple(BOX[1][i] - BOX[0][i] + 1 for i in range(3))


def dense(g):
    arr = np.zeros(shape, np.float32)
    g.copyToArray(arr, ijk=BOX[0])
    return arr


def project(fl, de, axis, rev):
    if rev:
        fl = np.flip(fl, axis); de = np.flip(de, axis)
    tau = np.cumsum(de * K_ABS, axis=axis) - de * K_ABS * 0.5
    img = (fl * np.exp(-tau)).sum(axis=axis)       # (W, Z)
    return img.T[::-1]                             # Z up -> image rows top-down


views = []
for i, p in enumerate(files):
    grids, _ = vdb.readAll(p)
    gd = {g.name: g for g in grids}
    fl = dense(gd["flames"]); de = dense(gd["density"])
    if os.environ.get("USE_TEMP", "0") == "1":     # hot gas above EmberGen's colour floor, normalised (campfire floor 2054.5)
        te = dense(gd["temperature"]); fl = np.clip((te - TFLOOR) / (TMAX - TFLOOR), 0, 1)
    v = [project(fl, de, 0, False), project(fl, de, 0, True), project(fl, de, 1, False), project(fl, de, 1, True)]
    views.append(np.stack(v).astype(np.float16))
    print("PROJ", i, os.path.basename(p), float(fl.max()), float(v[0].max()), flush=True)
np.savez_compressed(out, views=np.stack(views), files=np.array([os.path.basename(p) for p in files]))
print("PROJDONE", len(files), out)
