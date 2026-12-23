#!/usr/bin/env python3
"""ADR-008 study (PROPOSED; the owner chose +18 at 1:2 and layout option 2 as the main proposal): do Jingshan, Shouhuang Dian, Di'anmen, the ring road, the Drum Tower and the Bell Tower fit north of the palace?
Uses the ADR-002 anchor, the ADR-012 grid rules and the ADR-001 scale rule (monumental buildings on the axis at palace scale, distances compressed).
Reads project data, never writes canonical files; places no block. Usage: north_axis_study.py [--out FOLDER]"""
import csv, json, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent; S3 = H.parent; sys.path.insert(0, str(S3/'12_GRID_QUANTIZATION')); import grid_quantization as g
J, W, L, S = (2378, 3033), 1201, 1551, 1.6
WALL, ROAD, STREET, STRIP, IC = 1400, 1792, 25, 33, 1880                 # proposed: inner face of the north city wall, ring road centre and widths, Imperial City north line
ZONE_X = (2140, 2540); GROUND = 64                                       # strip that is searched for the hill
MAIN = 18                                                                # proposed height of Wanchun Ting above the ground
COURT, PATH_N, BACK_S, STREET_S = 24, 12, 3, 36                          # layout option 2: court; drain 3 + maintenance path 9; back drain; drain 3 + street 21 + moat widening 6 + reserve 6
HILL_N, NORTH_FACE, SOUTH_FACE, STAIR_N = 2015, 2027, 2102, 2024         # natural north foot; faces of the two retaining walls; first step of the north stairs
LANE = 31                                                                # stairs run 29..33 columns east and west of the centre; the notches lie between them
GATE, QIWANG = (43, 23), (33, 17)                                        # Shouhuang Men 26.5 x 14.8 m and Qiwang Lou 20.8 x 11.2 m at 1.6
MOAT, PALACE = g.raster(J, W+200, L+200), g.raster(J, W, L)
ax = lambda z: g.axis_column(J, z)
odd = lambda v: 2*math.floor(v/2)+1
def north_edge(R, x0, x1): return min(z for z, (a, b) in R.items() if a < x1 and b > x0)
MOAT_N = north_edge(MOAT, *ZONE_X)
def measured():
    """Modern outlines in metres (OpenStreetMap, ODbL): the smaller of the grid and axis boxes."""
    d = json.load(open(S3/'11_MAP_GEOREFERENCE/AXIS_EVIDENCE_RAW.json', encoding='utf-8')); out = {}
    for k, n in (('CP-16', 'Wanchun Ting'), ('CP-17', 'Shouhuang Dian'), ('CP-18', 'Menara Genderang'), ('CP-19', 'Menara Lonceng')):
        p = d['outlines'][d['control_points'][k]]['nodes']; kx = 111320*math.cos(math.radians(p[0][0])); q = [(o*kx, a*111030) for a, o in p]; r = []
        for t in (0, 2.2):
            c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); u, v = [x*c+y*s for x, y in q], [y*c-x*s for x, y in q]; r.append((max(u)-min(u), max(v)-min(v)))
        out[n] = min(r, key=lambda t: t[0]*t[1])
    return out
M = measured(); size = lambda n: (odd(M[n][0]*S), odd(M[n][1]*S)); DIAN = (61, 21)      # Di'anmen: no measured size exists; 7 bays, estimate only
def layout(square=81):
    """Rows from north to south as (name, width, z0, z1)."""
    dw, dd = size('Menara Genderang'); bw, bd = size('Menara Lonceng'); sw, sd = size('Shouhuang Dian'); road = ROAD; gate = IC-DIAN[1]//2
    free = gate-WALL-dd-bd-square; a = min(round_half(free*720/(720+790)), road-STRIP//2-34-dd-square-bd-WALL);   # keeps the measured 720 : 790 m split, but at least 34 between Drum Tower and road
    b0 = WALL+a; d0 = b0+bd+square; sh = gate+DIAN[1]+36; g0 = sh+sd+COURT; foot = HILL_N; q0 = SOUTH_FACE+BACK_S
    return [('Menara Lonceng', bw, b0, b0+bd), ('Menara Genderang', dw, d0, d0+dd), ('Jalan lingkar, koridor', None, road-STRIP//2, road+STRIP//2+1), ("Di'anmen", DIAN[0], gate, gate+DIAN[1]), ('Shouhuang Dian', sw, sh, sh+sd), ('Gerbang Shouhuang', GATE[0], g0, g0+GATE[1]), ('Jingshan', HILL_W, foot, foot+4*MAIN+23), ('Qiwang Lou', QIWANG[0], q0, q0+QIWANG[1])]
round_half = lambda v: math.floor(v+.5)
def box(r):
    if r[1] is None: return 1285, 3312, r[2], r[3]
    return *g.bounds(ax((r[2]+r[3]-1)//2), r[1]), r[2], r[3]
def reach(r):
    """Rows covered if the same body were turned to the axis (ADR-012 raster)."""
    if r[1] is None or r[0] in ('Jingshan', 'Dinding penahan Jingshan'): return r[2], r[3]
    z = (r[2]+r[3]-1)//2; q = g.raster((ax(z), z), r[1], r[3]-r[2]); return min(q), max(q)+1
RULE = {('Tembok kota', 'Menara Lonceng'): 32, ('Menara Lonceng', 'Menara Genderang'): 64, ('Menara Genderang', 'Jalan lingkar, koridor'): 32, ('Jalan lingkar, koridor', "Di'anmen"): 32, ("Di'anmen", 'Shouhuang Dian'): 32, ('Shouhuang Dian', 'Gerbang Shouhuang'): COURT, ('Gerbang Shouhuang', 'Dinding penahan Jingshan'): PATH_N, ('Dinding penahan Jingshan', 'Qiwang Lou'): BACK_S, ('Qiwang Lou', 'Moat'): STREET_S}
MOAT_AXIS = north_edge(MOAT, 2324, 2358)                                 # in front of Qiwang Lou
def gaps(rows):
    seq = [('Tembok kota', None, WALL-24, WALL)]+[('Dinding penahan Jingshan', HILL_W, NORTH_FACE, SOUTH_FACE) if r[0] == 'Jingshan' else r for r in rows]+[('Moat', None, MOAT_AXIS, MOAT_AXIS+1)]; out = []
    for a, b in zip(seq, seq[1:]): turned = (reach(b)[0] if b[0] != 'Moat' else b[2])-(reach(a)[1] if a[0] != 'Tembok kota' else a[3]); need = RULE[(a[0], b[0])]; out.append([a[0], b[0], b[2]-a[3], turned, need, 'ya' if (min(b[2]-a[3], turned) if need >= 32 and b[0] != 'Moat' else b[2]-a[3]) >= need else 'TIDAK'])
    return out
PEAKS = ((0, 1.0, 13), (-53, .8, 12), (53, .8, 12), (-95, .6, 10), (95, .6, 10))   # offset, relative height, half width of the flat top: pavilion (21, 19 and 15 blocks) plus a 3-block walk on every side
PAVILION = {0: 21, 53: 19, 95: 15}                                       # measured outlines x 1.6, rounded up to a square (JINGSHAN_OSM_OUTLINES.json)
NAMES = {-95: 'Fulan Ting', -53: 'Jifang Ting', 0: 'Wanchun Ting', 53: 'Guanmiao Ting', 95: 'Zhoushang Ting'}   # west to east. Measured spacing is 79 and 149 m; drawn closer so that the five read as one hill. Relative heights are assumptions
HILL_W = 2*(95+10)+1+2*(2*math.floor(.6*MAIN)-2)                         # width of the +18 hill at its foot
def hill(h, slope, zc, xc=None):
    """Heights above ground {(x, z): blocks} of five stepped summits; slope = blocks outward for one block up."""
    out = {}; r = math.ceil(13+h*slope)+1; xc = ax(zc) if xc is None else xc
    for x in range(xc-95-r, xc+96+r):
        for z in range(zc-r, zc+r+1):
            v = max(math.floor(f*h+1e-9)-math.hypot(max(0, abs(x-xc-o)-t), max(0, abs(z-zc)-t))/slope for o, f, t in PEAKS); v = math.floor(v+1e-9)
            if v > 0: out[(x, z)] = v
    return out
def carve(b, zc, xc):
    """Layout option 2: cut the two notches and trim the foot of the north stairs so that the 9-block path runs through."""
    out = {}
    for (x, z), v in b.items():
        d = abs(x-xc)
        if d < LANE-2 and not NORTH_FACE <= z < SOUTH_FACE: continue
        if abs(d-LANE) <= 2 and z < zc: v = min(v, z-STAIR_N+1)
        if v > 0: out[(x, z)] = v
    return out
def main_hill(h=MAIN, s=2): zc = zc_(layout()); return carve(hill(h, s, zc), zc, ax(zc))
def relief(b, n):
    """Largest height difference in any n x n window that holds the summit and open ground."""
    zs = [z for _, z in b]; xs = [x for x, _ in b]; top = max(b.values()); c = min((k for k, v in b.items() if v == top)); lo = top
    for dx, dz in [(i, j) for i in range(-n+1, n, 3) for j in range(-n+1, n, 3)]: lo = min(lo, b.get((c[0]+dx, c[1]+dz), 0))
    return top-lo
OPTIONS = (('+18', 18, 2), ('+24', 24, 2), ('+46', 46, 2))               # proposal and the two heights kept for comparison, all around the same centre
def height_options():
    rows = []; lay = {r[0]: r for r in layout()}; f = lay['Jingshan']; zc = (f[2]+f[3]-1)//2; room = f[3]-f[2]
    for n, h, s in OPTIONS:
        raw = hill(h, s, zc); b = carve(raw, zc, ax(zc)); wn, ws = (max(b.get((x, f_), 0) for x in range(ax(zc)-LANE+3, ax(zc)+LANE-2)) for f_ in (NORTH_FACE, SOUTH_FACE-1)); zs = [z for _, z in raw]; xs = [x for x, _ in b]; on = lambda k: sum(1 for x, z in b if box(lay[k])[0] <= x < box(lay[k])[1] and box(lay[k])[2] <= z < box(lay[k])[3]); hit = [on(k) for k in ('Shouhuang Dian', 'Gerbang Shouhuang', 'Qiwang Lou')]; wet = sum(1 for x, z in b if z in MOAT and MOAT[z][0] <= x < MOAT[z][1]); d = max(zs)-min(zs)+1
        rows.append([n, h, GROUND+h, f'1:{s}', d, room, wn, ws, 'ya' if max(wn, ws) <= 8 and not sum(hit)+wet else 'TIDAK', relief(b, 128), relief(b, 512), max(xs)-min(xs)+1, len(b), sum(b.values()), *hit, wet])
    return rows
HEAD_H = ['option', 'height', 'top_y', 'slope', 'hill_depth', 'depth_available', 'north_wall', 'south_wall', 'fits', 'relief_128', 'relief_512', 'hill_width', 'area_blocks2', 'fill_blocks', 'blocks2_on_shouhuang_dian', 'blocks2_on_shouhuang_gate', 'blocks2_on_qiwang_lou', 'blocks2_in_moat']
zc_ = lambda lay: next((r[2]+r[3]-1)//2 for r in lay if r[0] == 'Jingshan')
def svg_plan(lay, F):
    k = 1.0; X0, X1, Z0, Z1 = 1960, 2760, 1360, 2290; px, py = 60, 74; X = lambda x: px+(x-X0)*k; Y = lambda z: py+(z-Z0)*k; t = []
    R = lambda b, f, st='#444', d='', op=1: t.append(f'<rect x="{X(max(b[0], X0)):.1f}" y="{Y(b[2]):.1f}" width="{(min(b[1], X1)-max(b[0], X0))*k:.1f}" height="{(b[3]-b[2])*k:.1f}" fill="{f}" fill-opacity="{op}" stroke="{st}"' + (f' stroke-dasharray="{d}"' if d else '') + '/>')
    T = lambda x, y, v, z=12, c='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>')
    R((X0, X1, Z0, Z1), '#faf8f2'); R((X0, X1, IC, Z1), '#efe2bd', 'none', '', .55); R((X0, X1, WALL-24, WALL), '#5f4d2e')
    for Q, f in ((MOAT, '#a9cbdc'), (g.raster(J, W+40, L+40), '#e9e2cf'), (PALACE, '#c9684d')):
        z = {x: north_edge(Q, x, x+1) for x in (X0, X1-1)}; t.append(f'<polygon points="{X(X0):.1f},{Y(z[X0]):.1f} {X(X1):.1f},{Y(z[X1-1]):.1f} {X(X1):.1f},{Y(Z1):.1f} {X(X0):.1f},{Y(Z1):.1f}" fill="{f}" stroke="#555"/>')
    t.append(f'<line x1="{X(X0)}" y1="{Y(IC)}" x2="{X(X1)}" y2="{Y(IC)}" stroke="#a5852f" stroke-width="2"/>')
    col = {'Jalan lingkar, koridor': '#d8c6ea', 'Jingshan': '#e3ecd8'}
    for r in lay: R(box(r), col.get(r[0], '#a5442f'), '#5c2117' if r[0] not in col else '#777')
    R((X0, X1, ROAD-STREET//2, ROAD+STREET//2+1), '#7a3f98', 'none'); zc = zc_(lay); f = next(r for r in lay if r[0] == 'Jingshan'); b = main_hill()
    for lv, c in ((1, '#b9d3a4'), (5, '#a0c287'), (9, '#86ad6b'), (14, '#6c9651')):
        for z in range(f[2], f[3]):
            xs = sorted(x for x in range(ax(zc)-130, ax(zc)+131) if b.get((x, z), 0) >= lv); s = None
            for i, x in enumerate(xs):
                if s is None: s = x
                if i+1 == len(xs) or xs[i+1] != x+1: t.append(f'<rect x="{X(s):.1f}" y="{Y(z):.1f}" width="{x+1-s}" height="1.2" fill="{c}"/>'); s = None
    for o, *_ in PEAKS: R((*g.bounds(ax(zc)+o, PAVILION[abs(o)]), *g.bounds(zc, PAVILION[abs(o)])), '#d9a441', '#6b4a10')
    [R((ax(zc)-LANE+3, ax(zc)+LANE-2, a, a+2), '#4a4a4a', 'none') for a in (NORTH_FACE, SOUTH_FACE-2)]
    t.append(f'<line x1="{X(ax(Z0)+.5):.1f}" y1="{Y(Z0)}" x2="{X(ax(Z1)+.5):.1f}" y2="{Y(Z1)}" stroke="#1f5fa8" stroke-width="1.3" stroke-dasharray="7 4"/>')
    lab = X(X1)+14; T(lab, Y(WALL-24)+14, 'Tembok utara Inner City (usulan)'); 
    for r in lay: T(lab, (Y(r[2])+Y(r[3]))/2+4, r[0]+('' if r[1] is None else f' {r[1]} × {r[3]-r[2]}') + f', Z {r[2]}–{r[3]}', 12, '#222', 'start', True)
    T(lab, Y(MOAT_N)+30, 'Moat (angka kerja)'); T(lab, Y(2270), 'Forbidden City'); T(X(X1)-8, Y(IC)-6, 'Garis utara Imperial City (usulan), Z 1880', 11, '#7a5f1c', 'end')
    for a, b_, n, *_ in gaps(lay):
        z0 = WALL if a == 'Tembok kota' else SOUTH_FACE if a.startswith('Dinding') else next(r[3] for r in lay if r[0] == a); xx = X(2095); t.append(f'<line x1="{xx}" y1="{Y(z0):.1f}" x2="{xx}" y2="{Y(z0+n):.1f}" stroke="#b3261e" stroke-width="2"/>'); T(xx-8, Y(z0+n/2)+4, n, 12, '#b3261e', 'end', True)
    y = Y(Z1)+24; T(px, y, 'Garis merah: jarak bersih, blok. Garis biru: sumbu utama 2,2° (ADR-005). Badan digambar sejajar grid; arahnya belum diputuskan.', 12, '#555'); T(px, y+18, 'Bukit +18 blok, lereng 1:2, lima puncak. Garis abu-abu tua: dinding penahan Alternatif 2.', 12, '#555')
    (F/'NORTH-AXIS-PLAN.svg').write_text(head(1190, 1064, 'Ruang utara istana: denah uji (PROPOSED)', 'Koordinat lokal, dalam blok. Utara di atas. Bukan izin bangun.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
head = lambda w, h, a, b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="sans-serif"><rect width="{w}" height="{h}" fill="#fff"/><text x="60" y="34" font-size="20" font-weight="bold" fill="#222">{a}</text><text x="60" y="54" font-size="12" fill="#555">{b}</text>'
def svg_section(F):
    k, X0, X1 = 1.0, 1370, 2330; t = []; px = 60
    T = lambda x, y, v, z=12, c='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>')
    for i, (n, h, s, note) in enumerate((('+18 (usulan)', 18, 2, 'Y 82: dinding penahan 7 dan 5 blok'), ('+24', 24, 2, 'Y 88: memerlukan dinding 13 dan 11 blok, melewati batas 8'), ('+46', 46, 2, 'Y 110: memerlukan dinding 35 dan 33 blok, serta menimpa aula Shouhuang dan moat'))):
        lay = layout(); y0 = 212+i*170; X = lambda z: px+(z-X0)*k; Y = lambda v: y0-(v-GROUND)*k; T(px, y0-116, f'Puncak {n}, {note}', 13, '#222', 'start', True)
        t.append(f'<rect x="{X(X0)}" y="{y0}" width="{(X1-X0)*k}" height="14" fill="#cbb78d"/>'); B = lambda a, b, v, f: t.append(f'<rect x="{X(a):.1f}" y="{Y(GROUND+v):.1f}" width="{(b-a)*k:.1f}" height="{v*k:.1f}" fill="{f}" stroke="#5c2117" stroke-width=".7"/>')
        B(WALL-24, WALL, 20, '#5f4d2e'); hh = {'Menara Lonceng': 77, 'Menara Genderang': 75, "Di'anmen": 24, 'Shouhuang Dian': 35, 'Gerbang Shouhuang': 20, 'Qiwang Lou': 24}
        for r in lay:
            if r[0] in hh: B(r[2], r[3], hh[r[0]], '#a5442f')
        r = lay[2]; t.append(f'<rect x="{X(r[2])}" y="{y0-2}" width="{r[3]-r[2]}" height="5" fill="#7a3f98"/>'); zc = zc_(lay); b = carve(hill(h, s, zc), zc, ax(zc)); q = [(z, b.get((ax(zc), z), 0)) for z in range(zc-130, zc+131)]
        t.append('<polygon points="' + ' '.join(f'{X(z):.1f},{Y(GROUND+v):.1f}' for z, v in q) + '" fill="#86ad6b" stroke="#3f6a2c" stroke-width=".8"/>'); t.append(f'<rect x="{X(zc-10)}" y="{Y(GROUND+h+27)}" width="21" height="27" fill="#d9a441" stroke="#6b4a10"/>')
        m = north_edge(MOAT, 2340, 2341); t.append(f'<rect x="{X(m)}" y="{y0+2}" width="80" height="7" fill="#6fa8c4"/>'); w = north_edge(PALACE, 2340, 2341); B(w, w+41, 50, '#a5442f')
        if i == 0:
            for r in lay:
                if r[0] in hh: T(X((r[2]+r[3])/2), Y(GROUND+hh[r[0]])-(18 if r[0] == 'Shouhuang Dian' else 5), {'Gerbang Shouhuang': 'gerbang', 'Qiwang Lou': 'Qiwang'}.get(r[0], r[0]), 11, '#5c2117', 'middle')
            T(X(zc), Y(GROUND+h+27)-5, 'Jingshan', 11, '#2f4d27', 'middle'); T(X(w+20), Y(GROUND+50)-5, 'Shenwumen', 11, '#5c2117', 'middle'); T(X(ROAD), y0+28, 'jalan', 11, '#4a1f66', 'middle'); T(X(m+40), y0+28, 'moat', 11, '#2c6480', 'middle'); T(X(WALL-12), y0+28, 'tembok', 11, '#5f4d2e', 'middle')
    T(px, 590, 'Kiri utara, kanan selatan. Skala tegak dan mendatar sama. Bagian tegak bukit adalah dinding penahan. Tinggi menara × 1,6;', 12, '#555'); T(px, 607, "tinggi Di'anmen, Shouhuang, Qiwang Lou, tembok, dan paviliun adalah perkiraan gambar.", 12, '#555')
    (F/'JINGSHAN-HEIGHT-SECTION.svg').write_text(head(1080, 626, 'Penampang poros utara: tiga pilihan tinggi Jingshan (PROPOSED)', 'Sepanjang sumbu utama, dalam blok. Bukan izin bangun.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def main():
    print('modern outlines, metres:', {k: tuple(round(x, 1) for x in v) for k, v in M.items()}); print('at 1.6:', {k: size(k) for k in M})
    pal = north_edge(PALACE, 2340, 2341); print(f'palace wall on the axis Z {pal}: {pal-WALL} blocks from the city wall; moat Z {MOAT_N} along the hill strip: {MOAT_N-WALL} blocks'); lay = layout(); co, cl = [], []
    for lab in ('utama',):
        for r in lay:
            b = box(r); c = ((b[0]+b[1]-1)//2, (b[2]+b[3]-1)//2); co.append([lab, r[0], '-' if r[1] is None else r[1], r[3]-r[2], *c, *b, c[0]+21500, c[1]-5000]); print('  ', co[-1])
        for q in gaps(lay): cl.append([lab, *q]); print('     gap', q)
    H_ = height_options(); print('largest square between the towers with the road in place:', ROAD-STRIP//2-WALL-64-size('Menara Lonceng')[1]-size('Menara Genderang')[1])
    for r in H_: print('  ', dict(zip(HEAD_H, r)))
    ring = sum(b-a for a, b in MOAT.values())-sum(b-a for a, b in g.raster(J, W+40, L+40).values()); print('moat water area', ring, 'blocks2; soil from Y 64 down to a bed at Y 57:', ring*7)
    D = json.load(open(S3.parents[1]/'SITE_PLACEMENT_MASTER.json', encoding='utf-8'))['fixed_placements']; low = min(p['bounds']['z_min']+5000 for p in D if p['region'] == 'qing'); print('northernmost retained parcel starts at local Z', low, '-> clear of the study area by', low-MOAT_N)
    if '--out' in sys.argv:
        F = Path(sys.argv[sys.argv.index('--out')+1])
        for n, hd, rw in (('NORTH_AXIS_COORDINATES.csv', ['case', 'item', 'width_x', 'depth_z', 'centre_x', 'centre_z', 'x_min', 'x_max_exclusive', 'z_min', 'z_max_exclusive', 'world_x', 'world_z'], co), ('NORTH_AXIS_CLEARANCES.csv', ['case', 'from', 'to', 'clear_grid_body', 'clear_axis_body', 'required', 'ok'], cl), ('JINGSHAN_HEIGHT_OPTIONS.csv', HEAD_H, H_)):
            with open(F/n, 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow(hd); w.writerows(rw)
        svg_plan(lay, F); svg_section(F)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
