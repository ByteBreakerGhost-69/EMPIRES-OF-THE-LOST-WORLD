#!/usr/bin/env python3
"""ADR-007 final review (PROPOSED): real alignments for the drains of the flood meadows, W24 and W27, and for the missing joint W28 between the two northern meadows.
Every route is checked against buildings, blueprints, canonical roads, walls, canals and ponds with its 5-block upkeep strips. A route that passes is a proposal, not a decision. Usage: routes.py [--out FOLDER]"""
import csv, math, sys
from pathlib import Path
import review_checks as c, clash
v, g, w = c.v, c.g, c.w; WIDE, STRIP, BED, SILL = 21, 5, 58, 62.02; mouth = lambda z: round(w.river_x(z)-15)
ROUTES = {'W24 garis lurus (ditolak)': ('T1', [(2400, 7760), (mouth(7760), 7760)]), 'W24 usulan, selatan B1': ('T1', [(2380, 8100), (2380, 8310), (mouth(8310), 8310)]), 'W27 usulan, petak timur': ('T2', [(4440, 1000), (mouth(1000), 1000)]), 'W28 usulan, petak barat ke petak timur': ('T2', [(3060, 1000), (3320, 1000)])}
NEARBY = 40
def objects():
    o = {('bangunan', k): [b] for k, b in w.fixed().items()}; o.update({('jalan', k.split('/')[1]): b for k, b in clash.roads().items()}); o.update({('tembok', k): [b] for k, b in w.WALLS.items()}); o.update({('kanal', k): w.strips(ch) for k, ch in w.CH.items()}); o.update({('kolam', k): [b[1]] for k, b in w.BASINS.items() if b[1]}); o[('koridor', 'Andingmen, perkiraan')] = [(3190-120, 3190+120, 0, 1400)]; o[('koridor', 'Deshengmen, perkiraan')] = [(1767-120, 1767+120, 0, 1400)]; o[('sungai', 'Sungai Timur')] = [(min(a[0], b[0])-15, max(a[0], b[0])+15, min(a[1], b[1]), max(a[1], b[1])) for a, b in zip(w.RIVER, w.RIVER[1:])]; return o
def capacity(length, head, depth=4.3, n=.025): A = WIDE*depth; return A*(A/(WIDE+2*depth))**(2/3)*math.sqrt(head/length)/n
def emptying(area, length, start, to=62.1):
    """Hours to lower one meadow through its own drain once the river stands at Y 62."""
    h, t = start, 0.
    while h > to and t < 2000: q = min(capacity(length, max(h-62, 1e-4), (h+62)/2-BED), 1.7*WIDE*max(0, h-SILL)**1.5); h -= q*600/area; t += 1/6
    return round(t, 1)
def check():
    O, out = objects(), []; area = {'W24': (782000., 62.65), 'W27': (683200.+707600., 62.34), 'W28': (707600., 62.34)}
    for k, (own, l) in ROUTES.items():
        B = w.strips(dict(line=l, width=WIDE)); wide = w.strips(dict(line=l, width=WIDE+2*STRIP)); mine = {('kolam', own), ('kolam', own+'b'), ('sungai', 'Sungai Timur')}; hit, tight, near = [], [], (1e9, '')
        for (kind, nm), q in O.items():
            if (kind, nm) in mine: continue
            d = min(w.gap(a, b) for a in B for b in q); near = min(near, (d, f'{kind} {nm}')); (hit if d == 0 else tight if min(w.gap(a, b) for a in wide for b in q) == 0 else []).append(f'{kind} {nm}')
        ln = w.length(l); a, h0 = area[k[:3]]; out.append([k, f'({l[0][0]}, {l[0][1]})', f'({l[-1][0]}, {l[-1][1]})', f'({l[0][0]+21500}, {l[0][1]-5000})', f'({l[-1][0]+21500}, {l[-1][1]-5000})', round(ln), WIDE, BED, 64-BED, SILL if k[:3] != 'W28' else 60, round((h0-62)/ln*1e5, 1), round(capacity(ln, h0-62, (h0+62)/2-BED), 1), emptying(a, ln, h0) if k[:3] != 'W28' else 'bersama petak timur', round(ln)*WIDE*(64-BED), ', '.join(hit) or 'tidak ada', ', '.join(tight) or 'tidak ada', round(near[0], 1), near[1]])
    return out
HEAD = ['route', 'start_local', 'end_local', 'start_world', 'end_world', 'length', 'width', 'bed_y', 'depth_below_ground', 'sill_y', 'water_slope_mm_per_100', 'capacity_m3s', 'hours_to_empty_above_62_1', 'digging_blocks', 'overlaps', 'upkeep_strip_touches', 'nearest_blocks', 'nearest_object']
def drawing(F):
    t = []; T = lambda x, y, s, z=12, col='#333', an='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{col}" text-anchor="{an}"{" font-weight=\'700\'" if b else ""}>{s}</text>'); O = objects()
    def panel(x0, z0, x1, z1, px, py, k, title, names):
        X, Y = lambda a: px+(a-x0)*k, lambda a: py+(a-z0)*k; T(px, py-10, title, 14, '#222', 'start', True); t.append(f'<rect x="{px}" y="{py}" width="{(x1-x0)*k:.1f}" height="{(z1-z0)*k:.1f}" fill="#f4eedd" stroke="#888"/>')
        def R(b, f, st='none', op=1, dash=''):
            if f is None: return
            a = max(b[0], x0), min(b[1], x1), max(b[2], z0), min(b[3], z1)
            if a[0] < a[1] and a[2] < a[3]: t.append(f'<rect x="{X(a[0]):.1f}" y="{Y(a[2]):.1f}" width="{(a[1]-a[0])*k:.1f}" height="{(a[3]-a[2])*k:.1f}" fill="{f}" stroke="{st}" fill-opacity="{op}"{dash}/>')
        for (kind, nm), q in O.items(): [R(b, None if kind == 'sungai' else {'bangunan': '#a5442f', 'jalan': '#d9c79a', 'tembok': '#6b4a3a', 'kanal': '#6fa5c4', 'kolam': '#bcd49a' if nm[0] == 'T' else '#8fbad0', 'koridor': '#e5d3ee', 'sungai': '#4d86ab'}[kind], 'none', .55 if kind == 'koridor' else 1) for b in q]
        zs = [(w.river_x(q), q) for q in range(z0, z1+1, 50)]; t.append(f'<polygon points="{" ".join(f"{X(a-15.5):.1f},{Y(b):.1f}" for a, b in zs)} {" ".join(f"{X(a+15.5):.1f},{Y(b):.1f}" for a, b in zs[::-1])}" fill="#4d86ab"/>')
        for nm, (own, l) in ROUTES.items():
            if nm[:3] not in names: continue
            bad = 'ditolak' in nm; t.append(f'<polyline points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in l)}" fill="none" stroke="{"#b3261e" if bad else "#d9721c"}" stroke-width="{2.5 if bad else 5}"{" stroke-dasharray=\'8 5\'" if bad else ""}/>')
        return X, Y
    X, Y = panel(1100, 7250, 5000, 8500, 50, 100, .27, 'W24: padang selatan ke Sungai Timur', ('W24',)); T(X(1825), Y(7760), 'Padang selatan', 12, '#33491c', 'middle', True); T(X(3950), Y(7900), 'Kolam pengendap B1', 12, '#123', 'middle', True); T(X(3000), Y(7740), 'garis lurus: menabrak B1', 11.5, '#a3271f', 'middle', True); T(X(3300), Y(8380), 'usulan: lewat selatan B1', 11.5, '#9a4a08', 'middle', True); T(X(4730), Y(7950), 'Sungai Timur', 11.5, '#1d4e6e', 'start')
    X, Y = panel(1700, 600, 5000, 1500, 50, 490, .319, 'W27 dan W28: kedua petak utara', ('W27', 'W28')); T(X(2480), Y(1020), 'Petak barat: tidak punya keluaran', 12, '#33491c', 'middle', True); T(X(3880), Y(1020), 'Petak timur', 12, '#33491c', 'middle', True); T(X(3190), Y(1130), 'Koridor Andingmen', 11, '#5a3470', 'middle'); T(X(3190), Y(970), 'W28', 12, '#9a4a08', 'middle', True); T(X(4590), Y(970), 'W27', 12, '#9a4a08', 'middle', True)
    T(50, 34, 'Rute pengosongan padang banjir (PROPOSED)', 19, '#1d1d1d', 'start', True); T(50, 54, 'Koordinat lokal, utara di atas. Oranye: usulan yang bebas benturan. Merah putus-putus: garis lurus yang ditolak. Belum ada di data kanonis.', 12, '#555'); y0 = 860
    T(50, y0, 'Potongan memanjang W24 usulan', 14, '#222', 'start', True); LX = lambda s: 60+s/2700*930; LY = lambda y: y0+140-(y-56)*13
    for a, b, lo, hi, f in ((0, 2700, 56, 64, '#d8c79c'), (0, 100, 60, 64, '#fff'), (100, 2620, 58, 64, '#fff'), (2620, 2700, 56, 64, '#fff'), (0, 100, 60, 62.65, '#8fbad0'), (100, 2620, 58, 62.02, '#8fbad0'), (2620, 2700, 56, 62, '#4d86ab')): t.append(f'<rect x="{LX(a):.1f}" y="{LY(hi):.1f}" width="{LX(b)-LX(a):.1f}" height="{(hi-lo)*13:.1f}" fill="{f}"/>')
    t.append(f'<rect x="{LX(100)-3:.1f}" y="{LY(62.02):.1f}" width="6" height="{(62.02-58)*13:.1f}" fill="#444"/>'); [T(LX(2700)+6, LY(q)+4, f'Y {q}', 11) for q in (56, 58, 62, 64)]; T(LX(150), LY(62.02)-6, 'ambang 62,02', 11, '#222'); T(LX(1350), LY(59.4), 'dasar Y 58; air di bawah Y 62 tidak bisa keluar lewat gravitasi', 11.5, '#123', 'middle')
    (F/'MEADOW-DRAIN-ROUTES.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 1030" width="1150" height="1030" font-family="Segoe UI, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); r = check(); [print(dict(zip(HEAD, x))) for x in r]
    if '--out' in sys.argv:
        F = Path(sys.argv[sys.argv.index('--out')+1])
        with open(F/'MEADOW_DRAIN_ROUTES.csv', 'w', encoding='utf-8-sig', newline='') as o: q = csv.writer(o); q.writerow(HEAD); q.writerows(r)
        drawing(F)
