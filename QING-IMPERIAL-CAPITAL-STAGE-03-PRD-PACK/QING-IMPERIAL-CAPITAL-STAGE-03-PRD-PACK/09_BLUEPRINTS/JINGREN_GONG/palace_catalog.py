"""Catalogue picture of the palace blocks: every model drawn with its real textures. Usage: palace_catalog.py --out FILE.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
import palace_blocks as pb, palace_textures as pt
def draw(name, T, s=4.2):
    """Dimetric view of the front (north) and west side, texel by texel."""
    m = pb.model(name); P = lambda x, y, z: ((-x+z)*s*.87, (-x-z)*s*.5*.98*-1*-1-y*s); P = lambda x, y, z: (((16-x)-(16-z))*s*.87, ((16-x)+(16-z))*s*.5-y*s); polys = []
    for e in m['elements']:
        (x0, y0, z0), (x1, y1, z1) = e['from'], e['to']
        for n, shade in (('up', 1.0), ('north', .82), ('west', .64)):
            f = e['faces'][n]; t = T[f['texture'][1:].replace('mc_', 'mc:')]; u0, v0, u1, v1 = f['uv']; a, b = dict(up=(x1-x0, z1-z0), north=(x1-x0, y1-y0), west=(z1-z0, y1-y0))[n]
            for i in range(round(a)):
                for j in range(round(b)):
                    c = t.getpixel((min(15, int(u0+(i+.5)*(u1-u0)/a)), min(15, int(v0+(j+.5)*(v1-v0)/b))))
                    if c[3] < 128: continue
                    q = [(x0+i+g, y1, z0+j+h) for g, h in ((0, 0), (1, 0), (1, 1), (0, 1))] if n == 'up' else [(x1-i-g, y1-j-h, z0) for g, h in ((0, 0), (1, 0), (1, 1), (0, 1))] if n == 'north' else [(x0, y1-j-h, z0+i+g) for g, h in ((0, 0), (1, 0), (1, 1), (0, 1))]
                    cx = [sum(v[k] for v in q)/4 for k in range(3)]; polys.append((-cx[0]+cx[1]-cx[2], [P(*v) for v in q], tuple(int(v*shade) for v in c[:3])))
    polys.sort(key=lambda p: p[0]); xs = [p[0] for q in polys for p in q[1]]; ys = [p[1] for q in polys for p in q[1]]; mx, my = min(xs), min(ys); im = Image.new('RGBA', (int(max(xs)-mx)+4, int(max(ys)-my)+4)); d = ImageDraw.Draw(im)
    for _, q, c in polys: d.polygon([(a-mx+1, b-my+1) for a, b in q], fill=c, outline=c)
    return im
def sheet(names, path, cols=9, w=176, h=196, title=''):
    T = pt.textures(); f = lambda z: ImageFont.truetype('msyh.ttc', z); im = Image.new('RGB', (cols*w+20, -(-len(names)//cols)*h+60), '#f4f1ea'); d = ImageDraw.Draw(im); d.text((18, 12), title, font=f(24), fill='#1d1d1d')
    for i, n in enumerate(names):
        q = draw(n, T); q.thumbnail((w-16, h-40)); x, y = 10+i % cols*w, 54+i//cols*h; im.paste(q, (x+(w-q.width)//2, y+h-38-q.height), q); t = pb.DEF[n]['id']; z = f(13)
        while d.textlength(t, font=z) > w-6: t = t[:-2].rstrip()+'…' if not t.endswith('…') else t[:-3]+'…'
        d.text((x+w//2, y+h-32), t, font=z, fill='#333', anchor='ma')
    im.save(path, optimize=True); return im.size
if __name__ == '__main__': print(sheet(list(pb.DEF), sys.argv[sys.argv.index('--out')+1], title=f'K-02  Keluarga blok istana: {len(pb.DEF)} blok bergaya Minecraft'))
