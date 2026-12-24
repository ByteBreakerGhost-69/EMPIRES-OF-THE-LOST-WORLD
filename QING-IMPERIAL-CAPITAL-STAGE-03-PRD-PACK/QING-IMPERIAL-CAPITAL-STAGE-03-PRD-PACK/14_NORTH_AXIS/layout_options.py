#!/usr/bin/env python3
"""Layout options for the land between Shouhuang Dian and the moat (ADR-008, PROPOSED). Jingshan stays +18 at 1:2 with five summits; no retained site and no object north of the Shouhuang hall moves.
Space is found by two notches with a retaining wall in the foot of the hill: in front of the Shouhuang gate and behind Qiwang Lou. Reads project data only; places no block. Usage: layout_options.py [--out FOLDER]"""
import csv, heapq, math, sys
from pathlib import Path
import north_axis_study as n
g = n.g; ax = n.ax; HALL = next(r for r in n.layout() if r[0] == 'Shouhuang Dian'); HALL_S = HALL[3]; XC = ax(n.zc_(n.layout())); Z0 = n.zc_(n.layout())
GW, GD = n.GATE; QW, QD = n.QIWANG; DRAIN = 3; WALL_MAX = 8     # tallest retaining wall accepted here; an assumption, one block below a 9-block flight
RAW = {(x-XC, z): v for (x, z), v in n.hill(n.MAIN, 2, 0, XC).items()}
LO = next(o for o in range(14, 53) if RAW.get((o, 0), 0) == min(RAW.get((i, 0), 0) for i in range(53)))+1
LANES = [(XC-LO-2, XC-LO+3), (XC+LO-2, XC+LO+3)]; NOTCH = range(LANES[0][1], LANES[1][0])   # both notches run from stair to stair, so no spur of soil is left beside them
NEED = dict(court=24, path=9, street=21, moat=6)                         # all three wishes at once
OPTIONS = [('0', 'Usulan sekarang', dict(court=16, path=5, street=17, shift=0, north=0, south=0)), ('1', 'Satu ceruk di selatan', dict(court=24, path=9, street=21, shift=12, north=0, south=16)), ('2', 'Dua ceruk, bukit tetap', dict(court=24, path=9, street=21, shift=0, north=12, south=8)), ('3', 'Dua ceruk, halaman 32', dict(court=32, path=9, street=21, shift=8, north=12, south=12))]
MO = {w: g.raster(n.J, n.W+200+2*w, n.L+200+2*w) for w in (0, 6)}
class Plan:
    def __init__(p, key, name, o):
        p.key, p.name, p.o = key, name, o; p.zc = Z0+o['shift']; hi = max(z for _, z in RAW); p.n0, p.s1 = p.zc-hi, p.zc+hi+1                         # natural foot, min inclusive and max exclusive
        g0 = HALL_S+o['court']; p.gate = (*g.bounds(ax(g0+GD//2), GW), g0, g0+GD); q0 = p.s1-o['south']+DRAIN; p.qi = (*g.bounds(ax(q0+QD//2), QW), q0, q0+QD); p.hill = {(x+XC, z+p.zc): v for (x, z), v in RAW.items()}; p.cut = {}
        a, b = p.n0+o['north'], p.s1-o['south']                           # faces of the two retaining walls
        for (x, z), v in p.hill.items():
            if x in NOTCH and (o['north'] and z < a or o['south'] and z >= b): p.cut[(x, z)] = v
        p.left = {k: v for k, v in p.hill.items() if k not in p.cut}
        if o['path'] > 5:                                                 # the foot of the north stairs is trimmed so that the path runs through
            for (x, z), v in list(p.left.items()):
                if any(a <= x < b for a, b in LANES) and z < p.zc and v > z-(p.gate[3]+o['path'])+1:
                    new = max(0, z-(p.gate[3]+o['path'])+1); p.cut[(x, z)] = v-new; p.left.pop((x, z)); p.left.update({(x, z): new} if new else {})
        p.wall_n = max([p.left.get((x, a), 0) for x in NOTCH] if o['north'] else [0]); p.wall_s = max([p.left.get((x, b-1), 0) for x in NOTCH] if o['south'] else [0])
    def at(p, x, z): return p.left.get((x, z), 0)
    def room(p, moat):
        """Clear widths measured column by column on the raster."""
        north = min(next(z for z in range(p.gate[3], p.gate[3]+90) if p.at(x, z))-p.gate[3] for x in range(p.gate[0], p.gate[1])); wall = (p.gate[2]+p.gate[3])//2+2       # the compound wall meets the middle of the gate
        flank = min((next((z for z in range(wall, wall+120) if p.at(x, z)), wall+120)-wall for x in [*range(XC-123, p.gate[0]), *range(p.gate[1], XC+124)])); E = {x: n.north_edge(MO[moat], x, x+1) for x in range(XC-130, XC+131)}
        back = min(p.qi[2]-1-max(z for z in range(p.zc, p.qi[2]) if p.at(x, z)) for x in range(p.qi[0], p.qi[1])); south = min(E[x]-p.qi[3] for x in range(p.qi[0], p.qi[1])); side = min(E[x]-1-max([z for z in range(p.zc, p.s1) if p.at(x, z)], default=p.zc) for x in range(XC-123, XC+124) if not p.qi[0] <= x < p.qi[1]); return dict(court=p.gate[2]-HALL_S, north=north, flank=flank, back=back, south=south, side=side)
    def spare(p, moat=0, path=5, street=17, court=16): r = p.room(moat); return dict(halaman=r['court']-court, utara=min(r['north'], r['flank'])-DRAIN-path, belakang=r['back']-DRAIN, selatan=min(r['south'], r['side'])-DRAIN-street)
def access(p, moat=6):
    """Stairs, flights and shortest visitor walks with the notches in place."""
    L = LANES; steep = max(max(a-b for a, b in zip(v, v[2:])) for a0, _ in L for d in (1, -1) for v in [[p.at(a0+2, p.zc+d*k) for k in range(60) if d > 0 or p.o['path'] == 5 or p.zc-k >= p.gate[3]+p.o['path']+3]]); hit = sum(1 for (x, z) in p.cut for a, b in L if a <= x < b and z >= p.gate[3]+p.o['path']+3); solid = lambda x, z: any(b[0] <= x < b[1] and b[2] <= z < b[3] for b in (n.box(HALL), p.gate, p.qi)); wall = (p.gate[2]+p.gate[3])//2
    on = lambda x, z: p.at(x, z) == 0 or any(a <= x < b for a, b in L) or abs(z-p.zc) <= 2 or any(abs(x-XC-o) <= t and abs(z-p.zc) <= t for o, _, t in n.PEAKS); wet = lambda x, z: z in MO[moat] and MO[moat][z][0] <= x < MO[moat][z][1]
    def walk(a, b):
        D, q = {a: 0}, [(0, a)]
        while q:
            d, (x, z) = heapq.heappop(q)
            if (x, z) == b: return round(d)
            if d > D[(x, z)]: continue
            for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                k = (x+i, z+j)
                if not (XC-190 <= k[0] <= XC+190 and 1900 <= k[1] < 2165) or solid(*k) or wet(*k) or not on(*k) or abs(p.at(*k)-p.at(x, z)) > 1: continue
                e = d+math.hypot(i, j)
                if e < D.get(k, 1e9): D[k] = e; heapq.heappush(q, (e, k))
    top = (XC, p.zc); south = (ax(2150), n.north_edge(MO[moat], ax(2150), ax(2150)+1)-1); return steep, hit, walk((ax(p.gate[3]), p.gate[3]+1), top), walk(south, top)
def water(p):
    """Every remaining hill block drains to open ground or to a notch drain; longest toe drain to the moat."""
    low = {k for k in p.left if any((k[0]+a, k[1]+c) not in p.left for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)))}; todo = list(low)
    while todo:
        x, z = todo.pop()
        for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            k = (x+a, z+c)
            if k in p.left and k not in low and p.left[k] >= p.left[(x, z)]: low.add(k); todo.append(k)
    e = n.north_edge(MO[0], XC-124, XC-123); return len(p.left)-len(low), round(124+DRAIN+(p.s1-p.n0)+(e-p.s1))
def ridge(p): t = [p.at(XC+o, p.zc) for o, *_ in sorted(n.PEAKS)]; o = [0]+[]; s = sorted(q[0] for q in n.PEAKS); return t, [min(p.at(XC+i, p.zc) for i in range(a, b)) for a, b in zip(s, s[1:])]
def gap(a, b):
    """Shortest clear distance in blocks between two rasters {z: (x0, x1)}."""
    d = 1e9
    for z, (p0, p1) in a.items():
        for y, (q0, q1) in b.items(): d = min(d, math.hypot(max(0, q0-p1, p0-q1), max(0, abs(y-z)-1)))
    return d
def bodies(z, w, d, turned): c = (ax(z), z); return g.raster(c, w, d) if turned else {k: g.bounds(c[0], w) for k in range(*g.bounds(z, d))}
def complex_gaps():
    rows = []; hz = (HALL[2]+HALL[3]-1)//2
    for court in (16, 24, 32):
        gz = HALL_S+court+GD//2; v = [round(gap(bodies(hz, HALL[1], HALL[3]-HALL[2], a), bodies(gz, GW, GD, b)), 1) for a, b in ((0, 0), (1, 1), (1, 0), (0, 1))]; rows.append([f'Aula – gerbang Shouhuang, halaman {court}', *v])
    dz = 1880; rows.append(["Di'anmen – aula Shouhuang", *[round(gap(bodies(dz, *n.DIAN, a), bodies(hz, HALL[1], HALL[3]-HALL[2], b)), 1) for a, b in ((0, 0), (1, 1), (1, 0), (0, 1))]]); co = 26/math.sqrt(677); pz = lambda m: n.J[1]+.5-(m+10.5)*1.613*co; pal = []
    for a, b, m1, m2, d1, d2 in (('Taihe Dian', 'Zhonghe Dian', -100.4, -36.0, 65, 43), ('Zhonghe Dian', 'Baohe Dian', -36.0, 22.8, 43, 45), ('Qianqing Gong', 'Jiaotai Dian', 216.2, 253.4, 45, 35), ('Jiaotai Dian', 'Kunning Gong', 253.4, 285.5, 35, 39)): pal.append([f'{a} – {b}', round(abs(pz(m1)-pz(m2))/co-(d1+d2)/2)])
    return rows, pal
def svg(P, F):
    t = []; T = lambda x, y, v, z=12, c='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>'); k = 1.75; X0, X1, ZA, ZB = XC-136, XC+136, 1920, 2176; W = (X1-X0)*k; Hh = (ZB-ZA)*k
    for i, p in enumerate(P):
        px, py = 60+(i % 2)*(W+60), 104+(i//2)*(Hh+92); X = lambda x: px+(x-X0)*k; Y = lambda z: py+(z-ZA)*k; R = lambda b, f, st='none', op=1, d='': t.append(f'<rect x="{X(b[0]):.1f}" y="{Y(b[2]):.1f}" width="{(b[1]-b[0])*k:.1f}" height="{(b[3]-b[2])*k:.1f}" fill="{f}" stroke="{st}" fill-opacity="{op}"' + (f' stroke-dasharray="{d}"' if d else '')+'/>')
        T(px, py-26, f'Alternatif {p.key}: {p.name}'+(' (dipilih)' if p.key == '2' else ''), 15, '#222', 'start', True); s = p.spare(**{a: NEED[a] for a in NEED}); low = min(s.values()); T(px, py-9, f'Ketiga kebutuhan sekaligus: '+('tidak muat' if low < 0 else f'muat, tetapi dinding {p.wall_s} blok melewati batas {WALL_MAX}' if max(p.wall_n, p.wall_s) > WALL_MAX else f'muat; dinding penahan {p.wall_n} dan {p.wall_s} blok'), 12, '#b3261e' if low < 0 else '#8a5a00' if max(p.wall_n, p.wall_s) > WALL_MAX else '#2f6b36', 'start', True); R((X0, X1, ZA, ZB), '#f5eedb', '#555')
        for w, f, op in ((6, '#cfe2ec', 1), (0, '#8fbad0', 1)): e = [n.north_edge(MO[w], x, x+1) for x in (X0, X1-1)]; t.append(f'<polygon points="{X(X0):.1f},{Y(e[0]):.1f} {X(X1):.1f},{Y(e[1]):.1f} {X(X1):.1f},{Y(ZB):.1f} {X(X0):.1f},{Y(ZB):.1f}" fill="{f}"/>')
        for lv in range(1, 19, 3):
            for z in range(p.n0, p.s1):
                xs = sorted(x for x in range(XC-125, XC+126) if p.at(x, z) >= lv); a = xs[0] if xs else 0
                for u, w in zip(xs, xs[1:]+[None]):
                    if w != u+1: R((a, u+1, z, z+1.2), f'rgb({178-lv*5},{208-lv*5},{150-lv*5})'); a = w
        if p.o['north']: R((NOTCH[0], NOTCH[-1]+1, p.n0+p.o['north']-1, p.n0+p.o['north']+1), '#5b5b5b')
        if p.o['south']: R((NOTCH[0], NOTCH[-1]+1, p.s1-p.o['south']-1, p.s1-p.o['south']+1), '#5b5b5b')
        R((XC-95, XC+96, p.zc-2, p.zc+3), '#efe3bd')
        for a, b in LANES: zz = [z for z in range(p.n0, p.s1) if p.at((a+b)//2, z)]; R((a, b, min(zz), max(zz)+1), '#efe3bd', '#8a7435')
        for o, *_ in n.PEAKS: w = n.PAVILION[abs(o)]; R((*g.bounds(XC+o, w), *g.bounds(p.zc, w)), '#d9a441', '#6b4a10')
        zw = (p.gate[2]+p.gate[3])//2; R((X0, p.gate[0], zw-1, zw+2), '#b98a78'); R((p.gate[1], X1, zw-1, zw+2), '#b98a78')
        for b, lab in ((n.box(HALL), 'Shouhuang Dian'), (p.gate, 'Gerbang'), (p.qi, 'Qiwang Lou')): R(b, '#a5442f', '#5c2117'); T(X((b[0]+b[1])/2), Y((b[2]+b[3])/2)+4, lab, 9 if 'Qi' in lab else 10.5, '#fff', 'middle', True)
        m = p.room(0); xl = p.gate[1]+30; xq = p.qi[1]+26
        for z0, w, x in ((HALL_S, m['court'], p.gate[0]-9), (p.gate[3], m['north'], p.gate[1]-6), (p.qi[3], m['south'], p.qi[0]-9)): t.append(f'<line x1="{X(x):.1f}" y1="{Y(z0):.1f}" x2="{X(x):.1f}" y2="{Y(z0+w):.1f}" stroke="#b3261e" stroke-width="2"/>'); T(X(x)-5, Y(z0+w/2)+4, w, 12, '#b3261e', 'end', True)
    y = 104+2*(Hh+92)-40; T(60, y, 'Garis merah: jarak bersih, blok, dengan moat sekarang. Biru muda: moat bila melebar 6 blok. Abu-abu tua: dinding penahan. Cokelat muda: tembok kompleks (perkiraan letak).', 12, '#555'); T(60, y+18, 'Kuning muda: tangga dan jalur punggung bukit. Bukit selalu +18, lereng 1:2, lima puncak. Bukan izin bangun.', 12, '#555')
    (F/'LAYOUT-OPTIONS-MAP.svg').write_text(n.head(int(2*W+180), int(y+36), 'Alternatif tata ruang di selatan Shouhuang (PROPOSED)', 'Koordinat lokal, utara di atas. Objek di utara aula Shouhuang tidak berubah.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def main():
    P = [Plan(*o) for o in OPTIONS]; pos, room, sp, tech = [], [], [], []
    for p in P:
        print(f'== {p.key} {p.name}', p.o); c = lambda b: ((b[0]+b[1]-1)//2, (b[2]+b[3]-1)//2); r = [p.room(m) for m in (0, 6)]; print('  gate', c(p.gate), p.gate[2:], '| hill centre', (XC, p.zc), (p.n0, p.s1), '| Qiwang', c(p.qi), p.qi[2:]); print('  clear widths, moat now', r[0], '| moat +6', r[1])
        cases = {'sekarang': {}, 'moat 6': dict(moat=6), 'akses 9, jalan 21': dict(path=9, street=21), 'halaman 24': dict(court=24), 'ketiganya': dict(NEED), 'ketiganya, halaman 32': dict(NEED, court=32)}; v = {k: p.spare(**a) for k, a in cases.items()}; print('  spare', v); a = access(p); w = water(p); t, s = ridge(p); fill = sum(p.left.values()); print('  walls N/S', p.wall_n, p.wall_s, '| cut blocks', sum(p.cut.values()), 'of', sum(p.hill.values()), '| stairs [climb per 2, lane cells cut, gate to top, moat edge to top]', a, '| water [pits, drain]', w, '| summits', t, s)
        pos.append([p.key, p.name, *c(p.gate), *p.gate[2:], XC, p.zc, p.n0, p.s1, *c(p.qi), *p.qi[2:]]); room += [[p.key, k, *x.values(), min(x.values()), 'ya' if min(x.values()) >= 0 else 'TIDAK'] for k, x in v.items()]; tech.append([p.key, p.name, p.wall_n, p.wall_s, WALL_MAX, sum(p.cut.values()), fill, a[0], a[1], a[2], a[3], w[0], w[1], '/'.join(map(str, t)), '/'.join(map(str, s))])
    A, B = complex_gaps(); print('== clear distances [both on grid, both turned, first turned, second turned]'); [print('  ', x) for x in A]; print('== palace halls at 1.6, ADR-014 outlines'); [print('  ', x) for x in B]
    if '--out' in sys.argv:
        F = Path(sys.argv[sys.argv.index('--out')+1])
        for f, hd, rw in (('LAYOUT_POSITIONS.csv', ['option', 'name', 'gate_x', 'gate_z', 'gate_z_min', 'gate_z_max_exclusive', 'hill_x', 'hill_z', 'hill_z_min', 'hill_z_max_exclusive', 'qiwang_x', 'qiwang_z', 'qiwang_z_min', 'qiwang_z_max_exclusive'], pos), ('LAYOUT_ROOM.csv', ['option', 'demand', 'court', 'north_path', 'behind_qiwang', 'south_street', 'least', 'fits'], room), ('LAYOUT_TECHNICAL.csv', ['option', 'name', 'north_wall_height', 'south_wall_height', 'wall_limit', 'cut_blocks', 'fill_blocks', 'climb_per_2_blocks', 'stair_cells_cut', 'walk_gate_to_wanchun', 'walk_moat_to_wanchun', 'water_pits', 'longest_drain', 'summits', 'saddles'], tech), ('COMPLEX_CLEARANCES.csv', ['pair', 'both_on_grid', 'both_turned', 'first_turned', 'second_turned'], A+[[a, b, '', '', ''] for a, b in B])):
            with open(F/f, 'w', encoding='utf-8-sig', newline='') as o: w = csv.writer(o); w.writerow(hd); w.writerows(rw)
        svg(P, F)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
