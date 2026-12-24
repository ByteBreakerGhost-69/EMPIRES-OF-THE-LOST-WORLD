#!/usr/bin/env python3
"""Tolerance audit of Jingshan (ADR-008, PROPOSED): how much land is really left, and which heights survive changes to the moat, the maintenance access and the Shouhuang complex.
Every other object keeps its place. Reads project data only; places no block. Usage: jingshan_tolerance_audit.py [--out FOLDER]"""
import csv, json, math, sys
from pathlib import Path
import north_axis_study as n
g = n.g; H = Path(__file__).resolve().parent; LAY = {r[0]: r for r in n.layout()}; HALL_S = LAY['Shouhuang Dian'][3]; XC = n.ax(n.zc_(n.layout())); S = n.S
def outlines():
    """Measured boxes in metres along the 2.2 degree axis: (width, depth, south edge, north edge, offset east), origin at Wanchun Ting."""
    d = json.load(open(H/'JINGSHAN_OSM_OUTLINES.json', encoding='utf-8'))['outlines']; kx, ky = 111320*math.cos(math.radians(39.925)), 111040.25; mid = lambda v: (min(v)+max(v))/2
    o = d['Wanchun Ting']['nodes']; a0, b0 = mid([a for a, _ in o]), mid([b for _, b in o]); t = math.radians(2.2); out = {}
    for k, v in d.items():
        q = [((b-b0)*kx, (a-a0)*ky) for a, b in v['nodes']]; u = [x*math.cos(t)+y*math.sin(t) for x, y in q]; w = [y*math.cos(t)-x*math.sin(t) for x, y in q]; out[k] = (max(u)-min(u), max(w)-min(w), min(w), max(w), mid(u))
    return out
M = outlines(); GATE_D, QI_W, QI_D = n.odd(M['Shouhuang Men'][1]*S), n.odd(M['Qiwang Lou'][0]*S), n.odd(M['Qiwang Lou'][1]*S)
DRAIN = 3
def columns(h, slope):
    b = n.hill(h, slope, 0, XC); c = {}
    for x, z in b: lo, hi = c.get(x, (z, z)); c[x] = (min(lo, z), max(hi, z))
    return c
CASES = [(18, 2), (16, 2), (20, 2), (24, 2), (24, 1.5), (46, 2)]; COL = {k: columns(*k) for k in CASES}; MOAT = {}
def moat_edge(wider):
    if wider not in MOAT:
        r = g.raster(n.J, n.W+200+2*wider, n.L+200+2*wider); MOAT[wider] = {x: n.north_edge(r, x, x+1) for x in range(2130, 2551)}
    return MOAT[wider]
def slack(case, court=16, gate=True, qiwang=True, path=5, street=17, moat=0, turned=0):
    """Free blocks left after everything is placed from the Shouhuang hall southwards; negative = does not fit."""
    c = COL[case]; y = HALL_S+turned+((court+GATE_D) if gate else 16)+DRAIN+path; zc = y-min(lo for lo, _ in c.values()); e = moat_edge(moat)
    return min(e[x]-(zc+hi+1)-(DRAIN+street+((QI_D+3) if qiwang and abs(x-XC) <= QI_W//2 else 0)) for x, (_, hi) in c.items()), zc
PROGRAMS = [('Aula Shouhuang saja, tanpa Qiwang Lou', dict(gate=False, qiwang=False)), ('Ditambah gerbang dan halaman dalam Shouhuang', dict(qiwang=False)), ('Program lengkap: ditambah Qiwang Lou', {})]
WIDE = dict(path=9, street=21)
STRESS = [('Moat melebar 3 blok', dict(moat=3)), ('Moat melebar 6 blok (batas dari Taman Timur)', dict(moat=6)), ('Akses pemeliharaan 9 blok, jalan selatan 21', WIDE), ('Halaman Shouhuang 24 blok', dict(court=24)), ('Aula Shouhuang diputar mengikuti sumbu', dict(turned=3)), ('Halaman Shouhuang 32 blok', dict(court=32)), ('Moat dan jalur tanah skala penuh, melebar 18', dict(moat=18))]
COMBINED = [('Moat 6 + akses 9', dict(moat=6, **WIDE)), ('Moat 6 + halaman 24', dict(moat=6, court=24)), ('Akses 9 + halaman 24', dict(court=24, **WIDE)), ('Moat 6 + akses 9 + halaman 24', dict(moat=6, court=24, **WIDE)), ('Ketiganya + aula diputar', dict(moat=6, court=24, turned=3, **WIDE))]
def highest(kw):
    """Highest 1:2 hill that still fits a scenario."""
    for h in range(30, 5, -1):
        if (h, 2) not in COL: COL[(h, 2)] = columns(h, 2)
        if slack((h, 2), **kw)[0] >= 0: return h
name = lambda k: f'+{k[0]}, 1:{str(k[1]).replace(".", ",")}'
def shape(case):
    b = n.hill(*case, 0, XC); at = lambda x: b.get((x, 0), 0); tops = [at(XC+o) for o, *_ in sorted(n.PEAKS)]; sad = [min(at(x) for x in range(XC+a, XC+c)) for a, c in ((-95, -53), (-53, 0), (0, 53), (53, 95))]; walk = [min(t-(n.PAVILION[abs(o)]-1)//2 for o, _, t in n.PEAKS)]
    level = all(b.get((XC+o+i, j), 0) == at(XC+o) for o, _, t in n.PEAKS for i in range(-t, t+1) for j in range(-t, t+1)); steps = max(abs(v-b.get((x+i, z+j), 0)) for (x, z), v in b.items() for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    c = COL[case]; ang = math.atan(1/case[1]); return tops, sad, walk[0], level, steps, max(hi for _, hi in c.values())-min(lo for lo, _ in c.values())+1, max(c)-min(c)+1, sum(b.values()), round(case[0]/45.7, 2), [round(math.tan(math.radians(p))/math.tan(ang), 2) for p in (30, 35)]
def svg(rows, F):
    t = []; T = lambda x, y, v, z=12, c='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>'); k = 3.6; x0 = 150; end = n.north_edge(n.MOAT, XC, XC+1)-HALL_S; y = 92
    for c in CASES[:5]:
        d = max(hi for _, hi in COL[c].values())-min(lo for lo, _ in COL[c].values())+1; x = x0; T(x0-12, y+20, name(c), 13, '#222', 'end', True)
        for w, f, lab in ((16, '#ead9b0', 'halaman'), (GATE_D, '#a5442f', 'gerbang'), (DRAIN+5, '#9fc3d6', ''), (d, '#86ad6b', f'bukit {d}'), (QI_D+3, '#c98a3c', 'Qiwang'), (DRAIN+17, '#c9b8dc', 'jalan')):
            t.append(f'<rect x="{x:.1f}" y="{y}" width="{w*k:.1f}" height="30" fill="{f}" stroke="#444" stroke-width=".7"/>'); T(x+w*k/2, y+19, lab, 11, '#fff' if f == '#a5442f' else '#222', 'middle'); x += w*k
        s = slack(c)[0]; T(x0+232*k+8, y+19, (f'sisa {s}' if s >= 0 else f'kurang {-s}'), 13, '#2f6b36' if s >= 6 else '#8a5a00' if s >= 0 else '#b3261e', 'start', True); y += 46
    t.append(f'<line x1="{x0+end*k:.1f}" y1="78" x2="{x0+end*k:.1f}" y2="{y}" stroke="#2f7fb0" stroke-width="2.5"/>'); t.append(f'<line x1="{x0+(end-6)*k:.1f}" y1="78" x2="{x0+(end-6)*k:.1f}" y2="{y}" stroke="#2f7fb0" stroke-width="1.5" stroke-dasharray="5 4"/>'); T(x0+end*k+4, 74, 'tepi moat', 11, '#2c6480'); T(x0+(end-6)*k-4, 74, 'moat + 6', 11, '#2c6480', 'end'); T(x0, 74, 'muka selatan aula Shouhuang', 11, '#5c2117'); T(60, y+20, 'Ruang di poros, dalam blok, dari aula Shouhuang (kiri, utara) sampai moat (kanan, selatan). Biru muda: saluran dan jalur pemeliharaan.', 12, '#555')
    (F/'JINGSHAN-TOLERANCE.svg').write_text(n.head(1120, y+40, 'Ketahanan lahan Jingshan terhadap program lengkap (PROPOSED)', 'Usulan: baris pertama. Halaman 16 blok, jalan selatan 17 blok. Bukan izin bangun.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def main():
    print('measured, metres:', {k: tuple(round(x, 1) for x in v) for k, v in M.items()}); print('gate depth', GATE_D, '| Qiwang Lou', QI_W, 'x', QI_D, '| clear court between hall and gate', round(M['Shouhuang Dian'][2]-M['Shouhuang Men'][3], 1), 'm | full compound at 1.6:', round(M['Shouhuang compound'][0]*S), 'x', round(M['Shouhuang compound'][1]*S)); rows = []
    for kind, group in (('program', PROGRAMS), ('satu perubahan', STRESS), ('gabungan', COMBINED)):
        for lab, kw in group: v = [slack(c, **kw)[0] for c in CASES]; top = highest(kw); rows.append([kind, lab, *v, max(0, -v[0]), top]); print(f'  {kind:15}{lab:52}', v, '| +18 needs', max(0, -v[0]), 'more | highest at 1:2: +', top)
    print('cases   ', [name(c) for c in CASES]); print('passed  ', [sum(r[i+2] >= 0 for r in rows) for i in range(len(CASES))], 'of', len(rows)); sh = []
    for c in CASES: q = shape(c); sh.append([name(c), n.GROUND+c[0], ' / '.join(map(str, q[0])), ' / '.join(map(str, q[1])), q[2], 'ya' if q[3] else 'TIDAK', q[4], q[5], q[6], q[7], q[8], q[9][0], q[9][1]]); print('  ', sh[-1])
    if '--out' in sys.argv:
        F = Path(sys.argv[sys.argv.index('--out')+1])
        for f, hd, rw in (('JINGSHAN_TOLERANCE.csv', ['group', 'scenario']+[name(c) for c in CASES]+['extra_blocks_needed_at_18', 'highest_at_1_to_2'], rows), ('JINGSHAN_SHAPE_BY_HEIGHT.csv', ['case', 'top_y', 'summits_w_to_e', 'saddles_w_to_e', 'walk_around_pavilion', 'tops_level', 'largest_step', 'depth', 'width', 'fill_blocks', 'blocks_per_metre', 'safety_phi30_dry', 'safety_phi35_dry'], sh)):
            with open(F/f, 'w', encoding='utf-8-sig', newline='') as o: w = csv.writer(o); w.writerow(hd); w.writerows(rw)
        svg(rows, F)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
