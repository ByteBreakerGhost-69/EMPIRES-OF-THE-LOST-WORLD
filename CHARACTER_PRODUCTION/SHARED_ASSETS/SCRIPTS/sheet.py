"""python sheet.py OUT.png HEIGHT IMG...  -- join renders on white; with one IMG and OUT == IMG it just flattens it."""
import sys
from PIL import Image
out, H = sys.argv[1], int(sys.argv[2]); ims = []
for p in sys.argv[3:]:
    i = Image.open(p).convert("RGBA"); w = Image.new("RGBA", i.size, "white"); w.alpha_composite(i); i = w.convert("RGB")
    ims.append(i.resize((round(i.width*H/i.height), H), Image.LANCZOS) if H else i)
s = Image.new("RGB", (sum(i.width for i in ims), max(i.height for i in ims)), "white"); x = 0
for i in ims: s.paste(i, (x, 0)); x += i.width
s.save(out)
