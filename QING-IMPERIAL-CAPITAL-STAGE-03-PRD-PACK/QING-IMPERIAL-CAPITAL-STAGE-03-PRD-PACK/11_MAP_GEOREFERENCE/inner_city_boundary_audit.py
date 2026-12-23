#!/usr/bin/env python3
"""ADR-015 audit: Inner City south boundary at local Z 5483 against Z 4550, under one rule and the ADR-005 axis (2.2 degrees).
PROPOSED study. Reads canonical data, never writes it. Usage: inner_city_boundary_audit.py [--zones FILE] [--gates FILE] [--svg FOLDER]
Rule: the boundary line is the inner (north) face of the south wall; wall and gates stand south of it."""
import csv, math, sys
from pathlib import Path
if '--theta' not in sys.argv: sys.argv += ['--theta', '2.2']                       # ADR-005
import open_conflicts_study as o
s, c, m, e, C = o.s, o.c, o.m, o.e, o.C; ax, box, strip = s.ax, s.box, s.strip; GD = c.GATE[1]; TI, TO, GAP = 24, 16, 32
ARCH = {k: p for k, p in o.L.items() if k in o.ARCHIVED}; WU = e.box(m.rect(C, *m.WUMEN))[3]
# Uno Takao 2008, on-site survey, stated planar error 5 to 10 m (metres)
UNO = dict(inner_axis=5382.816, inner_south=6610.247, inner_gates=(6683.481, 6692.492), outer_axis=3182.433, outer_south=7869.730, outer_gates=7941.289, xuan_chong=3784.630, altars=1860.745)
# building outlines, OpenStreetMap, metres north of 39.9168: south face of the northern building, north face of the southern one
REAL = {'Wumen - Duanmen': 287.8, "Duanmen - Tian'anmen": 145.8, "Tian'anmen - Zhengyangmen": 875.3, 'Zhengyangmen - Yongdingmen': 3097.0}
class Plan:
    def __init__(p, name, SB, OB, tian, plaza):
        p.name, p.SB, p.OB = name, SB, OB; on = lambda z0, d, w: (ax(z0+d/2)-w/2, ax(z0+d/2)+w/2, z0, z0+d); T = tian+GD; p.T = T
        p.zones = [('Perluasan Utara', (100, 4900, 100, 1400)), ('Inner City', (600, 4450, 1400, SB)), ('Perluasan Barat', (100, 600, 1400, SB)), ('Perluasan Timur', (4450, 4900, 1400, SB)), ('Outer City', (400, 4540, SB, OB)), ('Penghubung Barat', (100, 400, SB, OB)), ('Penghubung Timur', (4540, 4900, SB, OB)), ('Perluasan Selatan', (100, 4900, OB, 9900))]
        p.walls = {'Inner City utara': (576, 4474, 1376, 1400), 'Inner City barat': (576, 600, 1400, SB), 'Inner City timur': (4450, 4474, 1400, SB), 'Inner City selatan': (384, 4556, SB, SB+TI), 'Outer City barat': (384, 400, SB+TI, OB+TO), 'Outer City timur': (4540, 4556, SB+TI, OB+TO), 'Outer City selatan': (400, 4540, OB, OB+TO)}
        p.gates = {'Duanmen': on(4253, GD, c.GATE[0]), "Tian'anmen": on(tian, GD, c.GATE[0]), 'Zhengyangmen': on(SB, 36, 176), 'Xuanwumen': (1406, 1526, SB, SB+36), 'Chongwenmen': (3524, 3644, SB, SB+36), 'Yongdingmen': on(OB, 30, 100)}; p.plaza = {}
        if plaza: q, a = round(T+.69*(SB-T)), round(T+.14*(SB-T)); p.gates['Daqingmen'] = on(q, 20, 60); p.plaza = {'Plaza T, lengan': strip(T, a, 365), 'Plaza T, batang': strip(a, q, 110), 'Halaman Zhengyangmen': strip(q+20, SB, 300)}; p.marks = (T, a, q)
        else: p.plaza = {'Halaman Zhengyangmen': strip(T, SB, 300)}; p.marks = (T,)
        p.plaza['Jalan Qianmen'] = strip(SB+36, OB, 41); k = (OB-SB)/(5078.8-1956.0); zz = lambda n: SB+(-1956.0-n)*k; ex = lambda n: 69.9+(-1956.0-n)*(197.9-69.9)/(5078.8-1956.0); X = lambda x, n: ax(zz(n))+(x-ex(n))*k
        p.altars = {'Kawasan Temple of Heaven': (X(286, -4101), X(2000, -4101), zz(-3331), zz(-4872))}; p.altar_points = {n: (X(x, y), zz(y)) for n, x, y in (('Hall of Prayer', 1351, -3840), ('Circular Mound', 1379, -4580), ('Altar of Agriculture', -476, -4573))}
        p.new = {**p.walls, **p.gates, **p.plaza, 'istana dan parit': e.ring(C, c.BAND), 'Wumen': m.rect(C, *m.WUMEN)}
    def clash(p, old): return [(a, b) for a, q in {**p.new, **p.altars}.items() for b, r in old.items() if c.sat(box(q), r)]
    def near(p, old): return sorted((round(c.dist(box(q), r), 1), a, b) for a, q in p.new.items() for b, r in old.items() if 0 < c.dist(box(q), r) < GAP-.05)
    def roads(p):
        out = []
        for i, ps in s.routes():
            for n, w in p.walls.items():
                if any(c.sat(box(w), q) for q in ps): out.append((i, n))
        return out
A = Plan('Z 5483', 5483, 7250, 4416, True); B = Plan('Z 4550', 4550, 6317, 4380, False); area = lambda b: (b[1]-b[0])*(b[3]-b[2]); poly = lambda p: abs(sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(p, p[1:]+p[:1])))/2
def definition():
    print('== definition: +X east, +Z south, north -Z; bounds min-inclusive, max-exclusive; world = x + 21500, z - 5000'); print(f'  axis angle {e.THETA} (ADR-005); palace centre {C}')
    for p in (A, B): b = dict(p.zones)['Inner City']; print(f'  {p.name}: last Inner City row {p.SB-1}, first row of the wall {p.SB}, wall {p.SB}..{p.SB+TI}, gates {p.SB}..{p.SB+36}; world z {p.SB-5000}; corners world ({b[0]+21500}, {b[2]-5000}) ({b[1]+21500}, {b[2]-5000}) ({b[1]+21500}, {b[3]-5000}) ({b[0]+21500}, {b[3]-5000})')
    print('  origin of 5483: south edge of the old Administration, old palace and History Hall parcels', m.LEG['district_admin'][3], m.LEG['legacy_forbidden_city'][3], m.LEG['great_imperial_history_hall'][3], '+ 32 =', m.LEG['district_admin'][3]+32)
def ceremony(path):
    rows = []
    for p in (A, B):
        print(f'== ceremonial route, {p.name}'); g = p.gates; names = ['Duanmen', "Tian'anmen"]+(['Daqingmen'] if 'Daqingmen' in g else [])+['Zhengyangmen', 'Yongdingmen']; prev, z0 = 'Wumen', WU
        for n in names:
            b = g[n]; cx, cz = (b[0]+b[1])/2, (b[2]+b[3])/2; print(f'  {prev} - {n}: open {b[2]-z0:.0f}; {n} centre ({math.floor(cx+.5)}, {math.floor(cz+.5)}) x {b[0]:.0f}..{b[1]:.0f} z {b[2]:.0f}..{b[3]:.0f}; off axis {cx-ax(cz):+.2f}'); prev, z0 = n, b[3]
        for n, b in g.items(): cx, cz = math.floor((b[0]+b[1])/2+.5), math.floor((b[2]+b[3])/2+.5); rows.append([p.name, n, cx, cz, cx+21500, cz-5000, round(b[1]-b[0]), round(b[3]-b[2]), 'on axis' if n not in ('Xuanwumen', 'Chongwenmen') else 'city grid', 'PROPOSED'])
        t = g["Tian'anmen"][3]; seg = {'Wumen - Duanmen': g['Duanmen'][2]-WU, "Duanmen - Tian'anmen": g["Tian'anmen"][2]-g['Duanmen'][3], "Tian'anmen - Zhengyangmen": p.SB-t, 'Zhengyangmen - Yongdingmen': p.OB-p.SB-36}
        print('  scale, blocks per metre:', {k: round(v/REAL[k], 2) for k, v in seg.items()}, '; Shenwumen to north wall', round((2259-1400)/(3427-470.5), 2)); print('  plaza parts:', {k: f'{b[1][0]-b[0][0]:.0f} x {b[2][1]-b[0][1]:.0f}' for k, b in p.plaza.items()}, f'; open ground north of the wall {sum(poly(b) for k, b in p.plaza.items() if k != "Jalan Qianmen"):.0f} blocks2; Wumen to boundary {p.SB-WU:.0f} blocks, {(p.SB-WU)/4.317/60:.1f} min walk')
    g = A.gates['Zhengyangmen']; print('  barbican: arrow tower south face to gate south face about 141 m; at 0.57 =', round(141*.57), 'at 1.6 =', round(141*1.6), 'blocks; room to old cross avenue', round(5613.5-g[3]), ', to the Market ward', 5700-g[3]); print('  old south approach x 2489.5..2510.5 against a 41-wide opening', [round(ax(5501)+v, 1) for v in (-20.5, 20.5)])
    if path:
        with open(path, 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow('alternative,gate,local_x,local_z,world_x,world_z,width_x,depth_z,placement,status'.split(',')); w.writerows(rows)
def zones(path):
    out = []; river = [q for i, ps in s.routes() if 'east_river' in i for q in ps]
    for p in (A, B):
        tot = 0; print(f'== zones, {p.name}')
        for n, b in p.zones:
            a = area(b); tot += a; w = sum(e.clip(box(q), b) for q in p.walls.values()); r = sum(e.clip(q, b) for q in river); out.append([p.name, n, *b, b[1]-b[0], b[3]-b[2], a, round(w), b[0]+21500, b[1]+21500, b[2]-5000, b[3]-5000, 'PROPOSED']); print(f'  {n:18} x {b[0]}..{b[1]} z {b[2]}..{b[3]} {b[1]-b[0]} x {b[3]-b[2]} = {a:,}; walls take {w:,.0f}; river corridor {100*r/a:.0f}%')
        ov = [(x[0], y[0]) for i, x in enumerate(p.zones) for y in p.zones[i+1:] if max(x[1][0], y[1][0]) < min(x[1][1], y[1][1]) and max(x[1][2], y[1][2]) < min(x[1][3], y[1][3])]
        inn = dict(p.zones)['Inner City']; out_ = dict(p.zones)['Outer City']; keep = {k: q for k, q in o.KEPT.items()}; used = lambda z: sum(e.clip(q, z) for q in keep.values()); pal = poly(e.ring(C, c.BAND)); pl = sum(e.clip(q, inn) for q in p.plaza.values())
        print(f'  total {tot:,}, margin {5000*10000-tot:,}, overlaps {ov or "none"}; Inner City: palace and moat {100*pal/area(inn):.0f}%, kept old sites {100*used(inn)/area(inn):.0f}%, ceremonial ground {100*pl/area(inn):.1f}%; Outer City: kept old sites {100*used(out_)/area(out_):.0f}%'); d, od = p.SB-1400, p.OB-p.SB
        print(f'  proportions: Inner width/depth {3850/d:.2f} (Uno {sum(UNO["inner_gates"])/2/UNO["inner_axis"]:.2f}); palace centre from north {(C[1]-1400)/d:.2f} (survey {(3427+10.5)/UNO["inner_axis"]:.2f}); Outer/Inner depth {od/d:.2f} ({UNO["outer_axis"]/UNO["inner_axis"]:.2f}); Outer/Inner width {4140/3850:.2f} ({UNO["outer_gates"]/(sum(UNO["inner_gates"])/2):.2f}); Outer width/depth {4140/od:.2f} ({UNO["outer_gates"]/UNO["outer_axis"]:.2f})')
        print(f'  wall lengths: Inner {2*(3850+d):,}, Outer three sides {2*od+4140:,}; districts cut by a zone line:', [k for k, q in keep.items() if sum(1 for _, z in p.zones if e.clip(q, z) > 0) > 1] or 'none')
        print('  gates placed on walls: Inner south 3, Inner north 0, west 0, east 0, Outer south 1, Outer west 0, east 0; so the only way from Inner City to the Northern Expansion runs through Outer City and around')
    print('  side gates, 2191 blocks apart if the surveyed 3,785 m follows the width scale', round(UNO['xuan_chong']*3850/6650), '; drawn', 3584-1466)
    if path:
        with open(path, 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow('alternative,zone,x_min,x_max_exclusive,z_min,z_max_exclusive,width_x,length_z,area_blocks2,area_under_walls,world_x_min,world_x_max_exclusive,world_z_min,world_z_max_exclusive,status'.split(',')); w.writerows(out)
def conflicts():
    for p in (B, A):
        for lab, old in (('before archiving', o.L), ('after ADR-016/017', o.KEPT)): r = p.clash(old); print(f'== overlaps, {p.name}, {lab}: {len(r)}'); [print(f'    {a} x {b.replace("parcel ", "")}') for a, b in r]
        print(f'  closer than 32 after archiving:', p.near(o.KEPT) or 'none'); print('  old roads that cross a wall:', p.roads()); print('  altars:', {k: [round(v) for v in b] for k, b in p.altars.items()}, {k: (round(x), round(z)) for k, (x, z) in p.altar_points.items()})
        for n, (l, w) in o.CANALS.items(): q = o.segs(l, w); print(f'  {n}: walls crossed', [k for k, b in p.walls.items() if any(c.sat(x, box(b)) for x in q)], '; gates', [k for k, b in p.gates.items() if any(c.sat(x, box(b)) for x in q)] or 'none', '; to the south wall', round(min(c.dist(x, box(p.walls['Inner City selatan'])) for x in q)))
def window():
    print('== where can the south boundary go? wall 24, gates 36 deep, old sites of ADR-016/017 archived'); ok = {}
    cross = [q for i, ps in s.routes() if 'south_cross_avenue' in i for q in ps]
    for z in range(4300, 5701):
        T = 4380+GD if z < 4600 else 4416+GD; el = [(384, 4556, z, z+TI), (ax(z+18)-88, ax(z+18)+88, z, z+36), (1406, 1526, z, z+36), (3524, 3644, z, z+36)]; d = min(c.dist(box(b), q) for b in el for q in o.KEPT.values()); hit = any(c.sat(box(b), q) for b in el for q in o.KEPT.values()); road = any(c.sat(box(b), q) for b in el for q in cross)
        ok[z] = (not hit and z-T >= 0, d >= GAP and z-T >= GAP and not hit, road)
    def runs(f):
        r = []; 
        for z in ok:
            if f(ok[z]): r[-1:] = [(r[-1][0], z)] if r and r[-1][1] == z-1 else r[-1:]+[(z, z)]
        return r
    print('  no overlap:', runs(lambda v: v[0])); print('  32 blocks from every kept site and gate:', runs(lambda v: v[1])); print('  same, and gates clear of the old cross avenue:', runs(lambda v: v[1] and not v[2]))
def variants():
    print('== best northern line and a line for the day the old parcels move (illustration only)')
    for n, SB, ti, pl in (('Z 4514, north of the old parcels', 4514, 4380, False), ('Z 4977, plaza at the city scale 0.57', 4977, 4416, True)):
        p = Plan(n, SB, SB+1767, ti, pl); print(f'  {n}: plaza Tian\'anmen to boundary {SB-p.T:.0f}; Inner width/depth {3850/(SB-1400):.2f}; palace from north {(C[1]-1400)/(SB-1400):.2f}; closer than 32 {[x for x in p.near(o.KEPT)][:3]}; overlaps {[(a, b.replace("parcel ", "")) for a, b in p.clash(o.KEPT)]}')
def uncertainty():
    print('== map and survey uncertainty on the city scale'); k = (7250-5483)/UNO['outer_axis']; print(f'  Outer City depth scale {k:.3f} blocks per metre; width scale {3850/6688:.3f}'); print('  in blocks: survey 10 m =', round(10*.57), '; gate proxies 150 m =', round(150*.57), '; map A 142 m =', round(142*.57), '; map B 217 m =', round(217*.57))
    for n, d in (('depth from the width scale and the surveyed ratio', 3850/(sum(UNO['inner_gates'])/2/UNO['inner_axis'])),): print(f'  {n}: Inner City depth {d:.0f}, so the south line would be Z {1400+d:.0f} with the north line kept')
    f = (3427+10.5)/UNO['inner_axis']; print(f'  palace at the surveyed {f:.2f} from the north: with the north line at 1400 the south line would be Z {1400+(C[1]-1400)/f:.0f}; with the south line at 5483 the north line would be Z {(C[1]-f*5483)/(1-f):.0f}')
def panel(p, X0, Y0, k, z0, z1, big):
    t = []; P = lambda x, z: (X0+x*k, Y0+(z-z0)*k)
    def poly_(q, f, st='none', w=1, d='', op=1): t.append('<polygon points="' + ' '.join('%.1f,%.1f' % P(*v) for v in box(q)) + f'" fill="{f}" fill-opacity="{op}" stroke="{st}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else '') + '/>')
    def txt(x, z, v, sz=11, col='#222', a='middle', b=False, dx=0, dy=0): u = P(x, z); t.append(f'<text x="{u[0]+dx:.1f}" y="{u[1]+dy:.1f}" font-size="{sz}" fill="{col}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>')
    F = {'Inner City': '#f3ead2', 'Outer City': '#f0dcce'}; cut = lambda b: (b[0], b[1], max(b[2], z0), min(b[3], z1))
    for n, b in p.zones: poly_(cut(b), F.get(n, '#e6eee2'), '#a9a28e', .8)
    poly_(c.IMPERIAL, '#ecdcae', '#a5852f', 1.2); poly_(e.ring(C, c.BAND), '#a9cbdc', '#4b7f98', .7); poly_(e.ring(C), '#c9684d', '#5c2117', 1)
    for i, ps in s.routes():
        if 'river' in i:
            for q in ps:
                r = [(min(max(v[0], 0), 5000), min(max(v[1], z0), z1)) for v in q]; poly_(r, '#a9cbdc', 'none')
    for n, b in m.LEG.items():
        if n != 'legacy_forbidden_city': poly_(b, '#8b8b8b', '#666', 1, '4 3', .22)
    for q in p.altars.values(): poly_(q, '#9cc08c', '#2f7d3b', 1, '5 3', .4)
    for n, q in p.plaza.items(): poly_(q, '#fffaf0', '#b8860b', .9)
    for b in p.walls.values(): poly_(b, '#5f4d2e', '#5f4d2e', 1.6)
    for b in p.gates.values(): poly_(b, '#a5442f', '#5c2117', 1)
    poly_(m.rect(C, *m.WUMEN), '#a5442f', '#5c2117', 1); return t, P, txt
HEAD = lambda W, Hh, a, b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}" font-family="sans-serif"><rect width="{W}" height="{Hh}" fill="#fff"/><text x="40" y="34" font-size="20" font-weight="bold" fill="#222">{a}</text><text x="40" y="54" font-size="12" fill="#555">{b}</text>'
fmt = lambda v: f'{v:,.0f}'.replace(',', '.')
def svg(folder):
    folder = Path(folder); k = .1; t, P, tx = panel(A, 70, 90, k, 0, 10000, True); raw = lambda x, y, v, sz=12, col='#222', a='start', b=False: t.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{col}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>')
    t.append(f'<rect x="70" y="90" width="500" height="1000" fill="none" stroke="#222"/>')
    for z in (0, 1400, 5483, 7250, 10000): tx(0, z, str(z), 10, '#555', 'end', dx=-6, dy=4)
    for x in (0, 600, 4450, 5000): tx(x, 0, str(x), 10, '#555', dy=-6)
    for n, x, z, sz in (('PERLUASAN UTARA', 2500, 760, 12), ('INNER CITY', 950, 2700, 11), ('OUTER CITY', 1300, 6800, 12), ('PERLUASAN SELATAN', 2500, 8600, 12), ('ISTANA', 2378, 3060, 11)): tx(x, z, n, sz, '#fff' if n == 'ISTANA' else '#3b3322', b=True)
    for n, x, z in (('Militer', 1150, 4130), ('Administrasi', 1150, 5030), ('History Hall', 3800, 5030), ('Taman Timur', 3750, 4030), ('Pasar', 2150, 6080), ('Permukiman B', 1250, 6080), ('Permukiman T', 3750, 6080), ('Temple of Heaven', 3080, 6780)): tx(x, z, n, 9, '#333')
    u = P(0, 5483); t.append(f'<line x1="70" y1="{u[1]:.1f}" x2="604" y2="{u[1]:.1f}" stroke="#b3261e" stroke-width="1.6" stroke-dasharray="7 4"/>'); raw(608, u[1]+4, 'Z 5483: muka dalam tembok selatan Inner City (dunia Z 483)', 12, '#b3261e', b=True)
    for n, dz in (('Duanmen', -2), ("Tian'anmen", 8), ('Daqingmen', 3), ('Zhengyangmen', 16), ('Yongdingmen', 14)): b = A.gates[n]; v = P(b[1], (b[2]+b[3])/2); t.append(f'<line x1="{v[0]:.1f}" y1="{v[1]:.1f}" x2="604" y2="{v[1]+dz:.1f}" stroke="#5c2117" stroke-width=".6"/>') if n != 'Zhengyangmen' else None; raw(608, v[1]+dz+4 if n != 'Zhengyangmen' else v[1]+20, f'{n}: pusat ({math.floor((b[0]+b[1])/2+.5)}, {math.floor((b[2]+b[3])/2+.5)})', 11, '#5c2117')
    raw(608, 110, 'Zona', 14, b=True); y = 132
    for x, v in ((608, 'Nama'), (760, 'X'), (860, 'Z'), (960, 'Ukuran'), (1080, 'Luas (blok²)')): raw(x, y, v, 11, '#555')
    for n, b in A.zones: y += 19; raw(608, y, n, 12); raw(760, y, f'{b[0]}–{b[1]}'); raw(860, y, f'{b[2]}–{b[3]}'); raw(960, y, f'{fmt(b[1]-b[0])} × {fmt(b[3]-b[2])}'); raw(1080, y, fmt(area(b)))
    y += 24; raw(608, y, 'Total 47.040.000 + margin tepi 2.960.000 = 50.000.000 blok² (5.000 × 10.000)', 11, '#555'); y = 890; raw(608, y, 'Keterangan', 14, b=True)
    for f, st, v in (('#5f4d2e', '#5f4d2e', 'Tembok kota: 24 dan 16 blok, angka kerja'), ('#a5442f', '#5c2117', 'Gerbang usulan'), ('#fffaf0', '#b8860b', 'Plaza dan jalan upacara, poros 2,2°'), ('#d9d9d9', '#666', 'Situs lama yang dipertahankan'), ('#cfe3c6', '#2f7d3b', 'Temple of Heaven, perkiraan proporsional'), ('#a9cbdc', '#4b7f98', 'Parit istana dan Sungai Timur')): y += 21; t.append(f'<rect x="608" y="{y-10}" width="17" height="11" fill="{f}" stroke="{st}"/>'); raw(632, y, v)
    y += 30; raw(608, y, 'Istana lama dan tembok luar lama tidak digambar (diarsipkan ADR-016/017).', 11, '#555'); y += 16; raw(608, y, 'Tembok utara, barat, dan timur belum punya gerbang.', 11, '#b3261e')
    t.append('<path d="M1180 940 L1180 900 M1173 911 L1180 899 L1187 911" stroke="#222" stroke-width="2" fill="none"/>'); raw(1180, 956, 'U', 13, a='middle', b=True)
    (folder/'INNER-CITY-BOUNDARY-TOPDOWN.svg').write_text(HEAD(1240, 1110, 'Batas ibu kota dengan Inner City sampai Z 5483 (PROPOSED)', 'Koordinat lokal kota dalam blok. Dunia = X + 21500, Z − 5000. Bukan keputusan kanonis dan bukan izin bangun.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
    k = .125; z0, z1 = 1200, 7600; T = []; 
    for i, p in enumerate((A, B)):
        X0 = 40+i*690; t, P, tx = panel(p, X0, 118, k, z0, z1, False); T += t; u = P(0, p.SB); T.append(f'<rect x="{X0}" y="118" width="{5000*k}" height="{(z1-z0)*k}" fill="none" stroke="#222"/><line x1="{X0}" y1="{u[1]:.1f}" x2="{X0+5000*k}" y2="{u[1]:.1f}" stroke="#b3261e" stroke-width="1.8" stroke-dasharray="7 4"/>'); t = T
        T.append(f'<text x="{X0}" y="106" font-size="16" font-weight="bold" fill="#222">{"A" if i == 0 else "B"}. Batas selatan {p.name}</text>'); q = []
        f = lambda x, z, v, sz=11, col='#222', b=False: T.append('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="middle"%s>%s</text>' % (*P(x, z), sz, col, ' font-weight="bold"' if b else '', v))
        f(2378, 3060, 'ISTANA', 12, '#fff', True); f(960, 2700, 'INNER CITY', 12, '#3b3322', True); f(*((1200, 6850) if i == 0 else (2030, 5350)), 'OUTER CITY', 12, '#3b3322', True); f(2500, 7510 if i == 0 else 6900, 'PERLUASAN SELATAN', 12, '#3b3322', True)
        for n, x, z in (('Militer', 1150, 4130), ('Administrasi', 1150, 5030), ('History Hall', 3800, 5030), ('Taman Timur', 3750, 4030), ('Pasar', 2150, 6080), ('Permukiman B', 1250, 6080), ('Permukiman T', 3750, 6080), ('Zhengyangmen', 2473, p.SB+(150 if i == 0 else 160)), ('Yongdingmen', 2541, p.OB+150)): f(x, z, n, 10, '#5c2117' if 'men' in n else '#333')
        for a_, b_ in p.clash(o.KEPT):
            if a_ in p.walls:
                w = p.walls[a_]; r = e.box(o.KEPT[b_]); xs, zs = (max(w[0], r[0])+min(w[1], r[1]))/2, (max(w[2], r[2])+min(w[3], r[3]))/2; v = P(xs, zs); T.append(f'<circle cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="11" fill="none" stroke="#b3261e" stroke-width="2.5"/>')
    y = 118+(z1-z0)*k+28; T.append(f'<circle cx="51" cy="{y-4}" r="8" fill="none" stroke="#b3261e" stroke-width="2.5"/>'); rw = lambda x, v, sz=12: T.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="#222">{v}</text>'); rw(68, 'Tembok memotong situs lama yang dipertahankan'); T.append(f'<rect x="400" y="{y-11}" width="17" height="11" fill="#fffaf0" stroke="#b8860b"/>'); rw(424, 'Plaza dan jalan upacara'); T.append(f'<rect x="600" y="{y-11}" width="17" height="11" fill="#cfe3c6" stroke="#2f7d3b"/>'); rw(624, 'Temple of Heaven, perkiraan proporsional'); T.append(f'<rect x="900" y="{y-11}" width="17" height="11" fill="#d9d9d9" stroke="#666"/>'); rw(924, 'Situs lama yang dipertahankan')
    (folder/'INNER-CITY-BOUNDARY-COMPARISON.svg').write_text(HEAD(1395, 985, 'Perbandingan batas selatan Inner City: Z 5483 dan Z 4550 (PROPOSED)', 'Aturan sama untuk keduanya: garis = muka dalam tembok, gerbang di selatan garis, poros 2,2°, Outer City sedalam 1.767 blok.')+''.join(T)+'</svg>\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); arg = lambda n: sys.argv[sys.argv.index(n)+1] if n in sys.argv else None
    definition(); ceremony(arg('--gates')); zones(arg('--zones')); conflicts(); window(); variants(); uncertainty()
    if arg('--svg'): svg(arg('--svg'))
