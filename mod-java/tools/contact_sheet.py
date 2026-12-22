"""contact_sheet.py OUT CELLWxCELLH COLS IMG... : joins in-game screenshots (centre-cropped to the cell shape), file names below."""
import sys, os
from PIL import Image, ImageDraw
out, cell, cols, imgs = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4:]; w, h = map(int, cell.split("x"))
s = Image.new("RGB", (cols*w, -(-len(imgs)//cols)*(h+12)), "white"); d = ImageDraw.Draw(s)
for n, p in enumerate(imgs):
    i = Image.open(p).convert("RGBA"); b = Image.new("RGBA", i.size, "white"); b.alpha_composite(i); i = b.convert("RGB"); r = w/h; W, H = i.size; cw, ch = (W, W/r) if W/H < r else (H*r, H)
    s.paste(i.crop(((W-cw)/2, (H-ch)/2, (W+cw)/2, (H+ch)/2)).resize((w, h), Image.LANCZOS), (n%cols*w, n//cols*(h+12))); d.text((n%cols*w+2, n//cols*(h+12)+h), os.path.basename(p)[:-4], fill="black")
s.save(out)
