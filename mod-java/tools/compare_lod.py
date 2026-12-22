"""Compares the mod's drawing with GeckoLib's own drawing, picture by picture (phase lod). Writes lod/comparison.json and a sheet."""
import os, sys, json, glob
import numpy as np
from PIL import Image, ImageDraw
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "QA", "acceptance", "lod"); out = {}; rows = []
for a in sorted(glob.glob(D+"/*_geckolib.png")):
    A, B = (np.asarray(Image.open(p).convert("RGB")).astype(int) for p in (a, a.replace("_geckolib", "_mod"))); d = np.abs(A-B).max(2); h, w = d.shape; k = os.path.basename(a)[:-13]; dist = int(k.rsplit("_", 1)[1]); half = int(h*.62*5/dist/1.0*.62)+12
    box = (w//2-half, h//2-half, w//2+half, h//2+half); c = d[box[1]:box[3], box[0]:box[2]]
    out[k] = {"changed_pixels_percent_of_crop": round(float((c > 24).mean()*100), 3), "largest_difference": int(d.max()), "changed_pixels": int((d > 24).sum())}; rows.append((k, [Image.fromarray(x.astype("uint8")).crop(box).resize((300, 300), Image.NEAREST if dist > 5 else Image.LANCZOS) for x in (A, B)]))
json.dump(out, open(D+"/comparison.json", "w"), indent=1); s = Image.new("RGB", (6*300, -(-len(rows)//3)*314), "white"); dr = ImageDraw.Draw(s)
for n, (k, im) in enumerate(rows):
    x, y = n%3*600, n//3*314; s.paste(im[0], (x, y)); s.paste(im[1], (x+300, y)); dr.text((x+4, y+301), k+" blocks: GeckoLib | mod", fill="black")
s.save(D+"/comparison.jpg", quality=90); [print(k, v) for k, v in out.items()]
