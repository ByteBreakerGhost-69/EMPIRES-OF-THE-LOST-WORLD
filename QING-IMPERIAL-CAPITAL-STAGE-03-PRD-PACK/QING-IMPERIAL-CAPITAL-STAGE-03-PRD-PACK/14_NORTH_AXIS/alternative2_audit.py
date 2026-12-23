#!/usr/bin/env python3
"""Audit of layout option 2 (ADR-008, PROPOSED): wall geometry, exact clearances after rotation, and unbroken paths, stairs and drains. The wall design itself is in final_audit.py.
Reads project data only; places no block. Usage: alternative2_audit.py [--out FOLDER]"""
import collections, csv, math, sys
from pathlib import Path
import north_axis_study as n, layout_options as lo
g = n.g; LAY = {r[0]: r for r in n.layout()}; ZC = n.zc_(n.layout()); XC = n.ax(ZC); B = n.main_hill(); at = lambda x, z: B.get((x, z), 0); HALL, GATE, QI = (n.box(LAY[k]) for k in ('Shouhuang Dian', 'Gerbang Shouhuang', 'Qiwang Lou'))
NOTCH = range(XC-n.LANE+3, XC+n.LANE-2); LANES = [(XC-n.LANE-2, XC-n.LANE+3), (XC+n.LANE-2, XC+n.LANE+3)]; COMP = (GATE[2]+GATE[3])//2+2; EDGE = {w: {x: n.north_edge(lo.MO[w], x, x+1) for x in range(XC-190, XC+191)} for w in (0, 6)}
THICK = {'utara': 3, 'selatan': 2}                                        # width at the top, the only part in sight; the steps and the slab lie under the hill (wall_revision.py)
def walls():
    out = []
    for name, z, back in (('utara', n.NORTH_FACE, 1), ('selatan', n.SOUTH_FACE-1, -1)):
        h = [at(x, z) for x in NOTCH]; t = THICK[name]; end = ZC-13 if back > 0 else ZC+13; free = abs(end-(z+back*t))
        sides = [at(x, k) for x in (NOTCH[0]-1, NOTCH[-1]+1) for k in (range(n.STAIR_N, n.NORTH_FACE) if back > 0 else range(n.SOUTH_FACE, n.HILL_N+95))]; out.append(dict(wall=name, face_z=z if back > 0 else z+1, length=len(h), height_max=max(h), height_ends=h[0], thickness=t, crest_to_platform=free, side_return_max=max(sides), slope_behind='1:2'))
    return out
def poly(c, w, d, turned):
    x, z = c[0]+.5, c[1]+.5; C, S = (26/math.sqrt(677), 1/math.sqrt(677)) if turned else (1, 0); return [(x+a*w/2*C+b*d/2*S, z-a*w/2*S+b*d/2*C) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
def edge_distance(p, q):
    """Exact shortest distance between two separate convex footprints."""
    def ps(a, b, c): vx, vz = c[0]-b[0], c[1]-b[1]; t = max(0, min(1, ((a[0]-b[0])*vx+(a[1]-b[1])*vz)/(vx*vx+vz*vz))); return math.hypot(a[0]-b[0]-t*vx, a[1]-b[1]-t*vz)
    return min(ps(a, m[i], m[(i+1) % 4]) for r, m in ((p, q), (q, p)) for a in r for i in range(4))
CEN = lambda b: ((b[0]+b[1]-1)//2, (b[2]+b[3]-1)//2)
def clearances():
    rows = []; D = n.box(LAY["Di'anmen"])
    for lab, a, b in (('Aula – gerbang Shouhuang', HALL, GATE), ("Di'anmen – aula Shouhuang", D, HALL), ('Gerbang Shouhuang – Qiwang Lou', GATE, QI)):
        size = lambda r: (r[1]-r[0], r[3]-r[2]); mk = lambda r, t: g.raster(CEN(r), *size(r)) if t else {z: (r[0], r[1]) for z in range(r[2], r[3])}
        for case, s, t in (('keduanya sejajar grid', 0, 0), ('keduanya mengikuti sumbu', 1, 1), ('hanya yang pertama diputar', 1, 0), ('hanya yang kedua diputar', 0, 1)): rows.append([lab, case, round(edge_distance(poly(CEN(a), *size(a), s), poly(CEN(b), *size(b), t)), 2), round(lo.gap(mk(a, s), mk(b, t)), 1)])
    return rows
def drains():
    """Open channels and covered crossings. The channel follows the foot of the walls and of the hill, passes under the stairs and leaves to the moat on both sides."""
    op, cov = set(), set()
    for x in NOTCH: op |= {(x, z) for z in range(n.NORTH_FACE-3, n.NORTH_FACE)} | {(x, z) for z in range(n.SOUTH_FACE, n.SOUTH_FACE+3)}
    side = {k for k in B if abs(k[0]-XC) > n.LANE+2}
    for x, z in side:
        for i in range(-3, 4):
            for j in range(-3, 4):
                k = (x+i, z+j)
                if k not in B and abs(k[0]-XC) > n.LANE+2: op.add(k)
    for a, b in LANES:
        for rng in (range(ZC-60, ZC), range(ZC, ZC+60)):
            near = [z for z in rng for x in (a-1, b) if (x, z) in op]; cov |= {(x, z) for x in range(a, b) for z in range(min(near), max(near)+1) if at(x, z) <= 3}
    for x0 in (min(x for x, _ in B)-3, max(x for x, _ in B)+1): cov |= {(x, z) for x in range(x0, x0+3) for z in range(ZC, EDGE[0][x]) if (x, z) not in op and (x, z) not in B and z > max(k for q, k in op if q == x)}
    allc = op | cov; out = [(x, z) for x, z in allc if (x, z+1) not in allc and z+1 >= EDGE[0].get(x, 1e9)]; D = {k: 1 for k in out}; q = collections.deque(out)
    while q:
        x, z = q.popleft()
        for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            k = (x+i, z+j)
            if k in allc and k not in D: D[k] = D[(x, z)]+1; q.append(k)
    pits = {k for k in B if any((k[0]+i, k[1]+j) not in B for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))}; todo = list(pits)
    while todo:
        x, z = todo.pop()
        for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            k = (x+i, z+j)
            if k in B and k not in pits and B[k] >= B[(x, z)]: pits.add(k); todo.append(k)
    return op, cov, len(allc)-len(D), max(D.values()), sum(1 for x, z in allc for b in (HALL, GATE, QI) if b[0] <= x < b[1] and b[2] <= z < b[3]), len(B)-len(pits)
def ground(op, moat=6):
    solid = lambda x, z: any(b[0] <= x < b[1] and b[2] <= z < b[3] for b in (GATE, QI)); return {(x, z) for x in range(XC-180, XC+181) for z in range(COMP, 2165) if z < EDGE[moat][x] and (x, z) not in B and not solid(x, z) and (x, z) not in op}
def fits(G, w): return {(x, z) for x, z in G if all((x+i, z+j) in G for i in range(w) for j in range(w))}
def spread(c, start, keep=lambda k: True):
    seen, q = {start}, [start]
    while q:
        x, z = q.pop()
        for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            k = (x+i, z+j)
            if k in c and k not in seen and keep(k): seen.add(k); q.append(k)
    return seen
def circulation():
    op, cov, broken, longest, hit, pits = drains(); G = ground(op); widest = {}
    for side in (-1, 1):
        for w in range(5, 14):
            c = fits(G, w); s = (GATE[0]+(GATE[1]-GATE[0]-w)//2, GATE[3])
            if s not in c or not any(z >= QI[3] and QI[0] <= x < QI[1] for x, z in spread(c, s, lambda k: (k[0]-s[0])*side >= -3)): break
            widest[side] = w
    five = fits(G, 5); street = ((QI[0]+QI[1])//2, QI[3]+4); vis = spread(five, street); feet = {}
    for i, (a, b) in enumerate(LANES): feet[('barat', 'timur')[i]+' laut'] = (a, n.STAIR_N-5) in vis; zs = max(z for x, z in B if a <= x < b)+1; feet[('barat', 'timur')[i]+' daya'] = any((a, z) in vis for z in range(zs, zs+5))
    south = {x: EDGE[6][x]-QI[3] for x in range(QI[0], QI[1])}; return dict(maintenance_west=widest.get(-1, 0), maintenance_east=widest.get(1, 0), stairs_reached=feet, side_gate=(GATE[0]-LANES[0][1], LANES[1][0]-GATE[1]), side_qiwang=(QI[0]-LANES[0][1], LANES[1][0]-QI[1]), drain_cells=len(op)+len(cov), drain_broken=broken, drain_longest=longest, drain_in_buildings=hit, water_pits=pits, south_least=min(south.values()), reserve=min(south.values())-3-21), op, cov
def svg_plan(F, c, op, cov):
    k = 3.3; X0, X1, ZA, ZB = XC-136, XC+136, 1962, 2172; px, py = 60, 74; t = []; X = lambda x: px+(x-X0)*k; Y = lambda z: py+(z-ZA)*k
    T = lambda x, y, v, z=12, c='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>'); R = lambda b, f, st='none', op=1, d='': t.append(f'<rect x="{X(b[0]):.1f}" y="{Y(b[2]):.1f}" width="{(b[1]-b[0])*k:.1f}" height="{(b[3]-b[2])*k:.1f}" fill="{f}" stroke="{st}" fill-opacity="{op}"' + (f' stroke-dasharray="{d}"' if d else '')+'/>')
    def runs(cells, f, op=1):
        by = collections.defaultdict(list)
        for x, z in cells: by[z].append(x)
        for z, xs in by.items():
            xs = sorted(x for x in xs if X0 <= x < X1); a = xs[0] if xs else 0
            for u, w in zip(xs, xs[1:]+[None]):
                if w != u+1: R((a, u+1, z, z+1.08), f, 'none', op); a = w
    R((X0, X1, ZA, ZB), '#f6f0e0', '#555'); G = ground(op); cc = fits(G, 9); s = (GATE[0]+(GATE[1]-GATE[0]-9)//2, GATE[3]); L = set()
    for x, z in spread(cc, s): L.update((x+i, z+j) for i in range(9) for j in range(9))
    runs({(x, z) for x, z in L if z < EDGE[6][x]-6}, '#e7dcf0'); runs({(x, z) for x in range(X0, X1) for z in range(EDGE[6][x]-6, EDGE[6][x])}, '#f3c9a5'); runs({(x, z) for x in range(X0, X1) for z in range(EDGE[6][x], EDGE[0][x])}, '#cfe2ec'); runs({(x, z) for x in range(X0, X1) for z in range(EDGE[0][x], ZB)}, '#8fbad0')
    for lv in range(1, 19, 2): runs({q for q, v in B.items() if v >= lv}, f'rgb({186-lv*5},{212-lv*5},{158-lv*5})')
    runs(op, '#2f7fb0'); runs(cov, '#8a8fb5'); R((XC-95, XC+96, ZC-2, ZC+3), '#efe3bd')
    for a, b in LANES: zz = [z for z in range(2000, 2130) if at((a+b)//2, z)]; R((a, b, min(zz), max(zz)+1), '#efe3bd', '#8a7435')
    R((NOTCH[0], NOTCH[-1]+1, n.NORTH_FACE, n.NORTH_FACE+THICK['utara']), '#4a4a4a'); R((NOTCH[0], NOTCH[-1]+1, n.SOUTH_FACE-THICK['selatan'], n.SOUTH_FACE), '#4a4a4a')
    for o, *_ in n.PEAKS: w = n.PAVILION[abs(o)]; R((*g.bounds(XC+o, w), *g.bounds(ZC, w)), '#d9a441', '#6b4a10'); T(X(XC+o+.5), Y(ZC)-w*k/2-5, n.NAMES[o].split()[0], 12, '#222', 'middle', True); T(X(XC+o+.5), Y(ZC)+6, f'+{at(XC+o, ZC)}', 11, '#222', 'middle')
    zw = (GATE[2]+GATE[3])//2; R((X0, GATE[0], zw-1, zw+2), '#b98a78'); R((GATE[1], X1, zw-1, zw+2), '#b98a78'); R((HALL[0], HALL[1], ZA, HALL[3]), '#a5442f', '#5c2117'); T(X((HALL[0]+HALL[1])/2), Y(1966), 'aula Shouhuang', 11, '#fff', 'middle', True)
    for b, lab in ((GATE, 'Gerbang Shouhuang'), (QI, 'Qiwang Lou')): R(b, '#a5442f', '#5c2117'); T(X((b[0]+b[1])/2), Y((b[2]+b[3])/2)+4, lab, 12, '#fff', 'middle', True)
    def dim(x, z0, z1, v): t.append(f'<line x1="{X(x):.1f}" y1="{Y(z0):.1f}" x2="{X(x):.1f}" y2="{Y(z1):.1f}" stroke="#b3261e" stroke-width="2"/>'); T(X(x)+6, Y((z0+z1)/2)+4, v, 12, '#b3261e', 'start', True)
    dim(GATE[1]+4, HALL[3], GATE[2], '24 halaman'); dim(GATE[1]-8, GATE[3], GATE[3]+9, '9'); m = EDGE[6][QI[0]+8]; dim(QI[0]+8, QI[3], m, '30 = saluran 3 + jalan 21 + cadangan 6'); y = Y(ZB)+22
    items = (('#4a4a4a', f'Dinding penahan: utara 7 blok, lebar puncak {THICK["utara"]}; selatan 5 blok, lebar puncak {THICK["selatan"]}'), ('#e7dcf0', 'Area yang bisa dilalui jalur selebar 9 blok, tersambung mengelilingi bukit'), ('#2f7fb0', 'Saluran terbuka, lebar 3'), ('#8a8fb5', 'Saluran tertutup di bawah tangga dan jalan'), ('#f3c9a5', 'Cadangan 6 blok: tidak boleh ada bangunan baru'), ('#cfe2ec', 'Moat bila melebar 6 blok'))
    for i, (f, v) in enumerate(items): x = px+(i % 2)*480; yy = y+(i//2)*20; t.append(f'<rect x="{x}" y="{yy-10}" width="22" height="12" fill="{f}" stroke="#777"/>'); T(x+30, yy, v)
    (F/'JINGSHAN-SITE-PLAN.svg').write_text(n.head(1018, int(y+58), 'Alternatif 2: Jingshan +18 dengan dua dinding penahan (PROPOSED)', 'Koordinat lokal, dalam blok. Utara di atas. Bukan izin bangun.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def main():
    W = walls(); [print('wall', w) for w in W]
    C = clearances(); [print('  ', r) for r in C]; c, op, cov = circulation(); [print('  ', k, v) for k, v in c.items()]; print('hill equals option 2:', B == lo.Plan(*lo.OPTIONS[2]).left, '| cut', sum(n.hill(18, 2, ZC).values())-sum(B.values()), 'of', sum(n.hill(18, 2, ZC).values()))
    if '--out' in sys.argv:
        F = Path(sys.argv[sys.argv.index('--out')+1])
        for f, hd, rw in (('RETAINING_WALLS.csv', list(W[0]), [list(w.values()) for w in W]), ('SHOUHUANG_EXACT_CLEARANCES.csv', ['pair', 'case', 'footprint_edges', 'empty_blocks'], C), ('ALTERNATIVE_2_CIRCULATION.csv', ['item', 'value'], [[k, v] for k, v in c.items()])):
            with open(F/f, 'w', encoding='utf-8-sig', newline='') as o: w = csv.writer(o); w.writerow(hd); w.writerows(rw)
        svg_plan(F, c, op, cov)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
