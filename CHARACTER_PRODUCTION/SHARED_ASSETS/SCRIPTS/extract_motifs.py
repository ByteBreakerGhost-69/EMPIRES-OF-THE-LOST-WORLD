"""Read motif patches from a reference sheet and snap them to a pixel-art palette.
Reads SOURCE_ASSETS only; never writes there.
Usage: python extract_motifs.py SHEET.jpeg SPEC.json OUT_DIR
SPEC: {"palette": {...}, "patches": {name: {"quad": [[x,y]*4 TL,TR,BR,BL in sheet pixels], "size": [w,h],
       "colors": [palette names], "mirror": null|"L"|"R", "blank": [[x0,x1]] texel columns to refill}}}
"""
import sys, json, os
import numpy as np
from PIL import Image

sheet, spec, out = sys.argv[1:4]
spec = json.load(open(spec, encoding="utf-8"))
im = np.asarray(Image.open(sheet).convert("RGB"), float)
pal = {k: np.array([int(v[i:i+2], 16) for i in (1, 3, 5)], float) for k, v in spec["palette"].items()}
os.makedirs(out, exist_ok=True)

def bil(x, y):
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    p = lambda a, b: im[np.clip(b, 0, im.shape[0]-1), np.clip(a, 0, im.shape[1]-1)]
    return (p(x0, y0)*(1-fx)+p(x0+1, y0)*fx)*(1-fy)+(p(x0, y0+1)*(1-fx)+p(x0+1, y0+1)*fx)*fy

for name, d in spec["patches"].items():
    w, h = d["size"]; q = np.array(d["quad"], float); n = 3
    u = (np.arange(w*n)+.5)/(w*n); v = (np.arange(h*n)+.5)/(h*n); U, V = np.meshgrid(u, v)
    P = (1-V)[..., None]*((1-U)[..., None]*q[0]+U[..., None]*q[1]) + V[..., None]*((1-U)[..., None]*q[3]+U[..., None]*q[2])
    s = bil(P[..., 0]-.5, P[..., 1]-.5).reshape(h, n, w, n, 3).mean((1, 3))
    # unsharp: the sheet is soft at this scale
    b = np.pad(s, ((1, 1), (1, 1), (0, 0)), "edge")
    blur = sum(b[1+i:h+1+i, 1+j:w+1+j] for i in (-1, 0, 1) for j in (-1, 0, 1))/9
    s = np.clip(s + d.get("sharp", .8)*(s-blur), 0, 255)
    C = np.array([pal[c] for c in d["colors"]])
    wt = np.array([.8, 1.0, .9])
    idx = (((s[:, :, None]-C)*wt)**2).sum(-1).argmin(-1)
    if d.get("mirror") == "L": idx[:, w-w//2:] = idx[:, :w//2][:, ::-1]
    if d.get("mirror") == "R": idx[:, :w//2] = idx[:, w-w//2:][:, ::-1]
    for a, b2 in d.get("blank", []): idx[:, a:b2] = 0
    # drop lone texels
    for y in range(1, h-1):
        for x in range(1, w-1):
            nb = [idx[y-1, x], idx[y+1, x], idx[y, x-1], idx[y, x+1]]
            if idx[y, x] not in nb: idx[y, x] = max(set(nb), key=nb.count)
    Image.fromarray(C[idx].astype("uint8")).save(f"{out}/{name}.png")
