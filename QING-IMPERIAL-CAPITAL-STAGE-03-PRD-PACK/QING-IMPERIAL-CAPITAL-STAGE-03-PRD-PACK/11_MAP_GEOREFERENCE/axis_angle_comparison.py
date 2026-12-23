#!/usr/bin/env python3
"""ADR-005 study: compares a 2.2 and a 2.5 degree axis (degrees west of geographic north). PROPOSED, not canonical.
Reads canonical data, never writes it. Usage: axis_angle_comparison.py [--csv FILE] [--residuals FILE] [--svg FILE]"""
import csv, json, math, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; A, B = 2.2, 2.5
fl = lambda v: math.floor(v+.5)                                                    # one rounding, on city-local values
def dump():
    import open_conflicts_study as o
    s, c, m, e, C = o.s, o.c, o.m, o.e, o.C; P = lambda u, v: e.place(C, u, v); r = []; box = lambda b: ((b[0]+b[1])/2, (b[2]+b[3])/2)
    def add(group, name, frame, p, status='PROVISIONAL'): r.append([group, name, frame, p[0], p[1], status])
    add('Istana', 'Pusat, titik putar', 'PALACE', C)
    for n, u, v in (('Sudut tembok barat laut', 0, 0), ('Sudut tembok timur laut', 1200, 0), ('Sudut tembok tenggara', 1200, 1550), ('Sudut tembok barat daya', 0, 1550)): add('Tembok istana', n, 'PALACE', P(u, v))
    for n, p in zip(('Sudut luar parit barat laut', 'Sudut luar parit timur laut', 'Sudut luar parit tenggara', 'Sudut luar parit barat daya'), e.ring(C, c.BAND)): add('Parit', n, 'PALACE', p)
    for n, u, v in (('Shenwumen, garis tembok', 600, 0), ('Wumen, garis tembok', 600, 1550), ('Donghuamen, garis tembok', 1200, 1339), ('Xihuamen, garis tembok', 0, 1334)): add('Gerbang istana', n, 'PALACE', P(u, v))
    for q in e.POS:
        if not q['name_en'].endswith('Gate of Divine Prowess') and '/gate/' not in q['registry_id'] or 'men' in q['registry_id'] and ('taihe' in q['registry_id'] or 'qianqing' in q['registry_id']): add('Bangunan istana', f"{q['name_en']} {q['name_zh']}", 'PALACE', P(float(q['u_fraction_from_west'])*e.W, float(q['v_fraction_from_north'])*e.L))
    for n in ('Duanmen', "Tian'anmen", 'Daqingmen', 'Zhengyangmen', 'Yongdingmen'): add('Gerbang di poros', n+', pusat', 'AXIS', box(s.GATES[n]), 'PROPOSED')
    for n, z in (('Plaza T, lengan utara', s.T_N), ('Plaza T, awal batang', s.ARM), ('Plaza T, ujung batang', s.DQ), ('Halaman Zhengyangmen, utara', s.DQ+20), ('Halaman Zhengyangmen, selatan', s.SB), ('Jalan Qianmen, utara', s.SB+36), ('Jalan Qianmen, tepi utara Pasar', 5700), ('Jalan Qianmen, tepi selatan Pasar', 6401), ('Jalan Qianmen, selatan', s.OB)): add('Jalan upacara', n, 'AXIS', (s.ax(z), z), 'PROPOSED')
    for n, z in (('Poros di tembok utara Inner City', 1400), ('Poros di jalan utara usulan', 1640), ('Poros di utara Jingshan', 1920)): add('Poros utara', n, 'AXIS', (s.ax(z), z), 'PROPOSED')
    k = (s.OB-s.SB)/(5078.8-1956.0); zz = lambda n: s.SB+(-1956.0-n)*k; ex = lambda n: 69.9+(-1956.0-n)*(197.9-69.9)/(5078.8-1956.0); T = lambda x, n: (s.ax(zz(n))+(x-ex(n))*k, zz(n))
    for n, x, y in (('Hall of Prayer', 1351, -3840), ('Circular Mound', 1379, -4580), ('Altar of Agriculture', -476, -4573)): add('Altar, perkiraan', n, 'AXIS_RELATIVE', T(x, y), 'UNRESOLVED')
    k2 = (e.place(C, 600, 0)[1]-1400)/(3475-458)
    for n, y in (('Drum Tower, indikasi', 2503.8), ('Bell Tower, indikasi', 2689.5)): z = 1400+(3475-y)*k2; add('Poros utara', n, 'AXIS', (s.ax(z), z), 'UNPLACED')
    for n in ('Xuanwumen', 'Chongwenmen'): add('Grid kota', n+', pusat', 'CITY_GRID', box(s.GATES[n]), 'PROPOSED')
    for n, x, z in (('Tembok Inner City, sudut barat laut', 600, 1400), ('Tembok Inner City, sudut tenggara', 4450, 5483), ('Tembok Outer City, sudut barat daya', 400, 7250), ('Garis Imperial City, sudut barat laut', 1325, 1880), ('Jalan barat usulan, ujung utara', 1285, 1640), ('Jalan timur usulan, ujung utara', 4400, 1640)): add('Grid kota', n, 'CITY_GRID', (x, z), 'PROPOSED')
    new = {**s.WALLS, **s.GATES, **s.PLAZA, 'palace and moat': e.ring(C, c.BAND), 'Wumen': m.rect(C, *m.WUMEN)}
    clash = [(k, n) for k, b in new.items() for n, p in o.KEPT.items() if c.sat(s.box(b), p)]
    near = []; cand = {'istana dan parit': e.ring(C, c.BAND), 'Wumen': m.rect(C, *m.WUMEN), 'Duanmen': s.box(s.GATES['Duanmen']), 'Zhengyangmen': s.box(s.GATES['Zhengyangmen'])}
    for a, p in cand.items():
        for n, q in (('Vault lama', c.corners(m.LEG[m.VAULT])), ('Taman Timur', c.corners(m.LEG[m.GARDEN])), ('Militer', c.corners(m.LEG['district_military']))): near.append([a, n, c.dist(p, q)])
    def turned(name): b = s.GATES[name]; x, z = box(b); w, d = (b[1]-b[0])/2, (b[3]-b[2])/2; return [(x+i*w*e.C+j*d*e.S, z-i*w*e.S+j*d*e.C) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    rot = {n: [c.dist(turned(n), c.corners(m.LEG[m.VAULT])), min(p[1] for p in turned(n)), max(p[1] for p in turned(n))] for n in ('Duanmen', "Tian'anmen")}
    shapes = {'palace': e.ring(C), 'moat': e.ring(C, c.BAND), 'wumen': m.rect(C, *m.WUMEN), 'plaza': [list(map(list, p)) for p in s.PLAZA.values()], 'gates': {k: s.box(b) for k, b in s.GATES.items()}, 'walls': [s.box(b) for b in s.WALLS.values()], 'axis': [(s.ax(z), z) for z in (1400, 7250)], 'imperial': c.IMPERIAL, 'streets': [q for l, w in o.ROUTES.values() for q in o.segs(l, w)], 'legacy': {k: c.corners(b) for k, b in m.LEG.items() if k != 'legacy_forbidden_city'}, 'shen': m.rect(C, 598, 20, 183, 41)}
    print(json.dumps({'rows': r, 'clash': clash, 'near': near, 'rot': rot, 'shapes': shapes}))
def at(t): return json.loads(subprocess.run([sys.executable, '-B', str(H/'axis_angle_comparison.py'), '--dump', '--theta', str(t)], capture_output=True, text=True, encoding='utf-8', check=True, env={**__import__('os').environ, 'PYTHONIOENCODING': 'utf-8'}).stdout)

def fit(p):                                                                       # orthogonal line fit; returns angle, residuals, standard error of the angle
    n = len(p); mx, my = sum(q[1] for q in p)/n, sum(q[2] for q in p)/n; a, b, d = sum((q[1]-mx)**2 for q in p), sum((q[1]-mx)*(q[2]-my) for q in p), sum((q[2]-my)**2 for q in p)
    t = .5*math.atan2(2*b, a-d); t += math.pi if math.sin(t) < 0 else 0; res = [-(q[1]-mx)*math.sin(t)+(q[2]-my)*math.cos(t) for q in p]; L = math.sqrt(sum(((q[1]-mx)*math.cos(t)+(q[2]-my)*math.sin(t))**2 for q in p))
    return math.degrees(t)-90, res, math.degrees(math.sqrt(sum(v*v for v in res)/(n-2))/L)
def forced(p, deg):                                                               # best parallel line at a fixed angle
    t = math.radians(deg); o = [q[1]*math.cos(t)+q[2]*math.sin(t) for q in p]; mid = sum(o)/len(o); return [v-mid for v in o]
rms = lambda v: math.sqrt(sum(x*x for x in v)/len(v))
def angles(path=None):
    p = [(r['id'], float(r['east_m']), float(r['north_m']), r['name_en'], r['axis_group']) for r in csv.DictReader((H/'CONTROL_POINTS.csv').open(encoding='utf-8-sig')) if 'axis' in r['axis_group']]
    print(f'== control points on the axis: {len(p)}, spanning {max(q[2] for q in p)-min(q[2] for q in p):.0f} m')
    sets = {'whole axis': p, 'inside the palace': [q for q in p if 'palace' in q[4]], 'Wumen and south': [q for q in p if q[2] < -500], 'Shenwumen and north': [q for q in p if q[2] > 450], 'outside the palace': [q for q in p if 'palace' not in q[4]]}
    for n, q in sets.items():
        d, r, se = fit(q); loo = [fit([x for x in q if x is not y])[0] for y in q]; span = max(x[2] for x in q)-min(x[2] for x in q); print(f'  {n:20} {len(q):2} points, {span:5.0f} m: {d:.3f} deg, standard error {se:.3f}, leave-one-out {min(loo):.3f}..{max(loo):.3f}, RMS {rms(r):.2f} m, largest {max(map(abs, r)):.2f} m; 2 m error at both ends = {math.degrees(4/span):.3f} deg')
    d, r, se = fit(p)
    for t in (A, B): f = forced(p, t); print(f'  whole axis held at {t}: RMS {rms(f):.2f} m, largest {max(map(abs, f)):.2f} m')
    q = sets['inside the palace']
    for t in (A, B): f = forced(q, t); print(f'  palace points held at {t}: RMS {rms(f):.2f} m, largest {max(map(abs, f)):.2f} m')
    sl = (p[0], p[-1]); a = max(p, key=lambda x: x[2]); b = min(p, key=lambda x: x[2]); print(f'  end points only, {b[3]} to {a[3]}: {math.degrees(math.atan2(b[1]-a[1], a[2]-b[2])):.3f} deg')
    if path:
        with open(path, 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f); w.writerow(['control_point_id', 'name', 'group', 'east_m', 'north_m', 'residual_best_fit_m', 'residual_2p2_m', 'residual_2p5_m'])
            for x, u, v, z in zip(p, forced(p, d), forced(p, A), forced(p, B)): w.writerow([x[0], x[3], x[4], x[1], x[2], f'{u:.2f}', f'{v:.2f}', f'{z:.2f}'])
def raster():
    print('== stepping of tilted lines')
    for t, k in ((A, 26), (B, 23)): print(f'  {t}: one step every {1/math.tan(math.radians(t)):.2f} blocks; steps on the long side {1550*math.sin(math.radians(t)):.0f}, on the short side {1200*math.sin(math.radians(t)):.0f}; ratio 1:{k} is {math.degrees(math.atan(1/k)):.3f} deg, off by {abs(1/k-math.tan(math.radians(t)))*1550:.2f} blocks over 1550')
def compare(path=None):
    a, b = at(A), at(B); print('== coordinates, city-local; world = x + 21500, z - 5000'); out = []
    for p, q in zip(a['rows'], b['rows']):
        assert p[:3] == q[:3]; x, z, u, v = fl(p[3]), fl(p[4]), fl(q[3]), fl(q[4]); out.append([p[0], p[1], p[2], p[5], x, z, u, v, x-u, z-v, x+21500, z-5000]); print(f'  {p[2]:13} {p[1]:46} 2.2 ({x}, {z})  2.5 ({u}, {v})  change ({x-u:+d}, {z-v:+d})')
    grid = [r for r in out if r[2] == 'CITY_GRID']; print('  city grid items that move:', [r[1] for r in grid if r[8] or r[9]] or 'none'); print('  largest change:', max(out, key=lambda r: math.hypot(r[8], r[9]))[1])
    for n, d in ((A, a), (B, b)): print(f'  {n}: overlaps with kept old sites {d["clash"]}; distances', {f'{x}-{y}': round(v, 1) for x, y, v in d['near'] if v < 60}, '; if turned with the palace:', {k: [round(x, 1) for x in v] for k, v in d['rot'].items()})
    if path:
        with open(path, 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow('group,item,frame,status,local_x_2p2,local_z_2p2,local_x_2p5,local_z_2p5,change_x,change_z,world_x_2p2,world_z_2p2'.split(',')); w.writerows(out)
    return a, b, out
def svg(path, a, b, out):
    CA, CB, INK = '#1f5fa8', '#d2691e', '#222'; o = []; S, T = a['shapes'], b['shapes']
    pts = lambda ps: ' '.join(f'{x:.2f},{z:.2f}' for x, z in ps)
    def poly(ps, fill, st, w, dash='', op=1): return f'<polygon points="{pts(ps)}" fill="{fill}" fill-opacity="{op}" stroke="{st}" stroke-width="{w}" vector-effect="non-scaling-stroke"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
    def line(ps, st, w, dash=''): return f'<polyline points="{pts(ps)}" fill="none" stroke="{st}" stroke-width="{w}" vector-effect="non-scaling-stroke"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
    def txt(x, y, t, size=12, col=INK, an='start', bold=False): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{an}"' + (' font-weight="bold"' if bold else '') + f'>{t}</text>')
    def scene(detail):
        g = [poly(w, '#cfc6b2' if detail else '#6b5836', '#6b5836', 1) for w in S['walls']]+[poly(S['imperial'], 'none', '#a58a4a', 1.2)]
        g += [poly(p, '#e9e9e9', '#999', .8, '4 3') for p in S['legacy'].values()]+[poly(p, '#6f9a6a', '#4c7548', .6) for p in S['streets']]
        for sh, col, dash in ((T, CB, '7 4'), (S, CA, '')):
            g += [poly(sh['moat'], '#a9cbdc' if col == CA else 'none', col, 1.2, dash, .35), poly(sh['palace'], '#f2ddd2' if col == CA else 'none', col, 1.8, dash, .5)]
            g += [poly(p, '#fff7df' if col == CA else 'none', col, 1, dash, .6) for p in sh['plaza']]+[poly(p, col, col, 1.2, dash, .16) for k, p in sh['gates'].items()]+[poly(sh['wumen'], col, col, 1.2, dash, .1), poly(sh['shen'], col, col, 1.2, dash, .1), line(sh['axis'], col, 2 if detail else 1.6, dash)]
        return ''.join(g)
    def view(px, py, w, h, x0, z0, k, title, detail=True):
        o.append(f'<svg x="{px}" y="{py}" width="{w}" height="{h}" viewBox="{x0} {z0} {w/k:.2f} {h/k:.2f}"><rect x="{x0}" y="{z0}" width="100%" height="100%" fill="#faf8f2"/>{scene(detail)}</svg><rect x="{px}" y="{py}" width="{w}" height="{h}" fill="none" stroke="#777"/>'); txt(px, py-7, title, 13, bold=True)
    txt(40, 34, 'ADR-005: poros 2,2° dan 2,5° ke barat dari utara geografis (PROPOSED)', 20, bold=True); txt(40, 55, 'Koordinat lokal kota dalam blok. Titik putar (2378, 3033). Grid jalan kota tetap 0°. Bukan keputusan kanonis dan bukan izin bangun.', 12, '#555')
    for i, (c, d, t) in enumerate(((CA, '', '2,2° (dasar draf)'), (CB, '7 4', '2,5° (pembanding)'))): x = 40+i*190; o.append(f'<line x1="{x}" y1="76" x2="{x+34}" y2="76" stroke="{c}" stroke-width="3" stroke-dasharray="{d}"/>'); txt(x+42, 80, t, 13)
    o.append('<rect x="420" y="70" width="16" height="11" fill="#e9e9e9" stroke="#999" stroke-dasharray="4 3"/>'); txt(442, 80, 'Situs lama, tidak bergeser', 13); o.append('<rect x="640" y="70" width="16" height="11" fill="#6f9a6a" stroke="#4c7548"/>'); txt(662, 80, 'Jalan grid kota usulan, tetap 0°', 13)
    k = .158; view(40, 118, 480, 948, 950, 1330, k, 'Seluruh poros', False); q = lambda x, z: (40+(x-950)*k, 118+(z-1330)*k)
    for n, x, z in (('Shenwumen', 2990, 2215), ('Wumen', 3180, 3860), ("Tian'anmen", 2590, 4470), ('Zhengyangmen', 2620, 5440), ('Yongdingmen', 2660, 7215)): txt(*q(x, z), n, 11)
    for n, x, z in (('Istana', 2378, 2980), ('Pasar', 2120, 6070), ('History Hall', 3560, 5010), ('Taman Timur', 3560, 4010)): txt(*q(x, z), n, 11, '#444', 'middle')
    o.append('<path d="M492 168 L492 134 M486 143 L492 133 L498 143" stroke="#222" stroke-width="2" fill="none"/>'); txt(492, 182, 'U', 12, an='middle', bold=True)
    R = {r[1]: r for r in out}
    for i, (n, key, x, z) in enumerate((('Shenwumen dan tembok utara', 'Shenwumen, garis tembok', 2347, 2258), ('Wumen dan tembok selatan', 'Wumen, garis tembok', 2407, 3850), ('Zhengyangmen', 'Zhengyangmen, pusat', 2479, 5500), ('Yongdingmen', 'Yongdingmen, pusat', 2551, 7262))):
        px, py = 560+(i % 2)*430, 118+(i//2)*262; r = R[key]; view(px, py, 410, 210, x-410/1.15/2, z-210/1.15/2, 1.15, f'{n}: bergeser {abs(r[8])} blok')
        o.append(f'<line x1="{px+12}" y1="{py+198}" x2="{px+12+57.5}" y2="{py+198}" stroke="#222" stroke-width="2"/>'); txt(px+76, py+202, '50 blok', 11)
    y = 652; txt(560, y, 'Perubahan koordinat penting', 13, bold=True); y += 22; cols = (560, 850, 990, 1130, 1270)
    for x, t in zip(cols, ('Titik', '2,2° (X, Z)', '2,5° (X, Z)', 'Perubahan')): txt(x, y, t, 12, '#555')
    o.append(f'<line x1="560" y1="{y+7}" x2="1400" y2="{y+7}" stroke="#999"/>')
    for key in ('Pusat, titik putar', 'Sudut tembok barat laut', 'Sudut tembok timur laut', 'Sudut tembok tenggara', 'Sudut tembok barat daya', 'Shenwumen, garis tembok', 'Wumen, garis tembok', 'Donghuamen, garis tembok', 'Xihuamen, garis tembok', 'Duanmen, pusat', "Tian'anmen, pusat", 'Daqingmen, pusat', 'Zhengyangmen, pusat', 'Yongdingmen, pusat', 'Poros di tembok utara Inner City', 'Xuanwumen, pusat', 'Chongwenmen, pusat'):
        r = R[key]; y += 21; txt(cols[0], y, key, 12); txt(cols[1], y, f'({r[4]}, {r[5]})', 12, CA); txt(cols[2], y, f'({r[6]}, {r[7]})', 12, CB); txt(cols[3], y, f'({r[8]:+d}, {r[9]:+d})' if r[8] or r[9] else 'tetap', 12)
    Path(path).write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1430 1095" width="1430" height="1095" font-family="sans-serif"><rect width="1430" height="1095" fill="#fff"/>'+''.join(o)+'</svg>\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    arg = lambda k: sys.argv[sys.argv.index(k)+1] if k in sys.argv else None
    if '--dump' in sys.argv: dump()
    else:
        sys.stdout.reconfigure(encoding='utf-8'); angles(arg('--residuals')); raster(); r = compare(arg('--csv'))
        if arg('--svg'): svg(arg('--svg'), *r)
