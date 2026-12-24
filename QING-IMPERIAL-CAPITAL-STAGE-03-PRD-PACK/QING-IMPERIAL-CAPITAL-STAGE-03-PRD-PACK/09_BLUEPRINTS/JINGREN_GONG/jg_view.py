"""Pictures of the voxel model: isometric views (PNG) and orthographic elevations, sections and plans (SVG)."""
import json
from pathlib import Path
from PIL import Image, ImageDraw
from jg_blocks import *
HERE = Path(__file__).resolve().parent; FACTS = json.loads((HERE/'BLOCK_FACTS.json').read_text(encoding='utf-8'))
CUSTOM = dict(tile=(214, 158, 38), tile_stairs=(222, 166, 44), tile_slab=(214, 158, 38), eave=(188, 130, 26), ridge=(178, 118, 22), ridge_end=(150, 104, 30), slope_ridge=(186, 126, 26), hip_ridge=(168, 116, 28)); _c = {}
_t = {}
def face_colour(mat, face='north'):
    """Average colour of the texture that a palace box shows."""
    if not _t:
        import palace_textures as pt
        for k, im in pt.textures().items(): px = [p for p in im.get_flattened_data() if p[3] > 128]; _t[k] = tuple(round(sum(p[i] for p in px)/len(px)) for i in range(3))
    return _t[pb.faces(mat)[face][0]]
def box_colours(s):
    q = palace(s); return [face_colour(b[6]) for b in pb.look(s.partition('[')[0][8:], split(s)[1])[1]] if q and not q['full'] else None
def colour(s):
    n = s.partition('[')[0]
    if palace(s):
        if n not in _c: _c[n] = face_colour(palace(s)['boxes'][0][6])
        return _c[n]
    if n not in _c: _c[n] = CUSTOM[n.split('yellow_glazed_')[1]] if n.startswith('empires') else tuple(FACTS['blocks'][n]['colour'] or (255, 255, 255))
    return _c[n]
sh = lambda c, k: tuple(max(0, min(255, round(v*k))) for v in c)
def iso(cells, path, s=9, size=None, keep=lambda x, y, z: True, bg='#eef1ee', flip=False):
    """Dimetric view from the south-east (or south-west with flip). cells: {(x, y, z): state}."""
    C = {p: v for p, v in cells.items() if keep(*p) and not v.endswith(':air')}; full = {p for p, v in C.items() if solid(v)}; X = 79
    if flip: C = {(X-1-x, y, z): v for (x, y, z), v in C.items()}; full = {(X-1-x, y, z) for x, y, z in full}
    P = lambda x, y, z: ((x-z)*s, (x+z)*s/2-y*s*1.12); pts = [P(x+i, y+j, z+k) for x, y, z in C for i, j, k in ((0, 0, 1), (1, 0, 0), (1, 0, 1), (0, 1, 0))]; mx, my = min(p[0] for p in pts)-12, min(p[1] for p in pts)-12
    im = Image.new('RGB', (int(max(p[0] for p in pts)-mx+12), int(max(p[1] for p in pts)-my+12)), bg); d = ImageDraw.Draw(im)
    for x, y, z in sorted(C, key=lambda p: (p[0]+p[1]+p[2], p[1])):
        v = C[x, y, z]; t, r, l = (x, y+1, z) in full, (x+1, y, z) in full, (x, y, z+1) in full
        if t and r and l: continue
        bc = box_colours(v); B = boxes(v); tone = .97+.06*((x*7+y*13+z*5) % 5)/4; view = lambda b: ((16-b[3] if flip else b[0])+b[2]+b[1], b[1])
        for a, c in sorted(zip(B, bc or [colour(v)]*len(B)), key=lambda e: view(e[0])):
            c = sh(c, tone); x0, y0, z0, x1, y1, z1 = a
            if flip: x0, x1 = 16-x1, 16-x0
            q = lambda i, j, k: tuple(e-o for e, o in zip(P(x+i/16, y+j/16, z+k/16), (mx, my)))
            if not (l and z1 == 16): d.polygon([q(x0, y0, z1), q(x1, y0, z1), q(x1, y1, z1), q(x0, y1, z1)], fill=sh(c, .84))
            if not (r and x1 == 16): d.polygon([q(x1, y0, z0), q(x1, y0, z1), q(x1, y1, z1), q(x1, y1, z0)], fill=sh(c, .66))
            if '_trapdoor[' in v and x1-x0+z1-z0 < 20 and split(v)[1]['open'] == 'true' and any('glass' in cells.get(((X-1-x if flip else x)+i, y, z+k), '') for i, k in ((-1, 0), (1, 0), (0, -1), (0, 1))):   # paper seen through the lattice opening
                if x1-x0 > z1-z0: d.polygon([q(5, 5, z1), q(11, 5, z1), q(11, 11, z1), q(5, 11, z1)], fill=(232, 228, 212))
                else: d.polygon([q(x1, 5, 5), q(x1, 5, 11), q(x1, 11, 11), q(x1, 11, 5)], fill=(196, 192, 178))
            if not (t and y1 == 16): d.polygon([q(x0, y1, z0), q(x1, y1, z0), q(x1, y1, z1), q(x0, y1, z1)], fill=sh(c, 1.08))
    im = im.convert('P', palette=Image.ADAPTIVE, colors=128) if path else im; im.save(path, optimize=True); return im.size
