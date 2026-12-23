#!/usr/bin/env python3
"""ADR-002 audit (PROPOSED): is candidate C fit to be the final Forbidden City site? Uses only the ADR-012 grid rules (anchor = block, centre + 0.5).
Reads canonical and project data, never writes it; places no block. Usage: site_selection_audit.py [--out FOLDER]"""
import csv, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent/'12_GRID_QUANTIZATION'))
import palace_quantization_simulation as p, grid_quantization as g
o, s, c, e, SITES = p.o, p.s, p.c, p.e, p.SITES; W, L, CO, SI = 1201, 1551, p.CO, p.SI; C = (2378, 3033); N_WALL, S_WALL, VAULT = 1400, 5483, SITES['imperial_treasure_vault']; WU = (305, 177); DV = L/2+p.m.WUMEN[1]-1550
NAME = {'imperial_treasure_vault': 'Imperial Vault', 'great_imperial_history_hall': 'History Hall', 'district_garden': 'Taman Timur', 'district_military': 'Militer', 'district_admin': 'Administrasi', 'district_market': 'Pasar', 'district_west_residential': 'Permukiman Barat', 'district_east_residential': 'Permukiman Timur'}
STREET, SIDE = 25, 4                                                                # clear width (odd, ADR-012) and drain or verge on each side
RING = [(560, 3465), (1285, 3465), (1285, 1792), (3311, 1792), (3311, 3465), (4440, 3465)]
IC = [(a, b) for a, b in zip(c.IMPERIAL, c.IMPERIAL[1:]+c.IMPERIAL[:1])]
def poly(J, w, l, dv=0): x, z = J[0]+.5+dv*SI, J[1]+.5+dv*CO; return [(x+a*w/2*CO+b*l/2*SI, z-a*w/2*SI+b*l/2*CO) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
def quick(J, stop=32):
    """Clear distance of moat and Wumen to every retained site (continuous geometry; used only to search)."""
    d = 1e9
    for q in (poly(J, W+200, L+200), poly(J, *WU, DV)):
        x0, x1, z0, z1 = e.box(q)
        for r in SITES.values():
            if max(r[0]-x1, x0-r[1], r[2]-z1, z0-r[3]) < 60: d = min(d, c.dist(q, c.corners(r)))
        if d < stop: return d
    return d
class Site:
    def __init__(q, J, body='GRID', north_gate=False):
        q.J, q.body = J, body; R = lambda w, l: g.raster(J, w, l); q.palace, q.berm, q.moat = R(W, L), R(W+40, L+40), R(W+200, L+200); z = g.block_of(J[1]+.5+DV*CO); q.wa = (g.axis_column(J, z), z); q.wumen = g.raster(q.wa, *WU); q.wumen_s = max(q.wumen)+1; q.gates, q.rasters = {}, {}
        z = 3980-32-63 if north_gate else max(4253, q.wumen_s+32)
        for n in ('Duanmen', "Tian'anmen"):
            if n == "Tian'anmen": z = 4253 if north_gate else 4416
            A = (g.axis_column(J, z+31), z+31); ex = 0
            if body == 'AXIS':
                while min(g.raster((A[0], A[1]+ex), 189, 63)) < z: ex += 1
            A = (g.axis_column(J, A[1]+ex), A[1]+ex); q.gates[n] = A; q.rasters[n] = g.raster(A, 189, 63) if body == 'AXIS' else {k: g.bounds(A[0], 189) for k in range(*g.bounds(A[1], 63))}
        for n, (w, d, z0) in {'Daqingmen': (61, 21, 5172), 'Zhengyangmen': (177, 37, 5483), 'Yongdingmen': (101, 31, 7250)}.items(): lo, hi = g.bounds_from_edge(z0, d); a = g.anchor_of(lo, hi); q.gates[n] = (g.axis_column(J, a), a); q.rasters[n] = {k: g.bounds(q.gates[n][0], w) for k in range(lo, hi)}
    def layers(q): return {'Moat': q.moat, 'Wumen': q.wumen, **q.rasters}
bb = lambda R: (min(a for a, _ in R.values()), max(b for _, b in R.values()), min(R), max(R)+1)
def between(A, B):                                                                  # clear blocks between two rasters
    d = 1e9; za = [z for z in A]; zb = sorted(B)
    if min(A) > max(B): A, B = B, A
    ra = [z for z in sorted(A)[-260:]]; rb = sorted(B)[:260]
    for z in ra:
        a0, a1 = A[z]
        for y in rb:
            dz = max(0, y-z-1)
            if dz >= d: break
            b0, b1 = B[y]; d = min(d, math.hypot(max(0, b0-a1, a0-b1), dz))
    return d
def verify():
    q = Site(C); w = g.to_world(*C); print('== candidate C under ADR-012'); print(f'  anchor block local {C} world {w}; geometric point local ({C[0]+.5}, {C[1]+.5}) world ({w[0]+.5}, {w[1]+.5}); back to local {g.to_local(*w)}')
    print('  axis: north end is', 'west' if q.palace[min(q.palace)+800] and g.axis_column(C, 2259) < C[0] else 'EAST', 'of the centre; column at Z 2259', g.axis_column(C, 2259), 'and Z 3808', g.axis_column(C, 3808)); rows = []
    for n, R, size in (('Footprint, muka luar tembok', q.palace, (W, L)), ('Tepi luar jalur tanah', q.berm, (W+40, L+40)), ('Tepi luar moat', q.moat, (W+200, L+200)), ('Wumen, badan (ukuran kerja)', q.wumen, WU)):
        b = bb(R); rows.append([n, f'{size[0]} x {size[1]}', p.count(R), *b, b[0]+21500, b[1]+21500, b[2]-5000, b[3]-5000]); print('  ', rows[-1])
    for n, A in q.gates.items(): b = bb(q.rasters[n]); rows.append([n+' (ukuran kerja, badan sejajar grid)', f'{b[1]-b[0]} x {b[3]-b[2]}', p.count(q.rasters[n]), *b, b[0]+21500, b[1]+21500, b[2]-5000, b[3]-5000]); print('  ', n, 'centre', A, b)
    print('  Wumen reaches', round(q.wumen_s-(C[1]+.5+L/2*CO)), 'blocks south of the wall line and', q.wumen_s-bb({z: q.moat[z] for z in q.moat if q.moat[z][0] <= 2410 < q.moat[z][1]})[3], 'south of the moat edge on the axis; corner towers of 26 blocks would stand 13 outside the wall, inside the 20-block berm'); return rows
def distances():
    rows = []; print('== clear distance between boundaries, blocks (raster)')
    for lab, q in (('C, badan GRID', Site(C)), ('C, badan AXIS', Site(C, 'AXIS')), ('C-barat, badan GRID', Site((2341, 3033)))):
        for n, R in q.layers().items():
            for k, r in SITES.items():
                d = p.gap(R, r)
                if d < 200 or (n, k) in (('Moat', 'great_imperial_history_hall'),): rows.append([lab, n, NAME[k], round(d, 1), 'situs lama'])
        seq = [('Wumen', q.wumen)]+list(q.rasters.items())
        for (a, A), (b, B) in zip(seq, seq[1:]): rows.append([lab, a, b, round(between(A, B), 1), 'jalur upacara'])
        m = [(x+.0, z) for z in (min(q.moat), max(q.moat)) for x in q.moat[z]]; east = max(b for z, (a, b) in q.moat.items() if z >= 3618); west = min(a for z, (a, b) in q.moat.items() if z >= 3700); rows += [[lab, 'Moat', 'Garis timur Imperial City (X 3130)', 3130-east, 'garis usulan'], [lab, 'Moat', 'Garis barat daya Imperial City (X 1640)', west-1640, 'garis usulan'], [lab, 'Moat', 'Garis utara Imperial City (Z 1880)', min(q.moat)-1880, 'garis usulan'], [lab, 'Moat', 'Zona danau Xiyuan (X 1600)', min(a for z, (a, b) in q.moat.items() if 1960 <= z < 3660)-1600, 'zona usulan'], [lab, 'Moat', 'Tembok utara Inner City (Z 1400)', min(q.moat)-1400, 'batas usulan']]
        rows += [[lab, 'Duanmen', 'Zona Shejitan (X 2290)', bb(q.rasters['Duanmen'])[0]-2290, 'zona usulan'], [lab, 'Duanmen', 'Zona Taimiao (X 2695)', 2695-bb(q.rasters['Duanmen'])[1], 'zona usulan']]
    for r in rows: print('  %-20s %-14s %-42s %7.1f  %s' % tuple(r))
    return rows
def route():
    print('== replacement of the north ring road'); full = STREET+2*SIDE; seg = o.segs(RING, STREET); wide = o.segs(RING, full); ln = o.length(RING); print(f'  start {RING[0]} (old west ring), end {RING[-1]} (old east ring); street {STREET}, with side strips {full}; length {ln:.0f} against 3880, {ln/3880:.2f} times; walk {ln/4.317/60:.0f} min'); out = []
    for lab, J in (('C', C), ('C-barat', (2341, 3033))):
        q = Site(J); d = {**{NAME[k]: min(c.dist(v, c.corners(r)) for v in wide) for k, r in SITES.items()}, 'Moat': min(p.gap(q.moat, e.box(v)) for v in wide), 'Garis Imperial City': min(c.dist(v, [a, b]) for v in wide for a, b in IC), 'Jingshan (zona)': min(c.dist(v, s.box(c.ZONES['Jingshan'])) for v in wide), 'Danau Xiyuan (zona)': min(c.dist(v, s.box(c.ZONES['Xiyuan lakes'])) for v in wide)}
        dr = {'Menara Genderang, badan 87 x 58': (g.axis_column(J, 1676)-43, g.axis_column(J, 1676)+44, 1647, 1705)}; d.update({k: min(c.dist(v, s.box(b)) for v in wide) for k, b in dr.items()}); print(f'  {lab}: edge of the 33-block strip to', {k: round(v, 1) for k, v in sorted(d.items(), key=lambda t: t[1])[:9]}); out += [[lab, k, round(v, 1)] for k, v in d.items()]
    print('  walls crossed:', [k for k, b in s.WALLS.items() if any(c.sat(v, s.box(b)) for v in wide)], '| meets the main axis at', (g.axis_column(C, 1792), 1792), '| old Military lane (1150, 3465) kept:', any(c.sat(v, c.corners((1147, 1153, 3465, 3470))) for v in seg)); print('  water sketches met:', [k for k, (l, w) in o.CANALS.items() if any(c.sat(a, b) for a in o.segs(l, w) for b in wide)]); print('  old ring kept: X 560..1285 and 3311..4440; retired: X 1285..3311,', 3311-1285, 'blocks'); return out
def search():
    print('== search for sites near C (moat and Wumen at least 32 from every retained site; street corridor kept north and west)'); free = []; n = 0
    for x in range(1360, 3701, 10):                                                    # every anchor whose moat fits inside the Inner City
        for z in range(2300, 4561, 10):
            b = e.box(poly((x, z), W+200, L+200)); n += 1
            if b[0] < 632 or b[1] > 4418 or b[2] < 1497 or b[3] > 5451: continue
            if quick((x, z)) >= 32: free.append((x, z))
    fine = [(x, z) for x in range(2290, 2400) for z in range(3000, 3046) if quick((x, z)) >= 32]; print(f'  {n} points at step 10, {len(free)} free; southern pocket at step 1: X {min(x for x, _ in fine)}..{max(x for x, _ in fine)}, southernmost Z {max(z for _, z in fine)}; outside the pocket southernmost Z', max(z for x, z in free if x < 2290 or x > 2400)); return free, fine
def alternatives():
    rows = []; print('== alternatives, all with every old site in place')
    for n, J, ng in (('C', C, False), ('C-barat', (2341, 3033), False), ('C-selatan', (2341, 3038), False), ('C-utara', (2378, 2750), True), ('A, usulan paket', (2600, 3275), False), ('B, proporsi peta', (2583, 3462), False)):
        d = quick(J, -1)
        if d < 32: rows.append([n, *J, 'tidak layak', f'{d:.0f}']+['']*10); print('  ', n, J, 'not feasible, clearance', round(d, 1)); continue
        q = Site(J, north_gate=ng); near = min(min(p.gap(R, r) for r in SITES.values()) for R in (q.moat, q.wumen, q.rasters['Duanmen'], q.rasters["Tian'anmen"])); east, west = (round(p.gap(q.moat, SITES[k]), 1) for k in ('district_garden', 'district_military')); d1, t1 = bb(q.rasters['Duanmen']), bb(q.rasters["Tian'anmen"])
        r = [n, *J, 'layak' if near >= 32 else 'tidak layak', round(near, 1), round((J[1]+.5-N_WALL)/(S_WALL-N_WALL), 3), round((J[0]+.5-600)/3850, 3), round(g.block_of(J[1]+.5-L/2*CO)-N_WALL), d1[2]-q.wumen_s, t1[2]-d1[3], S_WALL-t1[3], east, west, q.gates['Zhengyangmen'][0], q.gates['Yongdingmen'][0]]; rows.append(r); print('  ', r)
    return rows
HEAD = ['alternative', 'x', 'z', 'verdict', 'nearest_old_site', 'palace_from_north', 'palace_from_west', 'north_space', 'wumen_duanmen', 'duanmen_tiananmen', 'plaza_to_5483', 'moat_to_garden', 'moat_to_military', 'zhengyangmen_x', 'yongdingmen_x']
def proportions():
    print('== proportions'); R = 5382.816; nw = 3427.0; f = lambda m: (nw-m)/R; print(f'  survey: palace centre {f(-10.5):.3f}, north wall {f(470.5):.3f}, south wall {f(-491.5):.3f} of the way from the north wall'); z = C[1]+.5; n, s_ = z-L/2*CO, z+L/2*CO; print(f'  plan C: centre {(z-1400)/4083:.3f}, north wall {(n-1400)/4083:.3f}, south wall {(s_-1400)/4083:.3f}')
    print(f'  open land north of the palace {n-1400:.0f} blocks for {nw-470.5:.0f} m = {(n-1400)/(nw-470.5):.2f} per m; palace {L} for 962 m = {L/962:.2f}; south {5483-s_:.0f} for {1956-491.5:.0f} m = {(5483-s_)/(1956-491.5):.2f}'); print(f'  share of the open land that lies north: survey {(nw-470.5)/(nw-470.5+1956-491.5):.2f}, plan {(n-1400)/(n-1400+5483-s_):.2f}')
    print('  if the north wall stood elsewhere (still a proposal):', {N: round((z-N)/(5483-N), 2) for N in (1400, 1000, 600, 200)}, '; width to depth', {N: round(3850/(5483-N), 2) for N in (1400, 1000, 600, 200)}, '(survey 1.24)'); q = Site(C); pl = s.PLAZA; A = (1633, 3168, 4512, 5451); used = sum(e.clip(v, A) for k, v in pl.items() if k != 'Qianmen avenue'); ax = s.ax(4900); print(f'  land beside the plaza for government offices: {(A[1]-A[0])*(A[3]-A[2])-used:,.0f} blocks2; at Z 4900 west strip {ax-55-1633:.0f}, east strip {3168-ax-55:.0f} wide')
def underground():
    q = Site(C); a = sum(max(0, min(b, VAULT[1])-max(a, VAULT[0])) for z in range(VAULT[2], VAULT[3]) for a, b in [(g.axis_column(C, z)-20, g.axis_column(C, z)+21)]); print('== ground and underground'); print(f'  a 41-wide ceremonial avenue covers {a} blocks2 of the Vault roof, which is level with the plaza (Y 64)'); print('  moat bed Y 57 to the Vault shell:', round(p.gap(q.moat, VAULT), 1), 'blocks sideways; palace wall to Vault', round(p.gap(q.palace, VAULT), 1), '; the 32-block survey strip of blueprint 06 around the Vault just touches Duanmen'); w = min(a for z, (a, b) in q.moat.items() if 2793 <= z < 2807); print('  link from lakes (X 1600) to the moat at Z 2800:', w-1600, 'blocks, 13 wide, gives the moat a source')
def svgs(folder, free, fine):
    F = Path(folder); T = lambda t, x, y, v, z=12, col='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{col}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>')
    def frame(px, py, x0, x1, z0, z1, k):
        t = []; X = lambda x: px+(x-x0)*k; Y = lambda z: py+(z-z0)*k
        def P(q, f='none', st='none', w=1, d='', op=1):
            for a, lim, sg in ((0, x0, 1), (0, x1, -1), (1, z0, 1), (1, z1, -1)):
                r = []
                for u, v in zip(q, q[-1:]+q[:-1]):
                    i, j = (u[a]-lim)*sg >= 0, (v[a]-lim)*sg >= 0
                    if i != j: h = (lim-v[a])/(u[a]-v[a]); r.append((v[0]+h*(u[0]-v[0]), v[1]+h*(u[1]-v[1])))
                    if i: r.append(u)
                q = r
                if not q: return
            t.append('<polygon points="' + ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in q) + f'" fill="{f}" fill-opacity="{op}" stroke="{st}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else '') + '/>')
        t.append(f'<rect x="{px}" y="{py}" width="{(x1-x0)*k:.1f}" height="{(z1-z0)*k:.1f}" fill="#faf8f2" stroke="#555"/>'); return t, X, Y, P
    bx = lambda b: [(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])]
    def base(P, J=C, gates=True, body='GRID'):
        P(c.IMPERIAL, '#efe2bd', '#a5852f', 1.2)
        for k, b in c.ZONES.items(): P(bx(b), '#bcd8e6' if 'lake' in k or k == 'Nanhai' else '#d5e3c8', '#7d9a78', .7, '4 3')
        for r in SITES.values(): P(bx(r), '#8b8b8b', '#555', 1, '4 3', .25)
        for v in s.WALLS.values(): P(bx(v), '#5f4d2e', '#5f4d2e', 1)
        for w, l, f, st in ((W+200, L+200, '#a9cbdc', '#4b7f98'), (W+40, L+40, '#e9e2cf', '#8d9a8a'), (W, L, '#c9684d', '#5c2117')): P(poly(J, w, l), f, st, 1)
        P(poly(J, *WU, DV), '#a5442f', '#5c2117', 1); q = Site(J, body)
        if gates:
            for R in q.rasters.values(): P(bx(bb(R)), '#a5442f', '#5c2117', 1)
        return q
    head = lambda w, h, a, b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="sans-serif"><rect width="{w}" height="{h}" fill="#fff"/><text x="40" y="34" font-size="20" font-weight="bold" fill="#222">{a}</text><text x="40" y="54" font-size="12" fill="#555">{b}</text>'
    k = .2; t, X, Y, P = frame(40, 74, 1200, 4600, 1300, 5650, k); base(P); red = '#b3261e'
    def dim(x0, z0, x1, z1, v, dx=8, dy=4, a='start'): t.append(f'<line x1="{X(x0):.1f}" y1="{Y(z0):.1f}" x2="{X(x1):.1f}" y2="{Y(z1):.1f}" stroke="{red}" stroke-width="2"/>'); T(t, X((x0+x1)/2)+dx, Y((z0+z1)/2)+dy, v, 12, red, a, True)
    q = Site(C); t.append('<polyline points="' + ' '.join(f'{X(g.axis_column(C, z)):.1f},{Y(z):.1f}' for z in (1400, 5640)) + '" fill="none" stroke="#1f5fa8" stroke-width="1.4" stroke-dasharray="7 4"/>'); t.append(f'<circle cx="{X(C[0]):.1f}" cy="{Y(C[1]):.1f}" r="4" fill="#fff" stroke="#222"/>'); T(t, X(C[0])+9, Y(C[1])+4, 'blok pusat (2378, 3033)', 12, '#fff', b=True)
    dim(3112, 3881, 3150, 3881, '38', -14, -8, 'middle'); dim(2500, 4221, 2500, 4253, '32', 10, 4); dim(2560, 3944, 2560, 3980, '36', 10, 4); dim(2700, 1400, 2700, 2132, '732 ke moat'); dim(2700, 4316, 2700, 4416, '100', 8, 4); dim(2700, 4479, 2700, 5483, '1.004 plaza')
    for n, x, z in (('Militer', 1420, 4100), ('Administrasi', 1400, 5000), ('Taman Timur', 3750, 4000), ('History Hall', 3800, 5000), ('Jingshan', 2340, 2015), ('Danau', 1480, 2800), ('Vault', 2425, 4110)): T(t, X(x), Y(z), n, 11, '#333', 'middle')
    for n, x, z in (('Wumen', 2240, 3940), ('Duanmen', 2310, 4300), ("Tian'anmen", 2315, 4465), ('Daqingmen', 2410, 5195), ('Zhengyangmen', 2365, 5560)): T(t, X(x), Y(z), n, 11, '#5c2117', 'end')
    T(t, 740, 96, 'Lapisan istana', 14, b=True); y = 118
    for v in ('Muka luar tembok: 1.201 × 1.551', 'Tepi luar jalur tanah: 1.241 × 1.591', 'Tepi luar moat: 1.401 × 1.751', 'Titik geometris: (2378,5; 3033,5)', 'Dunia: blok (23878, −1967)', 'Sumbu utama: 2,2° (ADR-005)', 'Batas selatan: Z 5483 (ADR-015)'): T(t, 740, y, v); y += 19
    y += 14; T(t, 740, y, 'Garis merah: jarak bersih antarbatas, blok', 12, red); y += 26
    for f, st, v in (('#c9684d', '#5c2117', 'Istana dan gerbang'), ('#a9cbdc', '#4b7f98', 'Moat'), ('#efe2bd', '#a5852f', 'Imperial City (garis usulan)'), ('#d9d9d9', '#555', 'Situs lama yang dipertahankan'), ('#d5e3c8', '#7d9a78', 'Zona usulan'), ('#5f4d2e', '#5f4d2e', 'Tembok Inner City')): t.append(f'<rect x="740" y="{y-10}" width="17" height="11" fill="{f}" stroke="{st}"/>'); T(t, 764, y, v); y += 20
    (F/'CANDIDATE-C-SITE-MAP.svg').write_text(head(1010, 970, 'Kandidat C dengan geometri final ADR-012 (PROVISIONAL)', 'Koordinat lokal, dalam blok. Badan gerbang digambar sejajar grid; arahnya belum diputuskan.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
    k = .19; t, X, Y, P = frame(40, 104, 1200, 4500, 1300, 4700, k); P(c.IMPERIAL, 'none', '#a5852f', 1)
    for r in SITES.values(): P(bx(r), '#8b8b8b', '#555', 1, '4 3', .3)
    for x, z in free:
        if x % 20 == 0 and z % 20 == 0: t.append(f'<rect x="{X(x-10):.1f}" y="{Y(z-10):.1f}" width="{20*k:.2f}" height="{20*k:.2f}" fill="#4f9a56" fill-opacity=".5"/>')
    for J, col, d in ((C, '#b3261e', ''), ((2341, 3033), '#1f5fa8', '6 4'), ((2378, 2750), '#7a3f98', '2 3')): P(poly(J, W+200, L+200), 'none', col, 1.8, d); P(poly(J, *WU, DV), 'none', col, 1.4, d)
    for n, x, z in (('Militer', 1150+230, 4130), ('Taman Timur', 3750, 4030), ('Vault', 2500, 4130)): T(t, X(x), Y(z), n, 11, '#333', 'middle')
    T(t, 40, 94, 'Hijau: letak blok pusat yang menjaga 32 blok dari semua situs lama', 12, '#2f6b36'); k2 = 3.4; px = 715; u, X2, Y2, P2 = frame(px, 104, 2280, 2400, 2990, 3050, k2); T(t, px, 94, 'Kantong di sekitar C, diperbesar', 13, b=True); t += u
    for x, z in fine: 
        if z >= 2990 and x < 2400: t.append(f'<rect x="{X2(x):.1f}" y="{Y2(z):.1f}" width="{k2}" height="{k2}" fill="#4f9a56" fill-opacity=".5"/>')
    for n, J, col, a, dx in (('C (2378, 3033)', C, '#b3261e', 'end', -7), ('C-barat (2341, 3033)', (2341, 3033), '#1f5fa8', 'end', -7)): t.append(f'<circle cx="{X2(J[0]+.5):.1f}" cy="{Y2(J[1]+.5):.1f}" r="4.5" fill="{col}"/>'); T(t, X2(J[0])+dx, Y2(J[1])-6, n, 11, col, a, True)
    for x in (2300, 2340, 2380): T(t, X2(x), Y2(3050)+14, str(x), 10, '#555', 'middle')
    for z in (3000, 3020, 3040): T(t, px-5, Y2(z)+4, str(z), 10, '#555', 'end')
    y = 360; T(t, px, y, 'Garis luar moat dan Wumen', 13, b=True)
    for col, d, v in (('#b3261e', '', 'C (2378, 3033): 38 blok ke Taman Timur'), ('#1f5fa8', '6 4', 'C-barat (2341, 3033): 75 blok ke Taman Timur'), ('#7a3f98', '2 3', 'C-utara (2378, 2750): istana lebih ke utara lagi')): y += 22; t.append(f'<line x1="{px}" y1="{y-4}" x2="{px+32}" y2="{y-4}" stroke="{col}" stroke-width="2.4" stroke-dasharray="{d}"/>'); T(t, px+40, y, v)
    y += 34
    for v in ('Tidak ada letak layak di selatan Z 3039 tanpa', 'memindahkan Vault. C hampir berada di batas itu.', 'Usulan paket (2600, 3275) dan (2583, 3462)', 'bertumpuk dengan Vault, jadi tidak layak.'): T(t, px, y, v, 12, '#444'); y += 18
    (F/'SITE-ALTERNATIVES-MAP.svg').write_text(head(1160, 780, 'Alternatif lokasi di sekitar Kandidat C (PROPOSED)', 'Semua situs lama tetap di tempat. Tidak ada koordinat yang diubah.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
    k = .2; t, X, Y, P = frame(40, 74, 400, 4700, 1300, 4600, k); base(P)
    P([(560, 3459.5), (4440, 3459.5), (4440, 3470.5), (560, 3470.5)], '#b3261e', 'none', 1, '', .28)
    for v in o.segs(RING, STREET+2*SIDE): P(v, '#d8c6ea')
    for v in o.segs(RING, STREET): P(v, '#7a3f98')
    for x in (560, 4440): P(bx((x-4.5, x+4.5, 3465, 4600)), '#9a9486')
    P(bx((1147.5, 1152.5, 3465, 3747)), '#9a9486'); jx = g.axis_column(C, 1676); P(bx((jx-43, jx+44, 1647, 1705)), 'none', '#5c2117', 1.2, '3 2')
    for n, x, z, a in (('A mulai (560, 3465)', 620, 3420, 'start'), ('B (1285, 3465)', 1250, 3540, 'end'), ('C (1285, 1792)', 1265, 1760, 'end'), ('D (3311, 1792)', 3335, 1760, 'start'), ('E (3311, 3465)', 3335, 3540, 'start'), ('F akhir (4440, 3465)', 4420, 3420, 'end')): T(t, X(x), Y(z), n, 12, '#4a1f66', a, True)
    for n, x, z in (('Menara Genderang (perkiraan)', 2600, 1690), ('Jingshan', 2340, 2015), ('Militer', 1150, 4130), ('Taman Timur', 3750, 4030)): T(t, X(x), Y(z), n, 11, '#333', 'middle' if n[0] != 'M' or n == 'Militer' else 'start')
    y = 74+3300*k+24
    for col, op, v in (('#7a3f98', 1, 'Rute pengganti, lebar 25 dengan jalur samping 4 di tiap sisi'), ('#b3261e', .28, 'Jalan lingkar utara lama; melintasi istana'), ('#9a9486', 1, 'Jalan lama yang tetap tersambung')): t.append(f'<rect x="40" y="{y-10}" width="22" height="11" fill="{col}" fill-opacity="{op}"/>'); T(t, 70, y, v); y += 19
    (F/'NORTH-RING-REPLACEMENT-MAP.svg').write_text(head(940, 800, 'Pengganti jalan lingkar utara (PROPOSED)', 'Rute memutar di utara Imperial City. Koordinat lokal, dalam blok. Bukan izin bangun.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def write(folder, name, head, rows):
    with open(Path(folder)/name, 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow(head); w.writerows(rows)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); a = verify(); b = distances(); r = route(); free, fine = search(); v = alternatives(); proportions(); underground()
    if '--out' in sys.argv:
        F = sys.argv[sys.argv.index('--out')+1]; write(F, 'FOOTPRINT_COORDINATES.csv', ['item', 'size', 'blocks', 'x_min', 'x_max_exclusive', 'z_min', 'z_max_exclusive', 'world_x_min', 'world_x_max_exclusive', 'world_z_min', 'world_z_max_exclusive'], a); write(F, 'BOUNDARY_DISTANCES.csv', ['case', 'from', 'to', 'clear_blocks', 'kind'], b); write(F, 'SITE_ALTERNATIVES.csv', HEAD, v); write(F, 'NORTH_RING_CLEARANCES.csv', ['site', 'object', 'clear_blocks_from_33_wide_strip'], r); svgs(F, free, fine)
