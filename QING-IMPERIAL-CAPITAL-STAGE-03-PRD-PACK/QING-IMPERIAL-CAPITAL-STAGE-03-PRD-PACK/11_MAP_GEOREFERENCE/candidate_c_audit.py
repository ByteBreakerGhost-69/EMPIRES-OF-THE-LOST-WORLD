#!/usr/bin/env python3
"""Audit of provisional palace candidate C, local (2378, 3033), corrected from (2380, 3050) with owner approval; not an official anchor. Reads canonical data, never writes. Usage: candidate_c_audit.py [--theta 2.5]"""
import csv, json, math, sys
import palace_anchor_alternatives as m
e = m.e; C = (2378, 3033); BAND, BERM = 100, 20                  # wall to outer moat edge = berm 20 + water 80
odd = lambda x: 2*round((x-1)/2)+1
# Official Palace Museum figures (metres, square metres). None = the museum page gives no value.
HALLS = [('Wumen, gate tower', 60.05, 25.00, None, None, '236454', 'platform 12.00 m high'), ('Taihemen', None, None, 1300, None, '236439', '9 x 4 bays; burned 1888, rebuilt from 1889'),
 ('Taihe Dian', None, None, 2377, 26.92, '236465', '11 x 5 bays; terrace 8.13, total 35.05'), ('Zhonghe Dian', None, None, 580, None, '236464', 'square, 3 bays'),
 ('Baohe Dian', None, None, 1240, 29.50, '236434', '9 x 5 bays'), ('Qianqingmen', None, None, None, 16, '236473', '5 x 3 bays; base 1.5'), ('Qianqing Gong', None, None, 1400, 20, '236472', '9 x 5 bays; height "20-odd"; built 1798'),
 ('Jiaotai Dian', None, None, None, None, '236467', 'no size given'), ('Kunning Gong', None, None, None, None, '236487', '9 x 3 bays'), ('Shenwumen', None, None, None, 31, '236456', '5 x 1 bays plus gallery')]
KEY = {'Wumen, gate tower': 'Meridian Gate', 'Taihemen': 'Gate of Supreme Harmony', 'Taihe Dian': 'Hall of Supreme Harmony', 'Zhonghe Dian': 'Hall of Central Harmony', 'Baohe Dian': 'Hall of Preserving Harmony', 'Qianqingmen': 'Gate of Heavenly Purity', 'Qianqing Gong': 'Palace of Heavenly Purity', 'Jiaotai Dian': 'Hall of Union', 'Kunning Gong': 'Palace of Earthly Tranquility', 'Shenwumen': 'Gate of Divine Prowess'}
OUT = {n: (190.5, 108.7) if n.startswith('Wumen') else None for n in KEY}
OUT.update({'Taihemen': (71.8, 53.2), 'Taihe Dian': (67.4, 40.4), 'Zhonghe Dian': (26.7, 26.5), 'Baohe Dian': (52.9, 27.9), 'Qianqingmen': (37, 32), 'Qianqing Gong': (51.6, 28.3), 'Jiaotai Dian': (22, 22), 'Kunning Gong': (50, 24), 'Shenwumen': (114.9, 25.8)})
SX, SZ = 1200/753, 1550/961

def halls():
    print('== halls (scale x %.3f, z %.3f blocks/m)' % (SX, SZ))
    for n, w, l, a, h, pid, note in HALLS:
        W, L = OUT[n]; basis = 'official' if w else 'outline only'
        if a and not w:
            s = W+L; d = (s-math.sqrt(s*s-4*(W*L-a)))/2
            if d < 5: w, l, basis = W-d, L-d, f'outline inset {d:.1f} m to match official {a} m2'
            else: basis = f'NOT DERIVABLE: outline includes base, official {a} m2'
        body = f'{odd(w*SX)}x{odd(l*SZ)}' if w else '-'
        print(f'  {n:18} body {f"{w:.1f}x{l:.1f} m" if w else "-":14} -> {body:8} | outline {W:.0f}x{L:.0f} m -> {odd(W*SX)}x{odd(L*SZ)} | height {h} m -> {round(h*1.6) if h else "-"} | {basis}; {note}; dpm {pid}')

def seg_poly(p, q, half):
    L = math.dist(p, q); nx, nz = -(q[1]-p[1])/L*half, (q[0]-p[0])/L*half; return [(p[0]+nx, p[1]+nz), (q[0]+nx, q[1]+nz), (q[0]-nx, q[1]-nz), (p[0]-nx, p[1]-nz)]
def sat(a, b):                                                    # convex polygons overlap?
    for poly in (a, b):
        for p, q in zip(poly, poly[1:]+poly[:1]):
            n = (q[1]-p[1], p[0]-q[0]); s = [n[0]*x+n[1]*z for x, z in a]; t = [n[0]*x+n[1]*z for x, z in b]
            if max(s) <= min(t) or max(t) <= min(s): return False
    return True
def clearance(b):
    g = 0
    while g < 3000 and all(e.clip(s, m.grow(b, g)) == 0 for s in (e.ring(C, BAND), m.rect(C, *m.WUMEN))): g += 1
    return g-1

def conflicts():
    print(f'\n== legacy parcels, clearance to palace band {BAND} and Wumen (blocks; below 32 breaks the district rule)')
    for k, b in sorted(m.LEG.items(), key=lambda kb: clearance(kb[1])): print(f'  {k}: {clearance(b)}')
    band = e.ring(C, BAND); wu = m.rect(C, *m.WUMEN); net = json.loads((e.ROOT/'INFRASTRUCTURE_NETWORK_MASTER.json').read_text(encoding='utf-8'))
    print('== legacy roads and water that touch the palace band or Wumen')
    for r in net['roads_and_trails']+net['waterways']:
        if not r['id'].startswith('qing'): continue
        pts = [(p['x']-e.OX, p['z']-e.OZ) for p in r['polyline']]; half = r.get('floodplain_corridor_width', r.get('clear_width', r.get('channel_width')))/2
        if any(sat(seg_poly(p, q, half), s) for p, q in zip(pts, pts[1:]) for s in (band, wu)): print('  CROSSES', r['id'])
    for n, w in {'north run': (500, 4501, 3400, 3411), 'south run': (500, 4501, 6590, 6601), 'west run': (500, 511, 3400, 6601), 'east run': (4490, 4501, 3400, 6601)}.items():
        a = e.clip(band, w)/11
        if a: print(f'  CROSSES legacy outer wall {n}: {a:.0f} blocks')
    print('  axis x at legacy parcels:', {k: round(m.axis_x(C, (b[2]+b[3])/2)) for k, b in m.LEG.items() if b[0] <= m.axis_x(C, (b[2]+b[3])/2) < b[1] and b[2] > 3900})

def ceremony():
    d, g = 39.4*SZ, m.GAP; v = m.LEG[m.VAULT]; real = dict(a=287.8, b=145.8, c=875.3)   # edge to edge: Wumen-Duanmen, Duanmen-Tiananmen, Tiananmen-Zhengyangmen
    print(f'\n== ceremonial route; gates {odd(118.2*SX)}x{odd(39.4*SZ)}; real gaps {real}')
    for name, shift, du, ti, zh in (('S1 Inner City wall at 4550', 0, 4253, 4380, 4483), ('S2 Inner City wall at 5483', 0, 4253, 4416, 5483), ('S3 anchor moved 206 more north (not adopted)', -206, 3884, 4253, 4483)):
        wu = e.box(m.rect((C[0], C[1]+shift), *m.WUMEN))[3]; gaps = (du-wu, ti-du-d, zh-ti-d)
        clash = [n for n, z in (('Duanmen', du), ('Tiananmen', ti)) if z < v[3]+g and z+d > v[2]-g]
        print(f'  {name}: Wumen south {wu:.0f}; Duanmen z {du}..{du+d:.0f}; Tiananmen z {ti}..{ti+d:.0f}; Zhengyangmen from {zh}; gaps', [round(x) for x in gaps], 'blocks per metre', [round(x/y, 2) for x, y in zip(gaps, real.values())], 'vault clash:', clash or 'none', '; axis x at gates', [round(m.axis_x(C, z)) for z in (du+d/2, ti+d/2, zh)])

# Conceptual elements shared with the blueprint. All are proposals; ZHENG_Z depends on boundary S2, which is not approved.
GATE = (118.2*SX, 39.4*SZ); DUAN_Z, TIAN_Z, ZHENG_Z = 4253, 4416, 5483
def gate(z, w=GATE[0], d=GATE[1]): x = m.axis_x(C, z+d/2); return (x-w/2, x+w/2, z, z+d)
ZONES = {'Xiyuan lakes': (1360, 1600, 1960, 3660), 'Nanhai': (1665, 1890, 4000, 4400), 'Jingshan': (2140, 2540, 1920, 2090), 'Shejitan zone': (1930, 2290, 4000, 4370), 'Taimiao zone': (2695, 3090, 4000, 4370)}
IMPERIAL = [(1325, 1880), (3271, 1880), (3271, 3618), (3130, 3618), (3130, 4448), (1640, 4448), (1640, 3700), (1325, 3700)]
corners = lambda b: [(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])]
def dist(a, b):
    if sat(a, b): return 0.0
    def pt(p, q, r): L = (r[0]-q[0])**2+(r[1]-q[1])**2; t = max(0, min(1, ((p[0]-q[0])*(r[0]-q[0])+(p[1]-q[1])*(r[1]-q[1]))/L)) if L else 0; return math.dist(p, (q[0]+t*(r[0]-q[0]), q[1]+t*(r[1]-q[1])))
    return min([pt(p, q, r) for x, y in ((a, b), (b, a)) for p in x for q, r in zip(y, y[1:]+y[:1])])

def spacing():
    el = {'palace and moat': e.ring(C, BAND), 'Wumen': m.rect(C, *m.WUMEN), 'Duanmen': corners(gate(DUAN_Z)), "Tian'anmen": corners(gate(TIAN_Z)), 'Zhengyangmen (S2)': corners(gate(ZHENG_Z, 176, 36))}
    el.update({k: corners(b) for k, b in ZONES.items()}); el.update({'legacy '+k.replace('legacy_', ''): corners(b) for k, b in m.LEG.items()}); names = list(el); rows = []
    for i, a in enumerate(names):
        for b in names[i+1:]:
            if {a, b} == {'palace and moat', 'Wumen'} or a.startswith('legacy') and b.startswith('legacy'): continue
            rows.append((dist(el[a], el[b]), a, b))
    rows.sort(); bad = [r for r in rows if r[0] < m.GAP]
    print(f'\n== spacing of every proposed element: {len(rows)} pairs, {len(bad)} below {m.GAP} blocks'); [print(f'  {"BELOW" if d < m.GAP else "ok   "} {d:6.1f}  {a} - {b}') for d, a, b in rows[:12]]
    print('  Imperial City wall line (walls may meet their own gates):')
    for k in ('palace and moat', 'legacy district_garden', 'legacy district_military', 'legacy '+m.VAULT, 'legacy forbidden_city'):
        print(f'    {min(dist([p, q], el[k]) for p, q in zip(IMPERIAL, IMPERIAL[1:]+IMPERIAL[:1])):6.1f}  {k}')

def rotation():
    print('\n== transform at theta', e.THETA); pts = {'centre': (600, 775), 'NW': (0, 0), 'NE': (1200, 0), 'SE': (1200, 1550), 'SW': (0, 1550), 'Shenwumen': (600, 0), 'Wumen': (600, 1550), 'Donghuamen': (1200, 1339), 'Xihuamen': (0, 1334), 'Taihe Dian': (598, 919)}; worst = 0
    for n, (u, v) in pts.items():
        x, z = e.place(C, u, v); dx, dz = x-C[0], z-C[1]; bu, bv = 600+dx*e.C-dz*e.S, 775+dx*e.S+dz*e.C; worst = max(worst, abs(bu-u), abs(bv-v)); print(f'  {n:11} local ({x:.2f}, {z:.2f}) world ({x+e.OX:.2f}, {z+e.OZ:.2f})')
    n0, s0 = e.place(C, 600, 0), e.place(C, 600, 1550); print(f'  round-trip error {worst:.1e}; determinant {e.C**2+e.S**2:.12f}; axis bearing {math.degrees(math.atan2(n0[0]-s0[0], s0[1]-n0[1])):.2f} deg')

def proportions():
    # read from map A (1747-76) and map B (1830-70) pixels, modern outlines, and candidate C
    print('\n== proportions')
    rows = [('palace centre in Inner City, from west', .496, .498, 3543/6692, (C[0]-600)/3800, (C[0]-600)/3800), ('palace centre in Inner City, from north', .615, .609, 3530/5476, (C[1]-1400)/3150, (C[1]-1400)/(5483-1400)),
            ('Inner City width / depth', 7471/6323, 5157/5305, 6684/5482, 3800/3150, 3800/4083), ('palace width / length', .733, 120/142, 753/961, 1200/1550, 1200/1550), ('palace width / Inner City width', 798/7471, 120*5.49/5157, 751/6692, 1200/3800, 1200/3800)]
    print(f'  {"measure":44}{"map A":>8}{"map B":>8}{"modern":>8}{"C, S1":>8}{"C, S2":>8}')
    for r in rows: print(f'  {r[0]:44}' + ''.join(f'{x:8.2f}' for x in r[1:]))
if __name__ == '__main__':
    print('theta', e.THETA, 'anchor local', C, 'world', (C[0]+e.OX, C[1]+e.OZ)); rotation(); halls(); conflicts(); spacing(); ceremony(); proportions()
