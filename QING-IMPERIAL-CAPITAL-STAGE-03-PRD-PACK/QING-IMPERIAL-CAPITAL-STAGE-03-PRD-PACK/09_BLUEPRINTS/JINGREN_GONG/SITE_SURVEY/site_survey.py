#!/usr/bin/env python3
"""Site survey of Jingren Gong at its candidate place, against the project data: neighbours, lanes, axis, canonical placements, water and small shifts.
Reads project data only and moves nothing. The terrain of a real world is measured by mod-java/tools/survey_site.py on a copy of that world.
Coordinates: blueprint x 0..78 east, z 0..94 south; world = blueprint + (23970, -2407). Usage: site_survey.py --out FOLDER"""
import collections, csv, json, math, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent; S3 = HERE.parents[2]; ROOT = HERE.parents[4]; sys.path[:0] = [str(HERE.parent), str(S3/'15_HYDROLOGY')]
import jg_site as js, jingren_outputs as o
r = js.r; W, D, WALL_Z, LANE_Z = 79, 95, 8, 3                  # work area; the compound wall starts at z 8, the lane at z 3, and z 0..2 belongs to the wall of the neighbour
LANE = 5                                                      # least width of a lane in the palace, FORBIDDEN-CITY-CONSTRUCTION-READINESS-REPORT part 3
GATE = range(34, 45); NAMES = {'承干门': 'Gerbang Chengqian', '承干宫': 'Aula Chengqian', '龙光门': 'Gerbang Longguang', '景和门': 'Gerbang Jinghe', '斋宫': 'Zhai Gong', '诚肃殿': 'Aula Chengsu (Zhai Gong)', '继德堂': 'Aula Jide (Yuqing Gong)', '毓庆宫': 'Yuqing Gong', '端凝殿': 'Aula Duanning', '乾清宫': 'Qianqing Gong', '交泰殿': 'Jiaotai Dian', '坤宁宫': 'Kunning Gong', '永和宫': 'Yonghe Gong', '延禧宫': 'Yanxi Gong', '日精门': 'Gerbang Rijing', '奉先殿': 'Fengxian Dian'}
@lru_cache(None)
def cells(i, s=4):
    """Blocks of one mapped outline in blueprint coordinates, after the accepted 2.2 degree transform."""
    q = r.outlines()[i]; u0, v0 = q['u0']-1, q['v0']-1; im = Image.new('1', (int((q['u1']-u0+2)*s), int((q['v1']-v0+2)*s))); ImageDraw.Draw(im).polygon([((a-u0)*s, (b-v0)*s) for a, b in q['poly']], fill=1); px = im.load(); out = set()
    for a in range(im.width):
        for b in range(im.height):
            if px[a, b]: (x, z), _ = r.block(u0+(a+.5)/s, v0+(b+.5)/s); out.add((x-o.LX, z-o.LZ))
    return frozenset(out)
@lru_cache(None)
def neighbours():
    """(name, cells) of every outline near the compound that is not part of it."""
    _, own = r.compound(); own = {tuple(map(tuple, q['poly'])) for q in own}
    return [(q['name'] or '', cells(i)) for i, q in enumerate(r.outlines()) if tuple(map(tuple, q['poly'])) not in own and q['name'] != '景仁门' and 560 < q['cu'] < 960 and 160 < q['cv'] < 600]
@lru_cache(None)
def occupied(): return frozenset().union(*[c for _, c in neighbours()])
def first(xs, d): return min(xs, default=None) if d > 0 else max(xs, default=None)
def lanes(dz=0, dx=0):
    """Least free width in blocks beside each side of the compound when the whole compound is moved by (dx, dz)."""
    O = occupied(); X, Z = range(dx, dx+W), range(dz+WALL_Z, dz+D); far = 60
    run = lambda x, z, a, b: next((n for n in range(far) if (x+a*n, z+b*n) in O), far)
    north = [run(x, dz+WALL_Z-1, 0, -1) for x in X]; south = [run(x, dz+D, 0, 1) for x in X]
    return dict(utara=min(north), selatan=min(south), selatan_gerbang=min(south[x] for x in GATE), barat=min(run(dx-1, z, -1, 0) for z in Z), timur=min(run(dx+W, z, 1, 0) for z in Z))
def shifts():
    """Every whole-block shift near the candidate: cells shared with neighbours and the narrowest lanes. For comparison only."""
    O = occupied(); out = []
    for dx in range(-4, 5):
        for dz in range(-3, 7): out.append(dict(dx=dx, dz=dz, body=sum((x, z) in O for x in range(dx, dx+W) for z in range(dz+WALL_Z, dz+D)), lane=sum((x, z) in O for x in range(dx, dx+W) for z in range(dz+LANE_Z, dz+WALL_Z)), **lanes(dz, dx)))
    return out
def near():
    """Neighbours within 40 blocks: distance to the compound and side."""
    out = []
    for n, c in neighbours():
        d, x, z = min((max(max(-x, x-78, 0), max(WALL_Z-z, z-94, 0)), x, z) for x, z in c)
        if d <= 40: side = 'utara' if z < WALL_Z else 'selatan' if z > 94 else 'barat' if x < 0 else 'timur'; out.append([d-1 if d else 0, side, n, NAMES.get(n, 'tanpa nama di peta'), min(a for a, _ in c), max(a for a, _ in c), min(b for _, b in c), max(b for _, b in c), sum(0 <= a < W and WALL_Z <= b < D for a, b in c), sum(0 <= a < W and LANE_Z <= b < WALL_Z for a, b in c)])
    return sorted(out, key=lambda q: (q[0], q[1], q[4]))
def rect(b): return b['x_min'], b['z_min'], b['x_max_exclusive'], b['z_max_exclusive']
def dist(a, b): return math.hypot(max(b[0]-a[2], a[0]-b[2], 0), max(b[1]-a[3], a[1]-b[3], 0))
def seg(p, a, b): dx, dz = b[0]-a[0], b[1]-a[1]; t = max(0, min(1, ((p[0]-a[0])*dx+(p[1]-a[1])*dz)/((dx*dx+dz*dz) or 1))); return math.hypot(p[0]-a[0]-t*dx, p[1]-a[1]-t*dz)
def canonical():
    """Distance from the work area to every canonical placement, road and waterway."""
    me = (o.WX, o.WZ, o.WX+W, o.WZ+D); s = json.loads((ROOT/'SITE_PLACEMENT_MASTER.json').read_text(encoding='utf-8')); i = json.loads((ROOT/'INFRASTRUCTURE_NETWORK_MASTER.json').read_text(encoding='utf-8')); out = []
    for k in ('fixed_placements', 'landmark_checks'):
        for p in s[k]:
            if p.get('bounds'): out.append([round(dist(me, rect(p['bounds']))), p.get('placement_id') or p.get('id'), 'tapak'])
    edge = [(me[0]+x, me[1]+z) for x in range(0, W, 6) for z in (0, 47, 94)]
    for k in ('roads_and_trails', 'waterways'):
        for p in i[k]:
            L = p.get('polyline')
            if L and len(L) > 1: L = [(q[0], q[-1]) if isinstance(q, list) else (q['x'], q['z']) for q in L]; out.append([round(min(seg(e, a, b) for e in edge for a, b in zip(L, L[1:]))-(p.get('clear_width') or p.get('width') or 0)/2), p['id'], 'jalan' if k[0] == 'r' else 'air'])
    v = (24000-150, -900-120, 24000+151, -900+121); out.append([round(dist(me, v)), 'qing:vault/imperial_treasure_vault', 'ruang bawah tanah lama'])
    return sorted(out)
def axis():
    """How the grid-aligned compound sits against the 2.2 degree axis."""
    q = next(q for q in r.outlines() if q['name'] == '景仁宫'); n = math.sqrt(677); u, v = q['cu']-600, q['cv']-775; x, z = 2378.5+u*26/n+v/n, 3033.5-u/n+v*26/n
    h = o.HALL_LOCAL; return dict(angle=round(math.degrees(math.atan2(1, 26)), 2), hall_from_axis=round(u), hall_true=(round(x, 2), round(z, 2)), hall_rounding=(round(x-(h[0]+.5), 2), round(z-(h[1]+.5), 2)), drift_over_depth=round((D-WALL_Z)/26, 1), drift_over_width=round(W/26, 1), roof_deviation=js.deviation())
def water():
    """Nearest planned open water, as a possible place for the rain of the courts. Straight distance; no drain has been drawn."""
    import water_network as w; p = (o.LX+39, o.LZ+94); out = [[round(min(seg(p, a, b) for a, b in zip(c['line'], c['line'][1:]))), k, c['name'], c['surface']] for k, c in w.CH.items()]
    moat = min((math.hypot(max(a-p[0], p[0]-b, 0), z-p[1]), z) for z, (a, b) in ((z, q) for z, q in w.n.MOAT.items())) if hasattr(w.n, 'MOAT') else None
    return sorted(out)[:3], moat
def grid():
    """Chunks and region files that a building at this place touches."""
    cx = range(o.WX >> 4, (o.WX+W-1 >> 4)+1); cz = range(o.WZ >> 4, (o.WZ+D-1 >> 4)+1); return dict(chunks=len(cx)*len(cz), chunk_x=(cx[0], cx[-1]), chunk_z=(cz[0], cz[-1]), regions=sorted({f'r.{a >> 5}.{b >> 5}.mca' for a in cx for b in cz}), batch_offset=((o.WX-o.TX) % 16, (o.WZ-o.TZ) % 16))
def walk():
    """Steps from the threshold of the gate to the streets around the compound, through free blocks only (outlines are roofs; walls of neighbours are not on the map)."""
    O = occupied(); start = (39, 95); seen = {start: 0}; q = collections.deque([start])
    while q:
        x, z = q.popleft()
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = x+a, z+b
            if p not in seen and -40 <= p[0] <= 118 and -10 <= p[1] <= 120 and p not in O and not (0 <= p[0] < W and WALL_Z <= p[1] < D): seen[p] = seen[x, z]+1; q.append(p)
    return {'lorong barat': seen.get((-4, 50)), 'lorong timur': seen.get((81, 50)), 'lorong utara': seen.get((39, 5)), 'depan gerbang': 0}
def overlay():
    """Cells for the in-game picture, seen only by the client: neighbours, the shared cells, the edge of the work area, the direction of the axis."""
    O = {p for p in occupied() if -55 <= p[0] < 134 and -55 <= p[1] < 150}; edge = {(x, z) for x in range(-1, W+1) for z in (LANE_Z-1, D) if (x, z) not in O} | {(x, z) for z in range(LANE_Z-1, D+1) for x in (-1, W) if (x, z) not in O}
    line = {(round(39+(z-48)/26), z) for z in range(-55, 150)}
    return dict(neighbour=sorted(p for p in O if all((p[0]+a, p[1]+b) in O for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))), rim=sorted(p for p in O if not all((p[0]+a, p[1]+b) in O for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))), shared=sorted(p for p in O if 0 <= p[0] < W and LANE_Z <= p[1] < D), edge=sorted(edge), axis=sorted(p for p in line if not (0 <= p[0] < W and LANE_Z <= p[1] < D) and p not in O))
def draw():
    """Site map in world blocks, north up. Yellow: the compound; grey: mapped roofs of the neighbours; red: cells both want."""
    k = 6; x0, x1, z0, z1 = -44, 124, -38, 134; X = lambda x: 70+(x-x0)*k; Z = lambda z: 110+(z-z0)*k; t = []; esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
    R = lambda a, b, c, d, f, s='none', w=1, o_=1: t.append(f'<rect x="{X(a):.1f}" y="{Z(b):.1f}" width="{(c-a)*k:.1f}" height="{(d-b)*k:.1f}" fill="{f}" stroke="{s}" stroke-width="{w}" fill-opacity="{o_}"/>')
    T = lambda x, y, s, z=13, c='#1d1d1d', an='start', b=0: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{an}"{" font-weight=%s700%s" % (chr(34), chr(34)) if b else ""}>{esc(s)}</text>')
    H = lambda x, y, s, z=13, c='#1d1d1d': t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="middle" font-weight="700" stroke="#fff" stroke-width="4" paint-order="stroke">{esc(s)}</text>')
    R(x0, z0, x1, z1, '#f4f1e8', '#8a8a8a')
    for g in range(-2440, -2270, 20): t.append(f'<path d="M{X(x0)} {Z(g-o.WZ)}H{X(x1)}" stroke="#ddd8c8"/>'); T(X(x0)-6, Z(g-o.WZ)+4, str(g), 11.5, '#5a5a5a', 'end')
    for g in range(23940, 24095, 20): t.append(f'<path d="M{X(g-o.WX)} {Z(z0)}V{Z(z1)}" stroke="#ddd8c8"/>'); T(X(g-o.WX), Z(z0)-7, str(g), 11.5, '#5a5a5a', 'middle')
    O = occupied(); shared = {p for p in O if 0 <= p[0] < W and LANE_Z <= p[1] < D}
    for z in range(z0, z1):
        x = x0
        while x < x1:
            if (x, z) in O:
                e = x
                while e < x1 and (e, z) in O: e += 1
                R(x, z, e, z+1, '#a9a49a'); x = e
            else: x += 1
    R(0, LANE_Z, W, WALL_Z, '#dbe7f3', '#0b57c9', 1); R(0, WALL_Z, W, D, '#fbeecb', '#b97a00', 3)
    for n, (a, b, c, d) in js.ROOFS.items(): R(a, b, c, d, '#e9b73a' if n != 'terrace' else '#fff', '#8a5a00')
    for x, z in shared: R(x, z, x+1, z+1, '#d02b20')
    t.append(f'<path d="M{X(39.5+(z0-48)/26):.1f} {Z(z0)}L{X(39.5+(z1-48)/26):.1f} {Z(z1)}" stroke="#a3239b" stroke-width="2" stroke-dasharray="9 6"/>')
    L = lanes(); dim = lambda a, b, c, d, s, lx, lz: (t.append(f'<path d="M{X(a):.1f} {Z(b):.1f}L{X(c):.1f} {Z(d):.1f}" stroke="#0b57c9" stroke-width="3"/>'), H(X(lx), Z(lz), s, 15, '#0b57c9'))
    dim(-8, 74.5, 0, 74.5, f"{L['barat']}", -4, 73.2); dim(79, 20.5, 85, 20.5, f"{L['timur']}", 82, 19.2); dim(78.5, 95, 78.5, 100, f"{L['selatan']}", 81.2, 98.6); dim(39.5, 95, 39.5, 101, f"{L['selatan_gerbang']}", 42.5, 99.4); dim(46.5, 4, 46.5, 8, f"{L['utara']}", 49, 7.4)
    H(X(39.5), Z(50), 'Aula utama', 16); H(X(39.5), Z(17.6), 'Aula belakang', 14); H(X(39.5), Z(92.6), 'Gerbang', 13); H(X(10), Z(74), 'Sayap', 13); H(X(69), Z(74), 'Sayap', 13); H(X(36), Z(-5), 'Gerbang Chengqian', 14, '#a3271f'); H(X(37), Z(-33), 'Aula Chengqian', 14, '#444'); H(X(43), Z(125), 'Zhai Gong: Aula Chengsu', 14, '#444'); H(X(107), Z(113), 'Yuqing Gong', 14, '#444'); H(X(-22), Z(11), 'Gerbang Jinghe', 13, '#444'); H(X(-21), Z(76), 'Gerbang Longguang', 13, '#444')
    p = X(x1)+34; T(70, 40, 'Peta lokasi Jingren Gong pada titik kandidat', 23, b=1); T(70, 66, 'Koordinat dunia; satu kotak = 20 blok; utara di atas. Letak ini masih calon, belum kanonis.', 14, '#5a5a5a')
    y = 128
    for f_, s_, h, l in (('#fbeecb', '#b97a00', 'Kompleks Jingren Gong', '79 x 87 blok, tembok sampai tembok'), ('#dbe7f3', '#0b57c9', 'Lorong utara', '79 x 5 blok, ikut di area kerja'), ('#a9a49a', 'none', 'Atap tetangga di peta', 'Keadaan masa kini; belum dibangun'), ('#d02b20', 'none', f'Dipakai bersama: {len(shared)} kotak', 'Ujung atap Gerbang Chengqian')): t.append(f'<rect x="{p}" y="{y-14}" width="26" height="19" fill="{f_}" stroke="{s_}" stroke-width="2"/>'); T(p+38, y, h, 14, b=1); T(p+38, y+18, l, 13, '#5a5a5a'); y += 50
    t.append(f'<path d="M{p} {y-4}h26" stroke="#a3239b" stroke-width="2.5" stroke-dasharray="9 6"/>'); T(p+38, y, 'Arah poros istana, 2,2 derajat', 14, b=1); T(p+38, y+18, 'Bangunan sejajar grid', 13, '#5a5a5a'); y += 50
    t.append(f'<path d="M{p} {y-4}h26" stroke="#0b57c9" stroke-width="3"/>'); T(p+38, y, 'Lebar bebas tersempit, blok', 14, b=1); T(p+38, y+18, 'Aturan proyek: lorong 5 atau lebih', 13, '#5a5a5a'); y += 62
    for a, b in (('Sudut barat laut area', f'({o.WX}, {o.WZ})'), ('Pusat aula utama', f'({o.HALL_WORLD[0]}, {o.HALL_WORLD[1]})'), ('Tengah gerbang', f'({o.WX+39}, {o.WZ+91})'), ('Sudut tenggara area', f'({o.WX+W-1}, {o.WZ+D-1})')): T(p, y, a, 13, '#5a5a5a'); T(p, y+19, b, 15, b=1); y += 46
    w, h = p+290, Z(z1)+30; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" font-family="Segoe UI, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(t)+'</svg>\n'
def write(P):
    P = Path(P); P.mkdir(parents=True, exist_ok=True)
    def table(f, h, rows):
        with open(P/f, 'w', encoding='utf-8-sig', newline='') as q: w = csv.writer(q, lineterminator='\n'); w.writerow(h); w.writerows(rows)
    table('NEIGHBOURS.csv', ['free_blocks_between', 'side', 'map_name', 'name', 'x0', 'x1', 'z0', 'z1', 'shared_with_compound', 'shared_with_north_lane'], near()); table('CANONICAL_DISTANCES.csv', ['blocks', 'id', 'kind'], [q for q in canonical() if q[0] < 5000])
    s = shifts(); table('SHIFT_COMPARISON.csv', list(s[0]), [list(q.values()) for q in s]); (P/'SITE-MAP.svg').write_text(draw(), encoding='utf-8', newline='\n'); (P/'site_overlay.json').write_text(json.dumps(overlay(), separators=(',', ':'))+'\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); write(sys.argv[sys.argv.index('--out')+1]); print('lorong', lanes()); print('poros', axis()); print('grid', grid()); print('jalan kaki', walk()); print('air', water()); print(*near()[:16], sep='\n'); print(*canonical()[:8], sep='\n')
    for q in shifts():
        if q['dx'] == 0: print(q)
