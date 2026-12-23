#!/usr/bin/env python3
"""ADR-012 (PROPOSED) simulation: the 1,200 x 1,550 and 1,201 x 1,551 palace on real Minecraft blocks, with gates, wall and moat.
Reads canonical and project data, never writes it; places no block. Usage: palace_quantization_simulation.py [--table FILE] [--compare FILE] [--svg FILE]"""
import csv, math, sys
from pathlib import Path
import grid_quantization as g
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent/'11_MAP_GEOREFERENCE')); sys.argv += ['--theta', '2.2'] if '--theta' not in sys.argv else []
import open_conflicts_study as o                                                    # existing plan: anchor as a point, 1200 x 1550, exact 2.2 degrees
s, c, m, e = o.s, o.c, o.m, o.e; A = (2378, 3033); K = 1/g.RUN; CO, SI = g.RUN/math.sqrt(g.NORM2), 1/math.sqrt(g.NORM2)
SITES = {k.replace('parcel ', ''): (min(x for x, _ in p), max(x for x, _ in p), min(z for _, z in p), max(z for _, z in p)) for k, p in o.KEPT.items()}
WALL = 9                                                                            # test thickness only, from the archived blueprint 02; the new wall is not decided
ODD = lambda v: 2*math.floor((v-1)/2+.5)+1
WORK = {'Duanmen': (c.GATE[0], c.GATE[1], 4253), "Tian'anmen": (c.GATE[0], c.GATE[1], 4416), 'Daqingmen': (60, 20, s.DQ), 'Zhengyangmen': (176, 36, s.SB), 'Yongdingmen': (100, 30, s.OB)}
class Model:
    def __init__(q, name, W, L, half): q.name, q.W, q.L, q.half = name, W, L, half; q.cx, q.cz = A[0]+.5*half, A[1]+.5*half; q.build()
    def pt(q, du, dv): return q.cx+du*CO+dv*SI, q.cz-du*SI+dv*CO
    def build(q):
        q.palace = g.raster(A, q.W, q.L, q.half); q.inner = g.raster(A, q.W-2*WALL, q.L-2*WALL, q.half); q.berm = g.raster(A, q.W+40, q.L+40, q.half); q.moat = g.raster(A, q.W+200, q.L+200, q.half); q.gates = {}
        for n, (w, d, z0) in WORK.items():
            if q.half: w, d = ODD(w), ODD(d); lo, hi = g.bounds_from_edge(z0, d); cz = g.anchor_of(lo, hi); b = g.bounds(g.axis_column(A, cz), w)+(lo, hi)
            else: w, d = 2*g.snap(w/2), 2*g.snap(d/2); x = q.cx+(z0+d/2-q.cz)*K-w/2; b = (g.snap(x), g.snap(x)+w, z0, z0+d)
            q.gates[n] = b
        dv = q.L/2+m.WUMEN[1]-1550; x, z = q.pt(0, dv); q.wumen_point = (x, z); q.wa = (g.block_of(x), g.block_of(z)) if q.half else (g.snap(x), g.snap(z)); w, d = (ODD(m.WUMEN[2]), ODD(m.WUMEN[3])) if q.half else (304, 176); q.wsize = (w, d); q.wumen = g.raster(q.wa, w, d, q.half)
    def axis_error(q, b): return (b[0]+b[1])/2-(q.cx+((b[2]+b[3])/2-q.cz)*K)
MODELS = [Model('1.200 × 1.550', 1200, 1550, False), Model('1.201 × 1.551', 1201, 1551, True)]
count = lambda R: sum(b-a for a, b in R.values())
def gap(R, r):                                                                      # clear distance in blocks between a raster and a parcel
    d = 1e9
    for z, (a, b) in R.items(): dx = max(0, r[0]-b, a-r[1]); dz = max(0, r[2]-z-1, z-r[3]); d = min(d, math.hypot(dx, dz))
    return d
rect = lambda b, r: math.hypot(max(0, r[0]-b[1], b[0]-r[1]), max(0, r[2]-b[3], b[2]-r[3]))
def symmetry(R, cx, cz):
    """Blocks whose partner is missing after a half turn, a left-right mirror and a front-back mirror about the centre point."""
    has = lambda x, z: z in R and R[z][0] <= x < R[z][1]; bad = [0, 0, 0]; left = right = 0
    for z, (a, b) in R.items():
        near = [R.get(z+i) for i in (-3, -2, -1, 1, 2, 3)]; lo, hi = (max(v[0] for v in near)+3, min(v[1] for v in near)-3) if all(near) else (b, b); lo, hi = max(lo, a+3), min(hi, b-3); cells = list(range(a, b)) if lo >= hi else list(range(a, lo))+list(range(hi, b))
        for x in cells:
            dx, dz = x+.5-cx, z+.5-cz; du, dv = dx*CO-dz*SI, dx*SI+dz*CO
            for i, (u, v) in enumerate(((-du, -dv), (-du, dv), (du, -dv))): bad[i] += not has(math.floor(cx+u*CO+v*SI+1e-9), math.floor(cz-u*SI+v*CO+1e-9))
        t = cx+(z+.5-cz)*K; k = math.floor(t); left += max(0, min(b, k)-a); right += max(0, b-max(a, k+1))
    return bad, left, right
def steps(R, i):
    v = [R[z][i] for z in sorted(R)][80:-80]; out, n = {}, 1
    for a, b in zip(v, v[1:]):
        if a == b: n += 1
        else: out[n] = out.get(n, 0)+1; n = 1
    return dict(sorted(out.items()))
def compare(path):
    rows = []; add = lambda k, *v: rows.append((k, *v))
    add('Luas nominal (blok²)', *(q.W*q.L for q in MODELS)); add('Blok terisi setelah diputar', *(count(q.palace) for q in MODELS)); add('Pusat geometris (titik lokal)', *(f'({q.cx}; {q.cz})' for q in MODELS)); add('Pusat berupa', 'pertemuan empat blok', 'satu blok, (2378, 3033)')
    add('Kotak pembatas X', *(f'{min(a for a, _ in q.palace.values())}..{max(b for _, b in q.palace.values())}' for q in MODELS)); add('Kotak pembatas Z', *(f'{min(q.palace)}..{max(q.palace)+1}' for q in MODELS))
    for n, u, v in (('barat laut', -1, -1), ('timur laut', 1, -1), ('tenggara', 1, 1), ('barat daya', -1, 1)): add(f'Titik sudut {n}', *('(%.2f; %.2f)' % q.pt(u*q.W/2, v*q.L/2) for q in MODELS))
    sy = [symmetry(q.palace, q.cx, q.cz) for q in MODELS]
    for i, n in enumerate(('Blok tanpa pasangan, putar 180°', 'Blok tanpa pasangan, cermin kiri–kanan', 'Blok tanpa pasangan, cermin depan–belakang')): add(n, *(x[0][i] for x in sy))
    add('Blok di kiri / kanan kolom sumbu', *(f'{x[1]} / {x[2]}' for x in sy)); add('Lebar baris di tengah istana', *(sorted({q.palace[z][1]-q.palace[z][0] for z in range(2700, 3400)}) for q in MODELS)); add('Panjang anak tangga sisi barat', *(steps(q.palace, 0) for q in MODELS))
    ring = lambda a, b: count(a)-count(b); add('Blok tembok uji, tebal 9, per lapis', *(ring(q.palace, q.inner) for q in MODELS)); add('Blok jalur tanah parit', *(ring(q.berm, q.palace) for q in MODELS)); add('Blok air parit', *(ring(q.moat, q.berm) for q in MODELS))
    add('Bukaan ganjil 17 tepat di tengah tembok', *('ya' if (q.W-17) % 2 == 0 else 'tidak, selisih 1' for q in MODELS)); add('Lolos aturan pusat validator kanonis', *('ya' if q.W % 2 and q.L % 2 else 'tidak' for q in MODELS))
    seq = lambda q: [('Wumen', max(q.wumen)+1)]+[(n, q.gates[n]) for n in WORK]; g1 = []
    for q in MODELS: v = seq(q); z = v[0][1]; r = []; [(r.append(b[2]-z), z := b[3]) for _, b in v[1:]]; g1.append(r)
    for i, n in enumerate(('Wumen – Duanmen', "Duanmen – Tian'anmen", "Tian'anmen – Daqingmen", 'Daqingmen – Zhengyangmen', 'Zhengyangmen – Yongdingmen')): add(f'Jarak {n}', *(r[i] for r in g1))
    for n in ('imperial_treasure_vault', 'district_garden', 'district_military', 'great_imperial_history_hall', 'district_admin'): add(f'Jarak terdekat ke {n}', *('%.1f' % min([gap(q.moat, SITES[n]), gap(q.wumen, SITES[n])]+[rect(b, SITES[n]) for b in q.gates.values()]) for q in MODELS))
    lim = []; hit = []
    for q in MODELS:
        v = [(a, n, gap(R, r)) for a, R in (('parit', q.moat), ('Wumen', q.wumen)) for n, r in SITES.items()]+[(a, n, rect(b, r)) for a, b in q.gates.items() for n, r in SITES.items()]; lim.append(sum(0 < d < 32 for *_, d in v)); hit.append([(a, n) for a, n, d in v if d == 0])
    add('Pasangan dengan situs lama yang bertumpuk', *(len(x) for x in hit)); add('Pasangan berjarak di bawah 32 blok', *lim); add('Gerbang terjauh dari sumbu (blok)', *('%.2f' % max(abs(q.axis_error(b)) for b in q.gates.values()) for q in MODELS))
    print('== comparison'); [print(f'  {a:46} {str(b):34} {d}') for a, b, d in rows]; print('  overlaps:', hit)
    if path:
        with open(path, 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow(['measure', '1200x1550', '1201x1551']); w.writerows(rows)
def table(path):
    P = lambda u, v: e.place(A, u, v); plan = {'Pusat istana': (A[0], A[1])}
    for n, u, v in (('Tembok istana, sudut barat laut', 0, 0), ('Tembok istana, sudut timur laut', 1200, 0), ('Tembok istana, sudut tenggara', 1200, 1550), ('Tembok istana, sudut barat daya', 0, 1550), ('Shenwumen, garis tembok', 600, 0), ('Wumen, garis tembok', 600, 1550)): plan[n] = P(u, v)
    for n, p in zip(('barat laut', 'timur laut', 'tenggara', 'barat daya'), e.ring(A, c.BAND)): plan[f'Parit luar, sudut {n}'] = p
    plan['Wumen, pusat badan'] = P(600, m.WUMEN[1])
    for n, (w, d, z0) in WORK.items(): plan[f'{n}, pusat'] = (s.ax(z0+d/2), z0+d/2)
    out = []; signs = {'barat laut': (-1, -1), 'timur laut': (1, -1), 'tenggara': (1, 1), 'barat daya': (-1, 1)}
    for n, (x, z) in plan.items():
        r = [n, f'{x:.3f}', f'{z:.3f}']
        for q in MODELS:
            if n == 'Pusat istana': v = A
            elif 'sudut' in n: a, b = signs[n.split('sudut ')[1]]; ex = 100 if 'Parit' in n else 0; v = tuple(g.snap(t) for t in q.pt(a*(q.W/2+ex), b*(q.L/2+ex)))
            elif 'garis' in n: p = q.pt(0, q.L/2*(1 if 'Wumen,' in n and 'Shen' not in n else -1)); v = (g.block_of(p[0]), g.snap(p[1]))
            elif n.startswith('Wumen, pusat'): v = q.wa
            else: b = q.gates[n.split(',')[0]]; v = ((b[0]+b[1]-1)//2, (b[2]+b[3]-1)//2) if q.half else (g.snap((b[0]+b[1])/2), g.snap((b[2]+b[3])/2))
            r += [*v, f'{v[0]-x:+.3f}', f'{v[1]-z:+.3f}', v[0]+21500, v[1]-5000]
        out.append(r)
    print('== before and after quantization (local)'); [print(f'  {r[0]:34} plan ({r[1]}, {r[2]}) | 1200: ({r[3]}, {r[4]}) | 1201: ({r[9]}, {r[10]})') for r in out]
    if path:
        with open(path, 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow(['item', 'plan_x', 'plan_z']+[f'{a}_{b}' for a in ('even_1200', 'odd_1201') for b in ('x', 'z', 'change_x', 'change_z', 'world_x', 'world_z')]); w.writerows(out)
def rounding():
    print('== rounding methods applied to the axis point in every block row, Z 1400 to 7264'); M = {'floor (blok yang memuat titik)': math.floor, 'floor(x+0,5)': g.snap, 'ceiling': math.ceil, 'menjauhi nol': lambda v: math.floor(v+.5) if v >= 0 else math.ceil(v-.5), 'setengah ke genap (Python, .NET)': round, 'kelipatan 4': lambda v: 4*g.snap(v/4), 'kelipatan 16': lambda v: 16*g.snap(v/16)}
    for n, f in M.items():
        d = []; bad = 0
        for z in range(1400, 7265): x = A[0]+.5+(z-A[1])*K; k = f(x); d.append(k+.5-x); 
        for i in range(-40000, 40001): bad += f(i/4)-5000 != f(i/4-5000)
        print(f'  {n:34} mean offset {sum(d)/len(d):+.2f}, largest {max(map(abs, d)):.2f}; frame mismatches {bad} of 80001')
    a, b = (2348, 2259), (2408, 3807); k = (b[0]-a[0])/(b[1]-a[1]); print(f'  repeated rounding: axis rebuilt from two rounded gate points gives {math.degrees(math.atan(k)):.3f} deg and x {A[0]+(7265-A[1])*k:.2f} at Yongdingmen instead of {A[0]+(7265-A[1])*math.tan(math.radians(2.2)):.2f}'); print(f'  1:26 against exact 2.2 at Yongdingmen: {(7265-A[1])*(K-math.tan(math.radians(2.2))):+.2f} blocks')
    ex = 0; t = math.radians(2.2); q = MODELS[1]
    for z, (lo, hi) in q.palace.items():
        for x in (lo-1, lo, hi-1, hi): dx, dz = x+.5-q.cx, z+.5-q.cz; ex += (abs(dx*math.cos(t)-dz*math.sin(t)) <= q.W/2 and abs(dx*math.sin(t)+dz*math.cos(t)) <= q.L/2) != (lo <= x < hi)
    print('  row ends that differ between 1:26 and exact 2.2:', ex, 'of', 4*len(q.palace)); mixed = Model('mixed', 1201, 1551, True); mixed.palace = {z: (lo, hi) for z in range(2100, 3960) for lo, hi in [run(z)] if lo is not None}; print('  current habit, odd size about a grid point: blocks without a half-turn partner', symmetry(mixed.palace, A[0]+.5, A[1]+.5)[0][0], 'about the centre block,', symmetry(mixed.palace, A[0], A[1])[0][0], 'about the grid point')
def run(z):
    r = g.row(z, A, 1201, 1551, False); return r or (None, None)
def svg(path):
    E_, O_ = '#d2691e', '#1f5fa8'; t = []; txt = lambda x, y, v, sz=12, col='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" fill="{col}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>')
    txt(40, 34, 'Istana 1.200 × 1.550 dan 1.201 × 1.551 di grid Minecraft (PROPOSED)', 20, b=True); txt(40, 54, 'Setiap kotak kecil adalah satu blok. Koordinat lokal. Simulasi saja; tidak ada blok yang dipasang dan tidak ada data kanonis yang berubah.', 12, '#555')
    k = .165; X = lambda x: 40+(x-1560)*k; Y = lambda z: 100+(z-2080)*k; txt(40, 82, 'Letak keseluruhan', 14, b=True); txt(40, 96, 'Kedua garis berimpit; bedanya hanya 1 blok', 11, '#555'); t.append(f'<rect x="40" y="100" width="{1700*k:.0f}" height="{5250*k:.0f}" fill="#faf8f2" stroke="#999"/>')
    line = lambda pts, col, w=1.4, d='', f='none': t.append('<polygon points="' + ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in pts) + f'" fill="{f}" stroke="{col}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else '') + '/>')
    for n, r in SITES.items():
        a = max(r[0], 1560), min(r[1], 3260); a[0] < a[1] and r[2] < 7330 and line([(a[0], r[2]), (a[1], r[2]), (a[1], r[3]), (a[0], r[3])], '#777', .8, '4 3', '#e8e8e8')
    for q, col, d in ((MODELS[0], E_, '6 4'), (MODELS[1], O_, '')):
        for ex in (100, 20, 0): line([q.pt(a*(q.W/2+ex), b*(q.L/2+ex)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], col, 1.2, d)
        for b in q.gates.values(): line([(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])], col, 1.2, d)
        w, l = q.wsize; h = .5*q.half; line([(q.wa[0]+h+a*w/2*CO+b*l/2*SI, q.wa[1]+h-a*w/2*SI+b*l/2*CO) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], col, 1.2, d)
    t.append(f'<line x1="40" y1="{Y(5483):.1f}" x2="{40+1700*k:.1f}" y2="{Y(5483):.1f}" stroke="#b3261e" stroke-dasharray="7 4" stroke-width="1.5"/>'); txt(46, Y(5483)-5, 'Z 5483, tetap', 11, '#b3261e')
    for n, z in (('Istana', 3000), ('Wumen', 3960), ('Duanmen', 4300), ("Tian'anmen", 4465), ('Daqingmen', 5200), ('Zhengyangmen', 5545), ('Yongdingmen', 7285)): txt(X(2390) if n == 'Istana' else X(2610), Y(z), n, 11, a='middle' if n == 'Istana' else 'start')
    for i, (c1, d, v) in enumerate(((E_, '6 4', '1.200 × 1.550'), (O_, '', '1.201 × 1.551'))): t.append(f'<line x1="{40+i*150}" y1="{100+5250*k+22:.0f}" x2="{70+i*150}" y2="{100+5250*k+22:.0f}" stroke="{c1}" stroke-width="2.5" stroke-dasharray="{d}"/>'); txt(76+i*150, 100+5250*k+26, v)
    def cells(px, py, q, x0, z0, nx, nz, u, title, note, col, mark):
        txt(px, py-22, title, 13, b=True); txt(px, py-7, note, 11, '#555'); t.append(f'<svg x="{px}" y="{py}" width="{nx*u}" height="{nz*u}"><rect width="100%" height="100%" fill="#fff"/>')
        for j in range(nz):
            z = z0+j; r = q.palace.get(z); i_ = q.inner.get(z)
            for i in range(nx):
                x = x0+i; f = '#fff'
                if r and r[0] <= x < r[1]: f = '#f4e6d8' if i_ and i_[0] <= x < i_[1] else col
                if mark and z == z: f = '#ffd35c' if x == g.block_of(q.cx+(z+.5-q.cz)*K) else f
                t.append(f'<rect x="{i*u}" y="{j*u}" width="{u}" height="{u}" fill="{f}" stroke="#cfcac0" stroke-width=".6"/>')
        p = [((a-x0)*u, (b-z0)*u) for a, b in ([q.pt(0, -40), q.pt(0, 40)] if mark else [q.pt(-q.W/2, -q.L/2+60), q.pt(-q.W/2, -q.L/2), q.pt(-q.W/2+90, -q.L/2)])]; t.append('<polyline points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in p) + '" fill="none" stroke="#b3261e" stroke-width="2"/>')
        if mark: t.append(f'<circle cx="{(q.cx-x0)*u:.1f}" cy="{(q.cz-z0)*u:.1f}" r="5" fill="#b3261e"/>')
        t.append(f'</svg><rect x="{px}" y="{py}" width="{nx*u}" height="{nz*u}" fill="none" stroke="#555"/>')
    for i, (q, col, n1, n2) in enumerate(((MODELS[0], '#e9b48d', 'pusat jatuh di pertemuan empat blok', 'sudut barat laut tembok uji'), (MODELS[1], '#9dbde0', 'pusat tepat di tengah satu blok', 'sudut barat laut tembok uji'))):
        px = 380+i*430; cells(px, 145, q, A[0]-7, A[1]-7, 15, 15, 26, f'Pusat, {q.name}', n1, col, True); x, z = q.pt(-q.W/2, -q.L/2); cells(px, 600, q, math.floor(x)-4, math.floor(z)-5, 39, 32, 10, f'Sudut tembok, {q.name}', n2, col, False)
    txt(380, 945, 'Garis merah: geometri ideal 1:26. Kuning: blok yang dilalui sumbu utama. Oranye dan biru: tembok uji tebal 9. Krem: bagian dalam.', 11, '#555')
    Path(path).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1230 1010" width="1230" height="1010" font-family="sans-serif"><rect width="1230" height="1010" fill="#fff"/>'+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); arg = lambda n: sys.argv[sys.argv.index(n)+1] if n in sys.argv else None
    rounding(); compare(arg('--compare')); table(arg('--table'))
    if arg('--svg'): svg(arg('--svg'))
