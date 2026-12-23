#!/usr/bin/env python3
"""Checks of the proposed +18 Jingshan (ADR-008, PROPOSED): slope, soil, drainage, access and sightlines, with +24 and +46 for comparison.
Computed on a block height map only; nothing here was tested in Minecraft. Places no block. Usage: jingshan_checks.py [--out FOLDER]"""
import collections, csv, heapq, math, sys
from pathlib import Path
import north_axis_study as n
g = n.g; LAY = {r[0]: r for r in n.layout()}; LAND = LAY['Jingshan']; ZC = (LAND[2]+LAND[3]-1)//2; XC = n.ax(ZC); H0 = n.MAIN
RAW = n.hill(H0, 2, ZC); HILL = {h: n.carve(n.hill(h, s, ZC), ZC, XC) for _, h, s in n.OPTIONS}; B = HILL[H0]; at = lambda x, z, b=B: b.get((x, z), 0)
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1)); N8 = N4+((1, 1), (1, -1), (-1, 1), (-1, -1))
def slope():
    at = lambda x, z: RAW.get((x, z), 0); step = max(abs(v-at(x+a, z+c)) for (x, z), v in RAW.items() for a, c in N4); runs = []
    for d in (1, -1):
        z = ZC+d*13; last = z
        while at(XC, z) > 0:
            z += d
            if at(XC, z) < at(XC, z-d): runs.append(abs(z-last)); last = z
    peaks = {n.NAMES[o]: (XC+o, ZC, at(XC+o, ZC)) for o, *_ in n.PEAKS}; saddle = [min(at(x, ZC) for x in range(XC+a, XC+b)) for a, b in ((-95, -53), (-53, 0), (0, 53), (53, 95))]
    return step, collections.Counter(runs), peaks, saddle
def soil():
    """Infinite-slope factor of safety for a cohesionless fill: (1 - ru / cos^2 b) * tan(phi) / tan(b). phi and ru are textbook-style assumptions, not site data."""
    b = math.atan(1/2); return round(math.degrees(b), 1), {(phi, ru): round((1-ru/math.cos(b)**2)*math.tan(math.radians(phi))/math.tan(b), 2) for phi in (30, 35) for ru in (0, .2)}
def drainage():
    """Every hill block must have a way down to open ground without climbing; then the toe channel must fall to the moat."""
    seen, q = set(), collections.deque()
    for (x, z), v in B.items():
        if v == 1 and any(at(x+a, z+c) == 0 for a, c in N4): seen.add((x, z)); q.append((x, z))
    while q:
        x, z = q.popleft()
        for a, c in N4:
            k = (x+a, z+c)
            if k in B and k not in seen and B[k] >= B[(x, z)]: seen.add(k); q.append(k)
    x0, x1 = min(x for x, _ in B), max(x for x, _ in B); half = (x1-x0+1)/2+3; run = round(half+(LAND[3]-LAND[2])+3+(n.north_edge(n.MOAT, x0, x0+1)-LAND[3])); return len(B)-len(seen), run
SADDLE = n.LANE   # four stairs climb to the two saddles beside Wanchun Ting; a ridge path joins all five summits
LANES = [(XC-SADDLE-2, XC-SADDLE+3), (XC+SADDLE-2, XC+SADDLE+3)]           # 5 clear blocks wide
def stairs():
    steep = cut = long = 0; foot = 0
    for a, b in LANES:
        m = (a+b)//2
        for d in (1, -1):
            v = [at(m, ZC+d*k) for k in range(0, 60) if ZC+d*k >= n.NORTH_FACE]; foot = max(foot, at(m, n.NORTH_FACE-1)); steep = max(steep, max(p-q for p, q in zip(v, v[2:]))); long = max(long, v[0]); cut = max(cut, max(abs(at(x, ZC+d*k)-at(m, ZC+d*k)) for x in range(a, b) for k in range(0, 60)))
    r = [at(XC+i, ZC) for i in range(-95, 96)]; steep = max(steep, max(abs(p-q) for p, q in zip(r, r[2:]))); tops = [at(XC+o, ZC) for o, *_ in sorted(n.PEAKS)]; sad = slope()[3]; long = max(long, max(max(tops[i], tops[i+1])-sad[i] for i in range(4)))
    return steep, cut, long, foot
def block(x, z): return any(q[0] <= x < q[1] and q[2] <= z < q[3] for q in (n.box(LAY[k]) for k in ('Shouhuang Dian', 'Gerbang Shouhuang', 'Qiwang Lou')))
def walk(start, goal):
    """Shortest walk on the height map; the hill may be climbed only on the stairs, the ridge path and the flat tops, one block up or down at a time."""
    on = lambda x, z: at(x, z) == 0 or any(a <= x < b for a, b in LANES) or abs(z-ZC) <= 2 or any(abs(x-XC-o) <= t and abs(z-ZC) <= t for o, _, t in n.PEAKS); D = {start: 0}; q = [(0, start)]
    while q:
        d, (x, z) = heapq.heappop(q)
        if (x, z) == goal: return round(d)
        if d > D[(x, z)]: continue
        for a, c in N8:
            k = (x+a, z+c)
            if not (2100 <= k[0] < 2600 and 1885 <= k[1] < 2165) or block(*k) or not on(*k) or abs(at(*k)-at(x, z)) > 1: continue
            e = d+math.hypot(a, c)
            if e < D.get(k, 1e9): D[k] = e; heapq.heappush(q, (e, k))
CO = 26/math.sqrt(677); axis_z = lambda north: n.J[1]+.5-(north+10.5)*1.613*CO
BODY = {}                                                                 # name: (x0, x1, z0, z1, top above ground, source of the height)
def add(name, north, w, d, h, src): z = math.floor(axis_z(north)); BODY[name] = (*g.bounds(n.ax(z), w), *g.bounds(z, d), h, src)
for a in (('Shenwumen', 457.9, 183, 41, 50, 'resmi 31 m'), ('Kunning Gong', 285.5, 79, 39, 32, 'asumsi'), ('Qianqing Gong', 216.2, 83, 45, 32, 'resmi 20 m'), ('Baohe Dian', 22.8, 85, 45, 47, 'resmi 29,5 m'), ('Taihe Dian', -100.4, 107, 65, 56, 'resmi 35,05 m')): add(*a)
q = BODY['Shenwumen']; BODY['Shenwumen'] = (*g.bounds((q[0]+q[1])//2, 91), *q[2:]); BODY['Shenwumen, sayap'] = (q[0], q[1], q[2]+9, q[3]-9, 16, 'asumsi, setinggi tembok')   # the tall middle part is at most 57 m wide in the measured outline
for k, h, src in (('Menara Lonceng', 77, 'modern 47,9 m'), ('Menara Genderang', 75, 'modern 46,7 m'), ("Di'anmen", 24, 'asumsi'), ('Shouhuang Dian', 35, 'asumsi'), ('Gerbang Shouhuang', 20, 'asumsi'), ('Qiwang Lou', 24, 'asumsi')): BODY[k] = (*n.box(LAY[k]), h, src)
IN = g.raster(n.J, n.W-18, n.L-18); inside = lambda R, x, z: z in R and R[z][0] <= x < R[z][1]
def top(x, z, b, skip):
    v = b.get((x, z), 0)
    for k, r in BODY.items():
        if k not in skip and r[0] <= x < r[1] and r[2] <= z < r[3]: v = max(v, r[4])
    if inside(n.PALACE, x, z) and not inside(IN, x, z): v = max(v, 16)      # palace wall, 10 m at 1.6
    if n.IC-2 <= z <= n.IC+2 and 1325 <= x < 3271 and not 2304 <= x < 2365: v = max(v, 10)   # Imperial City wall, assumed height
    return v
def sees(a, c, b, skip=()):
    """Straight line between two points (x, z, height above ground), stopped by terrain, walls and buildings."""
    L = math.dist(a[:2], c[:2]); k = int(L*2)
    for i in range(3, k-2):
        t = i/k; x, z, h = (p+(q-p)*t for p, q in zip(a, c))
        if top(math.floor(x), math.floor(z), b, skip) > h: return False
    return True
def sight():
    rows = []
    for _, h, _ in n.OPTIONS:
        b = HILL[h]
        for name, r in BODY.items():
            if 'sayap' in name: continue
            z = (r[2]+r[3]-1)//2; eye = (XC+.5, ZC+.5+(13 if z > ZC else -13), h+1.62); L = math.dist(eye[:2], (r[0]+(r[1]-r[0])/2, z)); rows.append(['dari puncak', h, name, round(L), 'ya' if sees(eye, ((r[0]+r[1])/2, z+.5, r[4]), b, (name, name+', sayap')) else 'tidak', '-', 'ya' if L <= 512 else 'tidak'])
        for o in (53, 95):
            for name in ('Kunning Gong', 'Baohe Dian', 'Taihe Dian', 'Menara Genderang'):
                r = BODY[name]; z = (r[2]+r[3]-1)//2; eye = (XC+o+.5+(12 if o == 53 else 0), ZC+.5+((12 if o == 53 else 10) if z > ZC else -(12 if o == 53 else 10)), at(XC+o, ZC, b)+1.62); L = math.dist(eye[:2], ((r[0]+r[1])/2, z)); rows.append([f'dari puncak {n.NAMES[o].split()[0]}', h, name, round(L), 'ya' if sees(eye, ((r[0]+r[1])/2, z+.5, r[4]), b, (name, name+', sayap')) else 'tidak', '-', 'ya' if L <= 512 else 'tidak'])
        for name, x, z, e in (('Halaman dalam istana, di poros', n.ax(2560), 2560, 0), ('Halaman dalam istana, 300 blok ke timur', n.ax(2560)+300, 2560, 0), ('Tepi moat utara, di poros', n.ax(2135), 2135, 0), ('Jalan di kaki selatan, 150 blok ke timur', XC+150, 2135, 0), ("Halaman depan Di'anmen", n.ax(1840), 1840, 0), ('Jalan lingkar, 300 blok ke timur', n.ax(1792)+300, 1792, 0), ('Alun-alun antara kedua menara', n.ax(1628), 1628, 0), ('Lantai atas Menara Genderang (+45)', n.ax(1726), 1727, 45), ('Tepi danau barat', 1955, 2057, 0)):
            E = (x+.5, z+.5, e+1.62); L = math.dist(E[:2], (XC+.5, ZC+.5)); near = ZC+.5+(14 if z > ZC+14 else -13 if z < ZC-14 else 0); rows.append(['menuju puncak', h, name, round(L), 'ya' if sees(E, (XC+.5, near, h+.9), b) else 'tidak', 'ya' if sees(E, (XC+.5, ZC+.5, h+27), b) else 'tidak', 'ya' if L <= 512 else 'tidak'])
    return rows
def svg_compare(F):
    t = []; T = lambda x, y, v, z=12, c='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>'); px = 60
    for i, (_, h, s) in enumerate(n.OPTIONS):
        b = HILL[h]; y0 = 210+i*180; X = lambda x: px+(x-(XC-250)); T(px, y0-122, ('Puncak +18 (usulan)', 'Puncak +24, pembanding', 'Puncak +46, pembanding')[i], 13, '#222', 'start', True); t.append(f'<rect x="{px}" y="{y0}" width="500" height="10" fill="#cbb78d"/>')
        pts = [(x, max(at(x, z, b) for z in (ZC, ZC-1))) for x in range(XC-250, XC+251)]; t.append('<polygon points="'+f'{X(XC-250)},{y0} '+' '.join(f'{X(x)},{y0-v}' for x, v in pts)+f' {X(XC+250)},{y0}" fill="#86ad6b" stroke="#3f6a2c" stroke-width=".8"/>')
        for o, f, _ in n.PEAKS:
            v = at(XC+o, ZC, b); w, k = n.PAVILION[abs(o)], 27 if o == 0 else 20; t.append(f'<polygon points="{X(XC+o)-w/2:.1f},{y0-v} {X(XC+o)-w/2:.1f},{y0-v-k*.6:.1f} {X(XC+o)-w/2-2:.1f},{y0-v-k*.6:.1f} {X(XC+o):.1f},{y0-v-k} {X(XC+o)+w/2+2:.1f},{y0-v-k*.6:.1f} {X(XC+o)+w/2:.1f},{y0-v-k*.6:.1f} {X(XC+o)+w/2:.1f},{y0-v}" fill="#d9a441" stroke="#6b4a10" stroke-width=".8"/>'); T(X(XC+o), y0+24, f'+{v}', 11, '#555', 'middle')
        sx = 620; sz = lambda z: y0-60+(z-ZC)*.5; sxx = lambda x: sx+(x-(XC-250))*.72; R = lambda q, c, st='none', op=1: t.append(f'<rect x="{sxx(q[0]):.1f}" y="{sz(q[2]):.1f}" width="{(q[1]-q[0])*.72:.1f}" height="{(q[3]-q[2])*.5:.1f}" fill="{c}" stroke="{st}" fill-opacity="{op}"/>'); R((XC-250, XC+250, n.MOAT_N, n.MOAT_N+14), '#a9cbdc')
        for z in range(min(z for _, z in b), max(z for _, z in b)+1, 2):
            xs = sorted(x for x, zz in b if zz == z); a = xs[0]
            for u, w in zip(xs, xs[1:]+[None]):
                if w != u+1: R((a, u+1, z, z+2), '#86ad6b'); a = w
        [R(n.box(LAY[k]), '#a5442f', '#5c2117', .75) for k in ('Shouhuang Dian', 'Gerbang Shouhuang', 'Qiwang Lou')]
        if i == 0: T(sx, y0+20, 'Tapak dari atas, skala lebih kecil', 12, '#555'); T(sxx(XC), sz(1927)-5, 'Shouhuang Dian', 10, '#5c2117', 'middle'); T(sxx(XC-245), sz(n.MOAT_N)+7, 'moat', 9, '#2c6480')
    T(px, 622, 'Kiri: tampak dari selatan, barat di kiri; skala tegak dan mendatar sama. Angka di bawah puncak: tinggi di atas tanah Y 64.', 12, '#555'); T(px, 639, 'Dari barat ke timur: Fulan, Jifang, Wanchun, Guanmiao, Zhoushang. Ukuran paviliun dari peta modern × 1,6. Jaraknya dirapatkan; tinggi puncak samping adalah asumsi.', 12, '#555')
    (F/'JINGSHAN-HEIGHT-COMPARISON.svg').write_text(n.head(1040, 658, 'Perbandingan Jingshan +18, +24, dan +46 (PROPOSED)', 'Letak Alternatif 2. Kaki bukit dipotong dinding penahan; pada +24 dan +46 dindingnya melewati batas 8 blok. Bukan izin bangun.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def main():
    s = slope(); print('slope: largest step between neighbours', s[0], '| blocks outward per block up', dict(s[1]), '| peaks', s[2], '| saddles', s[3]); print('soil: slope angle and factor of safety {(phi, ru): F}', soil()); sinks, run = drainage(); print('drainage: blocks without a way down', sinks, '| longest toe channel', run, 'blocks, fall Y 64 to 62 = 1 :', run//2)
    st = stairs(); print('stairs: largest climb over 2 blocks', st[0], '| largest side cut across the 5-wide lane', st[1], '| highest single flight', st[2], '| full-block steps at the trimmed foot', st[3]); print("walk to Wanchun Ting from Di'anmen", walk((n.ax(1892), 1892), (XC, ZC)), '| from the moat edge at Shenwumen', walk((n.ax(2150), 2150), (XC, ZC)), '| Fulan to Zhoushang on the ridge', walk((XC-95, ZC), (XC+95, ZC)), 'blocks')
    T_ = BODY['Taihe Dian']; print('lowest centre summit that sees Taihe Dian over Shenwumen: +', next((h for h in range(18, 90) if sees((XC+.5, ZC+13.5, h+1.62), ((T_[0]+T_[1])/2, (T_[2]+T_[3])/2, 56), {}, ('Taihe Dian',))), None))
    rows = sight()
    for r in rows: print('  ', r)
    checks = [['lereng', 'beda tinggi terbesar antarblok', s[0], 1, 'ya' if s[0] <= 1 else 'TIDAK'], ['drainase', 'blok tanpa jalan turun', sinks, 0, 'ya' if sinks == 0 else 'TIDAK'], ['drainase', 'panjang saluran terpanjang', run, '-', '-'], ['akses', 'tanjakan terbesar per 2 blok', st[0], 1, 'ya' if st[0] <= 1 else 'TIDAK'], ['akses', 'galian samping terbesar di tangga', st[1], 2, 'ya' if st[1] <= 2 else 'TIDAK'], ['akses', 'ruas tangga tertinggi', st[2], 9, 'ya' if st[2] <= 9 else 'TIDAK'], ['akses', 'anak tangga balok penuh di kaki tangga utara', st[3], 3, 'ya' if st[3] <= 3 else 'TIDAK']]+[['tanah', f'faktor keamanan, sudut geser {a}, tekanan air {b}', v, '1.3 (asumsi)', 'ya' if v >= 1.3 else 'TIDAK'] for (a, b), v in soil()[1].items()]
    if '--out' in sys.argv:
        F = Path(sys.argv[sys.argv.index('--out')+1])
        for f, hd, rw in (('JINGSHAN_SIGHTLINES.csv', ['direction', 'height', 'place', 'distance', 'visible_building_or_summit_ground', 'visible_pavilion_roof', 'within_32_chunks'], rows), ('JINGSHAN_CHECKS.csv', ['group', 'check', 'value', 'limit', 'ok'], checks)):
            with open(F/f, 'w', encoding='utf-8-sig', newline='') as o: w = csv.writer(o); w.writerow(hd); w.writerows(rw)
        svg_compare(F)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
