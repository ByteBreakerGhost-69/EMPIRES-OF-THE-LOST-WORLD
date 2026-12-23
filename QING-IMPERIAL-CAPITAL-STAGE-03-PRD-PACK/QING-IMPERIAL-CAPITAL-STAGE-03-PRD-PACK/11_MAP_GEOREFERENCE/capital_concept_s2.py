#!/usr/bin/env python3
"""Concept check of the capital with the Inner City south boundary at local Z 5483 (PROPOSED, not canonical).
Reads canonical data, never writes it. Usage: capital_concept_s2.py [--theta 2.5] [--out FOLDER]  (FOLDER receives two SVG files and the zone CSV)"""
import csv, json, math, sys
from pathlib import Path
import candidate_c_audit as c
e, m, C = c.e, c.m, c.C; SB, OB, G = 5483, 7250, 32                          # Inner City south boundary, Outer City south boundary, minimum gap
IN, OUT_ = (600, 4450, 1400, SB), (400, 4540, SB, OB)
ZONES = [('northern_expansion', (100, 4900, 100, 1400), 'EXPANDED_CANON'), ('inner_city', IN, 'HISTORICAL_CORE; proportions EXPANDED_CANON'), ('western_expansion', (100, 600, 1400, SB), 'EXPANDED_CANON'), ('eastern_expansion', (4450, 4900, 1400, SB), 'EXPANDED_CANON'),
         ('outer_city', OUT_, 'HISTORICAL_CORE; proportions EXPANDED_CANON'), ('outer_west_connector', (100, 400, SB, OB), 'EXPANDED_CANON'), ('outer_east_connector', (4540, 4900, SB, OB), 'EXPANDED_CANON'), ('southern_expansion', (100, 4900, OB, 9900), 'EXPANDED_CANON')]
WALLS = {'Inner City wall N': (576, 4474, 1376, 1400), 'Inner City wall W': (576, 600, 1376, SB+24), 'Inner City wall E': (4450, 4474, 1376, SB+24), 'Inner City wall S': (384, 4556, SB, SB+24), 'Outer City wall W': (384, 400, SB+24, OB+16), 'Outer City wall E': (4540, 4556, SB+24, OB+16), 'Outer City wall S': (384, 4556, OB, OB+16)}
ax = lambda z: m.axis_x(C, z); T_N = c.TIAN_Z+c.GATE[1]
DQ = round(T_N+.69*(SB-T_N)); ARM = round(T_N+.14*(SB-T_N))                  # Daqingmen and T-plaza read from map A, 1747-76
def on_axis(z0, z1, w): x = ax((z0+z1)/2); return (x-w/2, x+w/2, z0, z1)
GATES = {'Duanmen': c.gate(c.DUAN_Z), "Tian'anmen": c.gate(c.TIAN_Z), 'Daqingmen': on_axis(DQ, DQ+20, 60), 'Zhengyangmen': on_axis(SB, SB+36, 176), 'Xuanwumen': (1466-60, 1466+60, SB, SB+36), 'Chongwenmen': (3584-60, 3584+60, SB, SB+36), 'Yongdingmen': on_axis(OB, OB+30, 100)}
def strip(z0, z1, w): return [(ax(z0)-w/2, z0), (ax(z0)+w/2, z0), (ax(z1)+w/2, z1), (ax(z1)-w/2, z1)]   # follows the tilted axis
PLAZA = {'T-plaza, cross arm': strip(T_N, ARM, 365), 'T-plaza, stem': strip(ARM, DQ, 110), 'Forecourt inside Zhengyangmen': strip(DQ+20, SB, 300), 'Qianmen avenue': strip(SB+36, OB, 41)}
RITUAL = {'Altar of Agriculture zone': (1500, 2350, 6640, 7180), 'Temple of Heaven zone': (2760, 3860, 6640, 7180)}
box = lambda b: b if isinstance(b, list) else c.corners(b)
def legacy():
    L = {'parcel '+k.replace('legacy_', 'old_'): box(b) for k, b in m.LEG.items()}
    L.update({'old outer wall '+k: box(b) for k, b in {'N': (500, 4501, 3400, 3411), 'S': (500, 4501, 6590, 6601), 'W': (500, 511, 3400, 6601), 'E': (4490, 4501, 3400, 6601)}.items()}); return L
def routes():
    net = json.loads((e.ROOT/'INFRASTRUCTURE_NETWORK_MASTER.json').read_text(encoding='utf-8'))
    for r in net['roads_and_trails']+net['waterways']:
        if r['id'].startswith('qing'):
            pts = [(p['x']-e.OX, p['z']-e.OZ) for p in r['polyline']]; w = r.get('clear_width', r.get('floodplain_corridor_width', r.get('channel_width')))
            yield r['id'], [c.seg_poly(p, q, w/2) for p, q in zip(pts, pts[1:])]
def report():
    tot = 0; print('theta', e.THETA, '| zones'); 
    for n, b, k in ZONES: a = (b[1]-b[0])*(b[3]-b[2]); tot += a; print(f'  {n:22} x {b[0]}..{b[1]} z {b[2]}..{b[3]}  {b[1]-b[0]} x {b[3]-b[2]} = {a:,}  {k}')
    ov = [(p[0], q[0]) for i, p in enumerate(ZONES) for q in ZONES[i+1:] if max(p[1][0], q[1][0]) < min(p[1][1], q[1][1]) and max(p[1][2], q[1][2]) < min(p[1][3], q[1][3])]
    print(f'  total {tot:,} (expected {4800*9800:,}); margin {5000*10000-tot:,}; overlaps {ov or "none"}; envelope world x {e.OX}..{e.OX+5000} z {e.OZ}..{e.OZ+10000}')
    print('  old palace, hall and districts per zone:', {k: [n for n, b, _ in ZONES if max(b[0], v[0]) < min(b[1], v[1]) and max(b[2], v[2]) < min(b[3], v[3])] for k, v in m.LEG.items()})
    print('== proportions: Inner width/depth %.2f (map A 1.18, modern 1.22); palace from north %.2f (map A 0.61), from west %.2f (0.50); Outer/Inner depth %.2f (modern 0.57), Outer/Inner width %.2f (map B 1.13)' % (3850/(SB-1400), (C[1]-1400)/(SB-1400), (C[0]-600)/3850, (OB-SB)/(SB-1400), 4140/3850))
    print('== ceremonial route'); wu = e.box(m.rect(C, *m.WUMEN))[3]; stops = [('Wumen', wu, wu)]+[(k, GATES[k][2], GATES[k][3]) for k in ('Duanmen', "Tian'anmen", 'Daqingmen', 'Zhengyangmen', 'Yongdingmen')]
    for p, q in zip(stops, stops[1:]): print(f'  {p[0]} - {q[0]}: open {q[1]-p[2]:.0f} blocks')
    print(f'  Wumen to Zhengyangmen {SB-wu:.0f} blocks, {(SB-wu)/4.317:.0f} s walking; Zhengyangmen to Yongdingmen {OB-SB-36} blocks'); print('  axis x:', {k: round((b[0]+b[1])/2) for k, b in GATES.items()}); [print(f'  {k}: {b[1][0]-b[0][0]:.0f} x {b[2][1]-b[0][1]:.0f}, centre x {(b[0][0]+b[1][0])/2:.0f} at z {b[0][1]:.0f} to {(b[2][0]+b[3][0])/2:.0f} at z {b[2][1]:.0f}') for k, b in PLAZA.items()]
    new = {**WALLS, **GATES, **PLAZA, **RITUAL}; L = legacy(); print('== overlaps with old parcels and old wall')
    for k, b in new.items():
        h = [n for n, p in L.items() if c.sat(box(b), p)]
        if h: print(f'  {k}: {", ".join(h)}')
    print('== closer than 32 without overlap (walls, gates, ritual zones against parcels)')
    for k, b in {**WALLS, **GATES, **RITUAL}.items():
        for n, p in L.items():
            d = c.dist(box(b), p)
            if 0 < d < G: print(f'  {k} - {n}: {d:.0f}')
    print('== old roads and water against new walls, gates and ritual zones')
    for i, ps in routes():
        h = [k for k, b in {**WALLS, **GATES, **RITUAL}.items() if any(c.sat(box(b), p) for p in ps)]
        if h: print(f'  {i}: {", ".join(h)}')
    print('== proposed gates and ritual zones among themselves'); el = {**GATES, **RITUAL}; ks = list(el); r = sorted((c.dist(box(el[a]), box(el[b])), a, b) for i, a in enumerate(ks) for b in ks[i+1:]); print('  closest', [(round(d), a, b) for d, a, b in r[:3]])

def draw(out):
    import candidate_c_blueprint as bp
    def base(s, big):
        for n, b, k in ZONES: s.box(b, fill={'inner_city': '#f0e3c4', 'outer_city': '#ecd3bf'}.get(n, '#e3ebdf'), stroke='#9a937f', w=.8)
        s.poly(c.IMPERIAL, '#e6cf98', '#8a6a2a', 1.5); s.poly(e.ring(C, c.BAND), '#a9cbdc', '#4b7f98', .8); s.poly(e.ring(C), '#c65a3f', '#5c2117', 1.2)
        for k, b in PLAZA.items(): s.poly(b, '#fff7df', '#b8860b', 1)
        for k, b in RITUAL.items(): s.box(b, fill='#b9d1a8', stroke='#54764a', dash='5 3', op=.8)
        for i, ps in routes():
            if 'river' in i: [s.poly(p, '#a9cbdc', '#4b7f98', .5) for p in ps]
        for k, b in m.LEG.items(): col = {m.VAULT: '#7a2fa0', m.GARDEN: '#2f7d3b'}.get(k, '#666'); s.box(b, fill=col, stroke=col, w=1, dash='5 3', op=.1)
        for b in ((500, 511, 3400, 6601), (4490, 4501, 3400, 6601), (500, 4501, 3400, 3411), (500, 4501, 6590, 6601)): s.box(b, fill='#777', stroke='#777', w=.8)
        for k, b in WALLS.items(): s.box(b, fill='#6b5836', stroke='#6b5836', w=1)
        for k, b in GATES.items(): s.box(b, fill='#a5442f', stroke='#5c2117', w=1)
        s.line([(ax(z), z) for z in (150, 9850)], '#b8860b', 1, '8 5')
    s = bp.Sheet(0, 0, 5000, 10000, .118, 420, 'Denah konseptual ibu kota: batas selatan Inner City Z 5483 (PROPOSED)', '5.000 × 10.000 blok · koordinat lokal kota · bukan keputusan kanonis dan bukan izin bangun'); s.grid(1000); base(s, False)
    for x, z, t in ((2500, 750, 'PERLUASAN UTARA'), (1000, 1650, 'INNER CITY'), (1000, 5640, 'OUTER CITY'), (2500, 8600, 'PERLUASAN SELATAN')): s.text(x, z, t, 13, '#3b3322', bold=True)
    s.text(2100, 3000, 'ISTANA', 11, '#fff', bold=True); s.text(1925, 6950, 'Altar Pertanian', 9, '#2f4d27'); s.text(3310, 6950, 'Temple of Heaven', 9, '#2f4d27')
    for k, b in m.LEG.items():
        t = {'great_imperial_history_hall': 'History Hall lama', 'legacy_forbidden_city': 'Forbidden City lama', 'district_admin': 'Administrasi', 'district_military': 'Militer', 'district_market': 'Pasar', 'district_west_residential': 'Permukiman B', 'district_east_residential': 'Permukiman T', m.GARDEN: 'Taman Timur'}.get(k)
        if t: s.text((b[0]+b[1])/2 if k != 'legacy_forbidden_city' else 2130, (b[2]+b[3])/2+40, t, 9, '#444')
    s.text(ax(OB)+90, OB+150, 'Yongdingmen', 10, '#5c2117', 'start', True); s.text(ax(SB)+110, SB+140, 'Zhengyangmen', 10, '#5c2117', 'start', True); s.text(4720, 9500, 'Sungai', 9, '#1f5068')
    x = 50+5000*s.f+25; y = 92; s.raw(x, y, 'Ukuran zona (blok)', 13, bold=True)
    for n, b, k in ZONES: y += 19; s.raw(x, y, f"{n.replace('_', ' ')}: {b[1]-b[0]:,} × {b[3]-b[2]:,}".replace(',', '.'), 11)
    y += 34; s.raw(x, y, 'EXPANDED CANON', 13, bold=True)
    for t in ('Semua zona perluasan', 'Proporsi Inner City 0,94 (peta 1,18–1,22)', 'Istana 0,40 dari utara (peta 0,61–0,64)', 'Outer City lebih dangkal terhadap Inner City', 'Skala istana terhadap kota'): y += 19; s.raw(x, y, '• '+t, 11)
    y += 34; s.raw(x, y, 'Garis dan warna', 13, bold=True)
    for f, k, t in (('#6b5836', '#6b5836', 'Tembok kota usulan'), ('#777', '#777', 'Tembok luar lama (LEGACY)'), ('#eee', '#666', 'Situs lama, garis putus-putus'), ('#fff7df', '#b8860b', 'Plaza dan jalan poros'), ('#b9d1a8', '#54764a', 'Zona ritual, belum ditempatkan')): y += 19; s.o.append(f'<rect x="{x}" y="{y-10}" width="16" height="11" fill="{f}" stroke="{k}"/>'); s.raw(x+23, y, t, 11)
    bp.north(s, x+350, 95); s.save(out/'CAPITAL-CONCEPT-S2-OVERVIEW.svg')
    s = bp.Sheet(700, 3850, 4550, 5750, .27, 330, "Jalur upacara Wumen – Zhengyangmen (PROPOSED)", 'Bentuk T dan letak Daqingmen dibaca dari peta 1747–1776; ukuran adalah skala permainan'); s.grid(250); base(s, True)
    s.poly(m.rect(C, *m.WUMEN), '#a5442f', '#5c2117', 1)
    for k, b in GATES.items():
        if b[2] < 5600: s.text(b[1]+14, b[3]+8 if k != 'Daqingmen' else b[3], k, 10, '#5c2117', 'start', True)
    for t, xx, z in (('Vault lama', 2560, 4110), ('Forbidden City lama', 2090, 4900), ('History Hall lama', 3800, 4950), ('Administrasi', 1150, 4950), ('Militer', 1150, 4150), ('Taman Timur lama', 3750, 4050), ('Pasar lama', 2250, 5735)): s.text(xx, z, t, 10, '#444')
    x = 50+3850*s.f+20; y = 95; s.raw(x, y, 'Ruang terbuka (blok)', 13, bold=True); w = e.box(m.rect(C, *m.WUMEN))[3]; g = GATES
    for t in (f"Wumen – Duanmen: {g['Duanmen'][2]-w:.0f}", f"Duanmen – Tian'anmen: {c.TIAN_Z-g['Duanmen'][3]:.0f}", f"Tian'anmen – Daqingmen: {DQ-T_N:.0f}", f'Daqingmen – Zhengyangmen: {SB-DQ-20:.0f}', '', f'Lengan plaza T: 365 × {ARM-T_N:.0f}', f'Batang plaza T: 110 × {DQ-ARM}'): y += 19; s.raw(x, y, t, 11)
    bp.north(s, x+275, 95); s.save(out/'CAPITAL-CONCEPT-S2-SOUTH-AXIS.svg')
    with (out/'ZONE_LAYOUT_S2_PROPOSED.csv').open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow('zone_id,status,classification,x_min,x_max_exclusive,z_min,z_max_exclusive,area_blocks2'.split(',')); [w.writerow(['qing:zone/'+n, 'PROPOSED', k, *b, (b[1]-b[0])*(b[3]-b[2])]) for n, b, k in ZONES]
if __name__ == '__main__':
    report()
    if '--out' in sys.argv: draw(Path(sys.argv[sys.argv.index('--out')+1]))
