#!/usr/bin/env python3
"""Study of the open capital conflicts (PROPOSED sketches, not canonical and not a build permit).
Reads canonical data, never writes it. Usage: open_conflicts_study.py [--theta 2.5] [--svg FILE]"""
import cmath, csv, math, sys
import capital_concept_s2 as s
c, m, e, C = s.c, s.m, s.e, s.C
TH = e.THETA; ARCHIVED = {'parcel old_forbidden_city'} | {f'old outer wall {k}' for k in 'NSWE'}
L = s.legacy(); KEPT = {k: p for k, p in L.items() if k not in ARCHIVED}          # sites that stay once ADR-016 and ADR-017 are applied
MOAT = e.ring(C, c.BAND); MARKET = m.LEG['district_market']; GARDEN = m.LEG['district_garden']; VAULT = m.LEG[m.VAULT]
SITES = {**KEPT, 'palace and moat': MOAT, 'Wumen': m.rect(C, *m.WUMEN), **{k: s.box(b) for k, b in c.ZONES.items()}, **{k: s.box(b) for k, b in s.GATES.items()}, **{k: s.box(b) for k, b in s.WALLS.items()}}
IC = [(p, q) for p, q in zip(c.IMPERIAL, c.IMPERIAL[1:]+c.IMPERIAL[:1])]          # Imperial City boundary line, no thickness decided
ROUTES = {  # centre line, clear width
 'West street from Xuanwumen': ([(1466, 5483), (1466, 5467), (1621, 5467), (1621, 3725), (1285, 3725), (1285, 1640)], 24),
 'East street from Chongwenmen': ([(3584, 5483), (3584, 5467), (3150, 5467), (3150, 4400), (4400, 4400), (4400, 1640)], 24),
 'North street, replaces the north ring': ([(1285, 1640), (4400, 1640)], 24)}
CANALS = {'Outfall canal, moat to east river': ([(3105, 3870), (3105, 4503), (4690, 4503)], 13), 'Inlet canal, west edge to lakes': ([(100, 2800), (1370, 2800)], 13)}
def segs(line, w):
    out = []
    for i, (p, q) in enumerate(zip(line, line[1:])):                               # extend inner joints by half a width so corners are covered
        d = math.dist(p, q); ux, uz = (q[0]-p[0])/d, (q[1]-p[1])/d; a = w/2 if i else 0; b = w/2 if i < len(line)-2 else 0
        out.append(c.seg_poly((p[0]-ux*a, p[1]-uz*a), (q[0]+ux*b, q[1]+uz*b), w/2))
    return out
length = lambda line: sum(math.dist(p, q) for p, q in zip(line, line[1:]))
def check(name, line, w, meets):
    ps = segs(line, w); d = {k: min(c.dist(p, b) for p in ps) for k, b in SITES.items()}
    ic = min(c.dist(p, [a, b]) for p in ps for a, b in IC); hit = [k for k, v in d.items() if v == 0 and k not in meets]
    near = sorted((round(v, 1), k) for k, v in d.items() if 0 < v < 60)[:5]
    print(f'  {name}: width {w}, length {length(line):.0f}; unplanned overlaps {hit or "none"}; closest {near}; Imperial City line {ic:.1f}'); return hit

def axis():
    print('== axis angle from control points (degrees west of true north, orthogonal fit)')
    pts = [(r['axis_group'], float(r['east_m']), float(r['north_m']), r['name_en']) for r in csv.DictReader((e.H/'CONTROL_POINTS.csv').open(encoding='utf-8-sig')) if 'axis' in r['axis_group']]
    def fit(p):
        mx, my = sum(q[1] for q in p)/len(p), sum(q[2] for q in p)/len(p); a, b, d = sum((q[1]-mx)**2 for q in p), sum((q[1]-mx)*(q[2]-my) for q in p), sum((q[2]-my)**2 for q in p)
        t = .5*math.atan2(2*b, a-d); ang = (90-math.degrees(t)) % 180; ang = ang-180 if ang > 90 else ang; r = max(abs(-(q[1]-mx)*math.sin(t)+(q[2]-my)*math.cos(t)) for q in p); return -ang, r
    for n, p in (('whole axis', pts), ('palace only', [q for q in pts if 'palace' in q[0]]), ('south of Wumen', [q for q in pts if q[2] < -500]), ('north of Shenwumen', [q for q in pts if q[2] > 450])): print('  %-20s %2d points: %.2f, largest offset %.1f m' % (n, len(p), *fit(p)))
    for z, n in ((s.SB, 'Zhengyangmen'), (s.OB, 'Yongdingmen'), (1640, 'north street')): print(f'  x at {n}:', {t: round(C[0]+(z-C[1])*math.tan(math.radians(t)), 1) for t in (2.17, 2.2, 2.5)})
    print('  one block sideways every', {t: round(1/math.tan(math.radians(t)), 1) for t in (2.17, 2.2, 2.5)}, 'blocks')
def transform():
    print('== candidate C, independent check with complex numbers'); r = cmath.exp(-1j*math.radians(TH)); worst = 0; ring = []
    for u, v in ((0, 0), (1200, 0), (1200, 1550), (0, 1550), (600, 1550), (598, 919)):
        w = complex(*C)+complex(u-600, v-775)*r; p = e.place(C, u, v); worst = max(worst, abs(w-complex(*p))); ring.append((w.real, w.imag))
    q = ring[:4]; area = abs(sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(q, q[1:]+q[:1])))/2; b = e.box(q); mo = e.box(MOAT)
    print(f'  theta {TH}; largest difference {worst:.1e}; area {area:.0f} (1200 x 1550 = {1200*1550}); world centre {(C[0]+e.OX, C[1]+e.OZ)}')
    print(f'  bounding box local x {b[0]:.1f}..{b[1]:.1f} z {b[2]:.1f}..{b[3]:.1f}; with moat x {mo[0]:.1f}..{mo[1]:.1f} z {mo[2]:.1f}..{mo[3]:.1f}; Shenwumen is {"west" if e.place(C, 600, 0)[0] < e.place(C, 600, 1550)[0] else "EAST"} of Wumen')
def market():
    print('== 1 Qianmen avenue and the old market ward, parcel', MARKET); a = (MARKET[1]-MARKET[0])*(MARKET[3]-MARKET[2]); x0, x1 = s.ax(MARKET[2]), s.ax(MARKET[3])
    for w in (21, 41, 48, 64): t = e.clip(s.strip(MARKET[2], MARKET[3], w), MARKET); print(f'  width {w}: takes {t:.0f} blocks2 ({100*t/a:.1f}%); west part {x0-w/2-MARKET[0]:.0f}..{x1-w/2-MARKET[0]:.0f}, east part {MARKET[1]-x1-w/2:.0f}..{MARKET[1]-x0-w/2:.0f} blocks')
    print(f'  axis x {x0:.0f} at z {MARKET[2]}, {x1:.0f} at z {MARKET[3]}; old lane is straight at x 2500; crossing of the market street (z 6050) at x {s.ax(6050):.0f}')
def routes():
    print('== 2, 3, 7 street sketches, with ADR-016 and ADR-017 applied')
    check('West street from Xuanwumen', *ROUTES['West street from Xuanwumen'], {'Xuanwumen', 'Inner City wall S'}); check('East street from Chongwenmen', *ROUTES['East street from Chongwenmen'], {'Chongwenmen', 'Inner City wall S'}); check('North street, replaces the north ring', *ROUTES['North street, replaces the north ring'], set())
    old = 4440-560; ring = length([(560, 3465), (1285, 3465), (1285, 1640), (4400, 1640), (4400, 3465), (4440, 3465)]); print(f'  old north ring {old} blocks; the way round the Imperial City {ring:.0f} blocks ({ring/old:.1f} times)')
    x, z = zip(*MOAT); ic = 3271-1325; print(f'  old ring row z 3465 inside the Imperial City line: {ic} blocks; usable stubs x 600..1325 and 3271..4450')
    print('  gaps: Administration to wall', 5483-m.LEG['district_admin'][3], '| Hall to wall', 5483-m.LEG['great_imperial_history_hall'][3], '| Military to Imperial City line', 1640-m.LEG['district_military'][1], '| Imperial City line to Garden', GARDEN[0]-3130, '| Garden to east wall', 4450-GARDEN[1])
    cp = e.CP; n0, s0 = (cp['德胜门'][1]+cp['安定门'][1])/2, (cp['宣武门'][1]+cp['崇文门'][1]+cp['正阳门'][1])/3; w0, e0 = (cp['西直门'][0]+cp['阜成门'][0])/2, (cp['东直门'][0]+cp['朝阳门'][0])/2
    fz = lambda n: 1400+(n0-n)/(n0-s0)*(s.SB-1400); fx = lambda x: 600+(x-w0)/(e0-w0)*3850
    print('  missing Inner City gates by map proportion, about +-110 blocks:', {'Xizhimen': ('W', round(fz(cp['西直门'][1]))), 'Fuchengmen': ('W', round(fz(cp['阜成门'][1]))), 'Dongzhimen': ('E', round(fz(cp['东直门'][1]))), 'Chaoyangmen': ('E', round(fz(cp['朝阳门'][1]))), 'Deshengmen': ('N', round(fx(cp['德胜门'][0]))), 'Andingmen': ('N', round(fx(cp['安定门'][0])))})
    print('  same rule for the placed gates: Xuanwumen x', round(fx(cp['宣武门'][0])), 'Chongwenmen x', round(fx(cp['崇文门'][0])))
def meridian():
    print('== 4 Meridian connector and south approach'); f = s.PLAZA['Forecourt inside Zhengyangmen']; q = c.seg_poly((2500, 5462), (2500, 5399), 3.5); print('  connector z 5399..5462 lies inside the new forecourt:', c.sat(q, f), '; ends at the archived gate')
    print('  south approach x 2489.5..2510.5; new avenue at z 6600 x', round(s.ax(6600)-20.5, 1), '..', round(s.ax(6600)+20.5, 1), '; at z 5519 x', round(s.ax(5519)-20.5, 1), '..', round(s.ax(5519)+20.5, 1), '; Zhengyangmen gate x', [round(v) for v in s.GATES['Zhengyangmen'][:2]])
def imperial_east():
    x = max(p[0] for p in MOAT); g = min(c.dist(MOAT, c.corners(GARDEN)), 999); print(f'== 5 Imperial City east wall: moat outer corner x {x:.1f}, garden x {GARDEN[0]}, clear gap {g:.1f}')
    for t in (5, 7, 9, 11): print(f'  wall {t} thick in the middle leaves {(g-t)/2:.1f} on each side')
    print(f'  wall east of the garden: free strip to the Inner City wall {4450-GARDEN[1]}; wall 9 + street 24 + ring road 9 leaves {4450-GARDEN[1]-9-24-9}')
def altars():
    k = (s.OB-s.SB)/(5078.8-1956.0); zz = lambda n: s.SB+(-1956.0-n)*k; ex = lambda n: 69.9+(-1956.0-n)*(197.9-69.9)/(5078.8-1956.0)      # OSM way 24824550 (park), 43921139, 237696580, 587608667, read 2026-12-23
    print(f'== 6 altars at the Outer City depth scale {k:.3f} blocks per metre (modern park outline, not the 1790 wall)')
    w, ea, so, no = 286, 2000, -4872, -3331; mid = (so+no)/2; b = [s.ax(zz(mid))+(w-ex(mid))*k, s.ax(zz(mid))+(ea-ex(mid))*k, zz(no), zz(so)]; print('  Temple of Heaven box', [round(v) for v in b], f'= {b[1]-b[0]:.0f} x {b[3]-b[2]:.0f}; reserved now', s.RITUAL['Temple of Heaven zone'])
    for n, x, y in (('Hall of Prayer', 1351, -3840), ('Circular Mound', 1379, -4580), ('Altar of Agriculture', -476, -4573)): print(f'  {n}: x {s.ax(zz(y))+(x-ex(y))*k:.0f} z {zz(y):.0f}')
    print('  overlaps of the proportional box:', {n: round(e.clip(s.box(p) if isinstance(p, tuple) else p, tuple(b))) for n, p in KEPT.items() if c.sat(p, s.box(tuple(b)))}, '; south ring road z 6535 crosses it:', b[2] < 6535 < b[3])
    fit = (b[0], b[1], 6401+32, s.OB-32); print(f'  largest depth that keeps 32 from the wards and the wall: {fit[3]-fit[2]} of {b[3]-b[2]:.0f} ({100*(fit[3]-fit[2])/(b[3]-b[2]):.0f}%); now {7180-6640} ({100*540/(b[3]-b[2]):.0f}%)')
def walls():
    print('== 8 new city walls, solid volume at height 37, gates and towers not subtracted'); inner, outer = 2*(3850+4083), 2*1767+4140
    for ti, to in ((11, 11), (17, 13), (24, 16)): vi, vo = (inner+4*ti)*ti*37, (outer+2*to)*to*37; print(f'  inner {ti}, outer {to}: inner {vi/1e6:.1f} + outer {vo/1e6:.1f} = {(vi+vo)/1e6:.1f} million blocks; height to thickness {37/ti:.1f} and {37/to:.1f}')
    print('  a wall with 5-block walk and two 2-block parapets needs at least 9; blueprint 01 uses 11')
def water():
    print('== 9 water sketches at one level, Y 62'); 
    for n, (l, w) in CANALS.items(): check(n, l, w, {'palace and moat', 'Inner City wall E', 'Inner City wall W', 'Xiyuan lakes'})
    for n, (l, w) in CANALS.items(): print(f'  {n} meets streets:', [r for r, (rl, rw) in ROUTES.items() if any(c.sat(a, b) for a in segs(l, w) for b in segs(rl, rw))], '; old routes:', [i for i, ps in s.routes() if any(c.sat(a, b) for a in segs(l, w) for b in ps)])
    river = [p for i, ps in s.routes() if 'east_river' in i for p in ps]; a, b = segs(*CANALS['Outfall canal, moat to east river']), segs(*CANALS['Inlet canal, west edge to lakes']); print('  joined: canal to moat', c.sat(a[0], MOAT), '| canal to river', any(c.sat(a[-1], p) for p in river), '| canal to lakes', c.sat(b[-1], s.box(c.ZONES['Xiyuan lakes'])), '| lakes to moat', c.sat(MOAT, s.box(c.ZONES['Xiyuan lakes'])))
    print('  moat ring: closed, no inlet or outlet recorded; moat south edge z', round(max(p[1] for p in MOAT)), '; Vault to moat', round(c.dist(MOAT, c.corners(VAULT)), 1), '; Vault to outfall canal', round(min(c.dist(p, c.corners(VAULT)) for p in segs(*CANALS['Outfall canal, moat to east river'])), 1))
def levels():
    print('== 10 levels: ground 64, open water 62, groundwater reference 58, river bed 54..59, world bottom -64')
    for n, f, r in (('Moat or canal bed', 57, None), ('History Hall basement', 52, None), ('Vault V0 floor', 49, 64), ('Vault V1 floor', 29, None), ('Vault V2 floor', -1, None), ('Vault V3 floor', -56, None)): print(f'  {n}: Y {f}; below open water {62-f}, below groundwater {58-f}, above world bottom {f+64}' + (f'; ground cover above roof {64-r}' if r else ''))
    print('  new complex under the 16-block rule: lowest floor Y', -64+16, '; roof kept 5 below the canal bed gives top Y 52 and', 52+48, 'layers')
    fc = m.LEG['legacy_forbidden_city']; print('  land freed by ADR-016 with 32 inside each edge:', (fc[0]+32, fc[1]-32, fc[2]+32, fc[3]-32), '=', fc[1]-fc[0]-64, 'x', fc[3]-fc[2]-64)
def svg(path):
    import candidate_c_blueprint as bp
    d = bp.Sheet(0, 900, 5000, 7500, .17, 380, 'Usulan jalan, air, dan altar (PROPOSED)', 'Sketsa untuk ditinjau · koordinat lokal kota · bukan keputusan kanonis dan bukan izin bangun'); d.grid(500)
    for n, b, k in s.ZONES: d.box(b, fill={'inner_city': '#f3ead2', 'outer_city': '#f0dfd2'}.get(n, '#eaf0e7'), stroke='#aaa28f', w=.8)
    d.poly(c.IMPERIAL, '#ecdcae', '#8a6a2a', 1.5); d.poly(MOAT, '#a9cbdc', '#4b7f98', .8); d.poly(e.ring(C), '#c65a3f', '#5c2117', 1.2)
    for b in s.PLAZA.values(): d.poly(b, '#fff7df', '#b8860b', 1)
    for k, b in c.ZONES.items(): d.box(b, fill='#a9cbdc' if 'lake' in k or k == 'Nanhai' else '#cfe0c0', stroke='#6c8a66', w=.6)
    for k, b in m.LEG.items():
        if k != 'legacy_forbidden_city': d.box(b, fill='#777', stroke='#666', w=1, dash='5 3', op=.14)
    d.box((2610, 3580, 6261, 7133), fill='#b9d1a8', stroke='#2f7d3b', w=1.2, dash='6 3', op=.55); d.box(s.RITUAL['Altar of Agriculture zone'], fill='#b9d1a8', stroke='#2f7d3b', w=1.2, dash='6 3', op=.55)
    for i, ps in s.routes():
        for p in ps: d.poly(p, '#a9cbdc' if 'river' in i or 'canal' in i else '#b9b3a4', '#888', .3)
    for l, w in CANALS.values(): [d.poly(p, '#2f7fa8', '#1f5068', .8) for p in segs(l, w)]
    for l, w in ROUTES.values(): [d.poly(p, '#7a2fa0', '#4a1766', .8) for p in segs(l, w)]
    for b in s.WALLS.values(): d.box(b, fill='#6b5836', stroke='#6b5836', w=1)
    for b in s.GATES.values(): d.box(b, fill='#a5442f', stroke='#5c2117', w=1)
    for x, z, t in ((2378, 3050, 'ISTANA'), (1150, 4120, 'Militer'), (1150, 5010, 'Administrasi'), (3800, 5010, 'History Hall lama'), (3750, 4020, 'Taman Timur'), (2170, 6050, 'Pasar'), (1250, 6050, 'Permukiman B'), (3750, 6050, 'Permukiman T'), (1925, 6920, 'Altar Pertanian'), (3095, 6720, 'Temple of Heaven'), (3095, 6830, '(proporsi peta)'), (2500, 4110, 'Vault lama')): d.text(x, z, t, 10, '#fff' if t == 'ISTANA' else '#333', bold=t == 'ISTANA')
    x = 50+5000*d.f+25; y = 95; d.raw(x, y, 'Keterangan', 13, bold=True)
    for f, k, t in (('#7a2fa0', '#4a1766', 'Jalan usulan, lebar 24'), ('#2f7fa8', '#1f5068', 'Kanal usulan, lebar 13'), ('#b9b3a4', '#888', 'Jalan lama yang masih tercatat'), ('#6b5836', '#6b5836', 'Tembok kota usulan'), ('#a5442f', '#5c2117', 'Gerbang usulan'), ('#ddd', '#666', 'Situs lama yang dipertahankan'), ('#b9d1a8', '#2f7d3b', 'Kawasan altar, perkiraan')): y += 20; d.o.append(f'<rect x="{x}" y="{y-10}" width="16" height="11" fill="{f}" stroke="{k}"/>'); d.raw(x+23, y, t, 11)
    y += 34; d.raw(x, y, 'Situs yang diarsipkan ADR-016/017', 11); d.raw(x, y+16, 'tidak digambar.', 11); bp.north(d, x+320, 95); d.save(path)
if __name__ == '__main__':
    transform(); axis(); market(); routes(); meridian(); imperial_east(); altars(); walls(); water(); levels()
    if '--svg' in sys.argv: svg(sys.argv[sys.argv.index('--svg')+1])
