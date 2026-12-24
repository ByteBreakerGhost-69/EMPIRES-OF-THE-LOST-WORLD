#!/usr/bin/env python3
"""Closing audit of layout option 2 (ADR-008, PROPOSED): detailed retaining walls, their relation to the moat, and the whole Shouhuang complex.
Reads project data only; places no block. Wall figures are hand calculations with ASSUMED soil and 1 block = 1 m. Nothing here verifies the structure. Usage: final_audit.py [--out FOLDER]"""
import csv, json, math, sys
from pathlib import Path
import alternative2_audit as a2, wall_revision as rev
n, g = a2.n, a2.g; H = Path(__file__).resolve().parent; XC, ZC, HALL, GATE, QI = a2.XC, a2.ZC, a2.HALL, a2.GATE, a2.QI; DI = n.box(a2.LAY["Di'anmen"]); S = n.S
# ---------------------------------------------------------------- 1. OLD retaining walls, SUPERSEDED / NOT FOR CONSTRUCTION: kept as history. The revised walls are in wall_revision.py.
GWAT, SLAB, BETA = 9.81, 2, math.atan(.5); DESIGN = {'utara': dict(h=7, stem=3, base=11, face=n.NORTH_FACE), 'selatan': dict(h=5, stem=2, base=9, face=n.SOUTH_FACE)}; EARLY = {'utara': (7, 4), 'selatan': (5, 3)}
TARGET = {'normal': (1.5, 2.0), 'terganggu': (1.3, 1.5), 'ekstrem': (1.1, 1.3)}     # sliding, overturning; assumed targets
def ka(phi): c, f = math.cos(BETA), math.cos(math.radians(phi)); r = math.sqrt(max(0, c*c-f*f)); return c*(c-r)/(c+r)
def wall(h, stem, base, phi=30, back=0.0, front=0.0, q=5.0, moist=19.0, sat=20.5, stone=23.0, mu=.5):
    """Wall with a base slab whose heel lies under the hill; Rankine thrust on the plane through the heel. back and front = water above the underside of the slab."""
    heel = base-stem; Hv = h+SLAB+heel*math.tan(BETA); K = ka(phi); m = 600; dz = Hv/m; Ph = Pv = Mo = 0; sv = q
    for i in range(m):
        y = Hv-(i+.5)*dz; wet = y < back; w = (sat-GWAT if wet else moist)*dz; p = K*(sv+w/2)*dz; sv += w; Ph += p*math.cos(BETA); Pv += p*math.sin(BETA); Mo += p*math.cos(BETA)*y
        if wet: u = GWAT*(back-y)*dz; Ph += u; Mo += u*y
    Ph -= GWAT*front**2/2; Mo -= GWAT*front**3/6; ws = max(0, min(h, back-SLAB)); top = moist*heel*heel*math.tan(BETA)/2; fill = heel*(moist*(h-ws)+sat*ws); W = stone*stem*h+stone*base*SLAB+fill+top; M = stone*stem*h*stem/2+stone*base*SLAB*base/2+fill*(stem+heel/2)+top*(stem+heel*2/3)
    U = GWAT*(back+front)/2*base; Mu = GWAT*front*base*base/2+GWAT*(back-front)*base/2*base*2/3; N = W+Pv-U; R = M+Pv*base; e = base/2-(R-Mu-Mo)/N; press = N/base*(1+6*e/base) if e <= base/6 else 2*N/(3*(base/2-e)) if e < base/2 else 9999; return round(mu*N/Ph, 2), round(R/(Mo+Mu), 2), round(press)
def wall_cases():
    rows = []
    for k, d in DESIGN.items():
        full = d['h']+SLAB
        for lab, level, back in (('Pengering bekerja, tanah lembap', 'normal', 0), ('Pengering tersumbat sebagian, air setengah tinggi', 'terganggu', full/2), ('Pengering tersumbat penuh, air sampai bibir dinding', 'ekstrem', full)):
            for phi in (30, 35): r = wall(d['h'], d['stem'], d['base'], phi, back); t = TARGET[level]; rows.append([k, d['stem'], d['base'], lab, phi, *r, *t, 'ya' if r[0] >= t[0] and r[1] >= t[1] else 'TIDAK'])
        e = EARLY[k]; r = wall(e[0], e[1], e[1], 30, 0); rows.append([k+' (rancangan sebelumnya)', e[1], e[1], 'Pengering bekerja, tanah lembap', 30, *r, 1.5, 2.0, 'ya' if r[0] >= 1.5 and r[1] >= 2 else 'TIDAK'])
    return rows
def slip(h, base, phi, c, ru, gam=19.0):
    """Simplified Bishop on circles that pass below the base slab; the lowest factor found. The wall is taken as soil, so this only looks at the ground around it."""
    top = lambda x: 0 if x < 0 else min(18.0, h+x/2); best = 9; tan = math.tan(math.radians(phi))
    for cx in range(-14, 10, 2):
        for cy in range(8, 48, 3):
            for bottom in (-3, -5, -8, -12):
                R = cy-bottom; f = lambda x: cy-math.sqrt(max(0, R*R-(x-cx)**2)); xs = [cx-R+i*.5 for i in range(int(4*R)+1)]; xs = [x for x in xs if abs(x-cx) < R and f(x) < top(x)]
                if len(xs) < 12 or min(xs) > -.5 or f(0) > -SLAB or f(base) > -SLAB: continue
                sl = [(gam*(top(x)-f(x))*.5, math.asin(max(-1, min(1, (x-cx)/R)))) for x in xs]; drive = sum(w*math.sin(a) for w, a in sl); F = 1.5
                if drive <= 0: continue
                for _ in range(25): F = sum((c*.5+w*(1-ru)*tan)/(math.cos(a)*(1+math.tan(a)*tan/F)) for w, a in sl if math.cos(a)*(1+math.tan(a)*tan/F) > .1)/drive
                best = min(best, F)
    return round(best, 2)
def runoff():
    """Rational formula and Manning; rain, runoff share and roughness are assumptions."""
    area = len(a2.B); q = .6*100/3.6e6*area; A, P, s = 3*1.0, 5.0, 1/265; cap = A*(A/P)**(2/3)*math.sqrt(s)/.03; return area, round(q, 2), round(cap, 1)
def moat_levels():
    """Outlet invert 62, drain invert at the walls 63, slab underside 62, weep holes at 64."""
    rows = []
    for w in (61, 62, 63, 64):
        back = max(0, w-62); v = [wall(DESIGN[k]['h'], DESIGN[k]['stem'], DESIGN[k]['base'], 30, back, back) for k in DESIGN]; rows.append([w, 62-w, max(0, w-63), back, 64-w, v[0][0], v[0][1], v[1][0], v[1][1], ['mengalir bebas', 'batas: muka air rata dengan dasar saluran', 'air balik sampai kaki dinding', 'air rata dengan tanah: banjir'][w-61]])
    return rows
# ---------------------------------------------------------------- 2. Shouhuang complex
def outlines():
    d = json.load(open(H/'SHOUHUANG_OSM_OUTLINES.json', encoding='utf-8'))['outlines']; o = json.load(open(H/'JINGSHAN_OSM_OUTLINES.json', encoding='utf-8'))['outlines']['Wanchun Ting']['nodes']; mid = lambda v: (min(v)+max(v))/2; a0, b0 = mid([a for a, _ in o]), mid([b for _, b in o]); kx, ky, t = 111320*math.cos(math.radians(39.925)), 111040.25, math.radians(2.2); out = {}
    for k, v in d.items(): q = [((b-b0)*kx, (a-a0)*ky) for a, b in v['nodes']]; u = [x*math.cos(t)+y*math.sin(t) for x, y in q]; w = [y*math.cos(t)-x*math.sin(t) for x, y in q]; out[k] = (min(u), max(u), min(w), max(w))
    return out
M = outlines(); size = lambda k: (n.odd((M[k][1]-M[k][0])*S), n.odd((M[k][3]-M[k][2])*S)); MIR = lambda b: (HALL[0]+HALL[1]-b[1], HALL[0]+HALL[1]-b[0], b[2], b[3])
OUTER = (2217, 2456, 1912, 2005); INNER = (2246, 2427, 1927, 2005); SW = size('Dapur suci barat (神厨)'); SC = size('Bangunan sudut barat daya'); PF = size('Gapura selatan (牌坊)')
KITCHEN = (2222, 2222+SW[0], 1932, 1932+SW[1]); WELL = (2222, 2231, 1918, 1927); CORNER = (2220, 2220+SC[0], 1971, 1971+SC[1]); PAIFANG_W = (2206, 2206+PF[1], 2006, 2006+PF[0]); PAIFANG_E = (2470, 2470+PF[1], 2006, 2006+PF[0]); GATE_W = (2236, 2241, 2002, 2005); BUTCHER = (2462, 2471, 1980, 1989)
IN, OPT = 'Masuk rancangan', 'OPTIONAL / UNRESOLVED'
SEC, MAP_, ASM = 'sumber sekunder', 'peta modern', 'asumsi desain'
# part, box, state, basis of the name, of the size and of the position. Nothing here is a survey of 1790.
PLACED = [('Dapur suci (神厨), barat', KITCHEN, IN, SEC, MAP_, SEC), ('Gudang suci (神库), timur', MIR(KITCHEN), IN, SEC, MAP_, SEC), ('Paviliun sumur barat (井亭)', WELL, IN, SEC, ASM, SEC), ('Paviliun sumur timur (井亭)', MIR(WELL), IN, SEC, ASM, SEC), ('Bangunan sudut barat daya', CORNER, IN, ASM, MAP_, MAP_), ('Bangunan sudut tenggara', MIR(CORNER), IN, ASM, MAP_, MAP_), ('Paviliun kurban (宰牲亭)', BUTCHER, IN, SEC, ASM, SEC), ('Gapura barat (牌坊)', PAIFANG_W, OPT, SEC, MAP_, ASM), ('Gapura timur (牌坊)', PAIFANG_E, OPT, SEC, MAP_, ASM)]; SIDE_GATES = [GATE_W, MIR(GATE_W)]
def yards():
    """Can a 5-block walk go from each side gate through its yard to the north strip and meet the other side?"""
    o, i = OUTER, INNER; wall_ = lambda x, z: x < o[0]+2 or x >= o[1]-2 or z < o[2]+2 or (z >= o[3]-3 and not any(q[0] <= x < q[1] for q in SIDE_GATES)) or i[0] <= x < i[1] and z >= i[2]; solid = [b for _, b, s, *_ in PLACED if s == IN]
    G = {(x, z) for x in range(o[0], o[1]) for z in range(o[2], o[3]) if not wall_(x, z) and not any(b[0] <= x < b[1] and b[2] <= z < b[3] for b in solid)}; w = a2.spread(a2.fits(G, 5), (SIDE_GATES[0][0], o[3]-5)); return (SIDE_GATES[1][0], o[3]-5) in w, i[0]-CORNER[1], i[2]-o[2]-2
OPEN_BAY = 9                                                             # a paifang of 27 blocks: posts 2, bays 5 / 9 / 5
def posts(b): z = b[2]; return [(b[0], b[1], z+i, z+i+2) for i in (0, 7, 18, 25)]
def chain():
    """What the full sequence south of Di'anmen needs along the axis at 1.6, against what exists."""
    h, gt, wall_, pf = M['Aula utama (寿皇殿)'], M['Gerbang Shouhuang (寿皇门)'], M['Tembok luar'], M['Gapura selatan (牌坊)']; seq = [('Halaman belakang aula', wall_[3]-h[3]), ('Aula utama', h[3]-h[2]), ('Halaman dalam', h[2]-gt[3]), ('Gerbang Shouhuang', gt[3]-gt[2]), ('Halaman luar selatan', gt[2]-wall_[2]), ('Lapangan gapura', wall_[2]-pf[3]), ('Gapura selatan', pf[3]-pf[2])]; have = [HALL[2]-OUTER[2], HALL[3]-HALL[2], GATE[2]-HALL[3], GATE[3]-GATE[2], 0, 0, 0]; return [[k, round(m, 1), round(m*S), v] for (k, m), v in zip(seq, have)]
def gain():
    """Blocks that every permitted change could free south of the gate."""
    return [['Gerbang digeser ke utara sampai batas 23 blok', 1, 'Boleh menurut pengecualian, tetapi halaman menjadi 23'], ['Dinding utara masuk lebih dalam sampai batas 8 blok', 2, 'Setiap 2 blok ruang menaikkan dinding 1 blok; batas tinggi yang Anda tetapkan 7'], ['Cadangan selatan 6 blok', 6, 'Hanya berguna bila bukit digeser; keduanya dilarang'], ['Jalur pemeliharaan 9 blok', 9, 'Dilarang dikurangi']]
def rect_gap(a, b): return math.hypot(max(0, b[0]-a[1], a[0]-b[1]), max(0, b[2]-a[3], a[2]-b[3]))
def complex_checks():
    over = lambda a, b: a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]; big = [('aula', HALL), ('gerbang', GATE), ("Di'anmen", DI), ('Qiwang Lou', QI)]; op, cov, *_ = a2.drains(); hill = a2.B; rows = []
    for k, b, *why in PLACED: cells = [(x, z) for x in range(b[0], b[1]) for z in range(b[2], b[3])]; rows.append([k, *why, b[1]-b[0], b[3]-b[2], (b[0]+b[1]-1)//2, (b[2]+b[3]-1)//2, *[round(rect_gap(b, r)) for _, r in big], sum(c in hill or c in op for c in cells)+sum(over(b, r) for _, r in big)+sum(over(b, r) for q, r, *_ in PLACED if q != k)])
    solid = [p for q in (PAIFANG_W, PAIFANG_E) for p in posts(q)]; G = {(x, z) for x, z in a2.ground(op) if not any(p[0] <= x < p[1] and p[2] <= z < p[3] for p in solid)}; loop = {}
    for side in (-1, 1):
        c = a2.fits(G, 9); s = (GATE[0]+(GATE[1]-GATE[0]-9)//2, GATE[3]); seen = a2.spread(c, s, lambda k: (k[0]-s[0])*side >= -3); q = PAIFANG_W if side < 0 else PAIFANG_E; loop[side] = (any(z >= QI[3] and QI[0] <= x < QI[1] for x, z in seen), any(q[0] <= x < q[1] and z == q[2]+9 for x, z in seen))
    five = a2.spread(a2.fits(G, 5), ((QI[0]+QI[1])//2, QI[3]+4)); doors = [any((x, 2005) in five for x in range(b[0], b[1])) for b in SIDE_GATES]; street = OUTER[2]-DI[3]; return rows, loop, doors, street
def needs():
    """Every part of the complex: measured size, size at 1.6 and what happens to it in the recommended layout."""
    r = []; add = lambda k, m, w, st, why: r.append([k, m, w, st, why]); f = lambda k: (f'{M[k][1]-M[k][0]:.1f} × {M[k][3]-M[k][2]:.1f}', f'{size(k)[0]} × {size(k)[1]}')
    add('Aula utama (寿皇殿)', *f('Aula utama (寿皇殿)'), 'Terpenuhi', 'Tidak digeser'); add('Gerbang Shouhuang (寿皇门)', *f('Gerbang Shouhuang (寿皇门)'), 'Terpenuhi', 'Letak Alternatif 2'); add('Halaman dalam', '50,2 panjang', '80', 'Dimampatkan', '24 blok, 30 persen dari skala istana'); add('Tembok dalam', *f('Tembok dalam'), 'Dimampatkan', 'Lebar penuh 181; panjang 78'); add('Halaman luar barat dan timur', '13,6 lebar', '22', 'Masuk rancangan', '27 blok, sedikit lebih lebar'); add('Halaman luar utara', '18,2', '29', 'Dimampatkan', '15 blok sampai muka luar tembok'); add('Halaman luar selatan', '43,9', '70', 'Tidak tertampung', 'Tidak ada ruang di selatan gerbang')
    for k in ('Dapur suci barat (神厨)', 'Gudang suci timur (神库)', 'Bangunan sudut barat daya', 'Bangunan sudut tenggara'): add(k, *f(k), 'Masuk rancangan', 'Ukuran dari peta modern; nama dan fungsi asumsi' if 'sudut' in k else 'Ukuran dari peta modern; pencocokan nama belum pasti')
    add('Dua paviliun sumur (井亭)', 'tidak ditemukan', '9 × 9', 'Masuk rancangan', 'Ukuran asumsi desain'); add('Paviliun kurban (宰牲亭)', 'tidak ditemukan', '9 × 9', 'Masuk rancangan', 'Ukuran asumsi desain; di luar tembok timur'); add('Dua pintu samping tembok selatan', 'tidak ditemukan', '5 lebar', 'Masuk rancangan', 'Lebar dan letak asumsi desain; terbuka ke jalur depan'); add('Gapura barat dan timur (牌坊)', '16,9 × 2,9, menurut gapura selatan', '27 × 5', OPT, 'Lahan tidak dialokasikan; bisa dibuka kembali dengan bukti atau kebutuhan kuat'); add('Gapura selatan (牌坊)', *f('Gapura selatan (牌坊)'), 'Tidak tertampung', 'Usul: relief pada dinding penahan utara'); add('Pintu utama selatan (砖城门)', 'tidak ditemukan', '–', 'Tidak tertampung', 'Menyatu dengan gerbang Shouhuang')
    for k, why in (('Aula samping timur (配殿)', 'Kedalaman halaman 34, perlu 39'), ('Aula samping barat (配殿)', 'Sama'), ('Paviliun prasasti timur (碑亭)', 'Muat secara fisik, tetapi hanya 3–4 blok dari aula'), ('Paviliun prasasti barat (碑亭)', 'Sama'), ('Aula sayap barat (朵殿)', 'Muat secara fisik, menempel pada aula; pasangan timurnya tidak ada di data')): add(k, *f(k), 'Tidak tertampung', why)
    return r
# ---------------------------------------------------------------- 3. drawings
def pen(): t = []; return t, (lambda x, y, v, z=12, c='#222', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>'))
def svg_plan(F):
    k = 2.9; X0, X1, ZA, ZB = 2180, 2502, 1862, 2174; px, py = 60, 74; t, T = pen(); X = lambda x: px+(x-X0)*k; Y = lambda z: py+(z-ZA)*k; R = lambda b, f, st='none', op=1, w=1: t.append(f'<rect x="{X(b[0]):.1f}" y="{Y(b[2]):.1f}" width="{(b[1]-b[0])*k:.1f}" height="{(b[3]-b[2])*k:.1f}" fill="{f}" stroke="{st}" fill-opacity="{op}" stroke-width="{w}"/>')
    def runs(cells, f):
        by = {}
        for x, z in cells:
            if X0 <= x < X1 and ZA <= z < ZB: by.setdefault(z, []).append(x)
        for z, xs in by.items():
            xs.sort(); s = xs[0]
            for u, w in zip(xs, xs[1:]+[None]):
                if w != u+1: R((s, u+1, z, z+1.08), f); s = w
    R((X0, X1, ZA, ZB), '#f6f0e0', '#555'); E = {w: {x: n.north_edge(a2.lo.MO[w], x, x+1) for x in range(X0, X1)} for w in (0, 6)}; runs([(x, z) for x in range(X0, X1) for z in range(E[6][x]-6, E[6][x])], '#f3c9a5'); runs([(x, z) for x in range(X0, X1) for z in range(E[6][x], E[0][x])], '#cfe2ec'); runs([(x, z) for x in range(X0, X1) for z in range(E[0][x], ZB)], '#8fbad0')
    op, cov, *_ = a2.drains(); G = a2.ground(op); c = a2.fits(G, 9); seen = a2.spread(c, (GATE[0]+17, GATE[3])); L = set()
    for x, z in seen: L.update((x+i, z+j) for i in range(9) for j in range(9))
    runs([(x, z) for x, z in L if x not in E[6] or z < E[6][x]-6], '#e9e0f1'); R((OUTER[0], OUTER[1], OUTER[2], OUTER[3]), '#efe2bd'); R((INNER[0], INNER[1], INNER[2], INNER[3]), '#f7efd8')
    for lv in range(1, 19, 2): runs([q for q, v in a2.B.items() if v >= lv], f'rgb({186-lv*5},{212-lv*5},{158-lv*5})')
    runs(op, '#2f7fb0'); runs(cov, '#8a8fb5'); R((XC-95, XC+96, ZC-2, ZC+3), '#efe3bd')
    for a, b in a2.LANES: zz = [z for z in range(2000, 2130) if a2.at((a+b)//2, z)]; R((a, b, min(zz), max(zz)+1), '#efe3bd', '#8a7435')
    for d, s in (('utara', 1), ('selatan', -1)): q = rev.NEW[d]; z = DESIGN[d]['face']; R((a2.NOTCH[0], a2.NOTCH[-1]+1, *sorted((z, z+s*q['base']))), '#4a4a4a', 'none', .22); R((a2.NOTCH[0], a2.NOTCH[-1]+1, *sorted((z, z+s*q['stem'][-1]))), '#4a4a4a')
    for o, *_ in n.PEAKS: w = n.PAVILION[abs(o)]; R((*g.bounds(XC+o, w), *g.bounds(ZC, w)), '#d9a441', '#6b4a10'); T(X(XC+o+.5), Y(ZC)-w*k/2-4, n.NAMES[o].split()[0], 11, '#222', 'middle', True); T(X(XC+o+.5), Y(ZC)+5, f'+{a2.at(XC+o, ZC)}', 10.5, '#222', 'middle')
    wallc = '#9c5a45'; o_, i_ = OUTER, INNER; [R(b, wallc) for b in ((o_[0], o_[1], o_[2], o_[2]+2), (o_[0], o_[0]+2, o_[2], o_[3]), (o_[1]-2, o_[1], o_[2], o_[3]), (o_[0], GATE[0], o_[3]-3, o_[3]), (GATE[1], o_[1], o_[3]-3, o_[3]), (i_[0], i_[0]+2, i_[2], i_[3]), (i_[1]-2, i_[1], i_[2], i_[3]), (i_[0], HALL[0], i_[2], i_[2]+2), (HALL[1], i_[1], i_[2], i_[2]+2))]; [R(b, '#f7efd8', wallc) for b in SIDE_GATES]
    for b, lab, z in ((DI, "Di'anmen", 11), (HALL, 'Aula Shouhuang', 13), (GATE, 'Gerbang', 11.5), (QI, 'Qiwang Lou', 11)): R(b, '#a5442f', '#5c2117'); T(X((b[0]+b[1])/2), Y((b[2]+b[3])/2)+4, lab, z, '#fff', 'middle', True)
    for i, (k_, b, state, nm, sz, ps) in enumerate(PLACED):
        if state == OPT: continue                                         # not part of the design: no land is allocated, so nothing is drawn
        R(b, '#c9684d' if ASM not in (nm, sz) else '#e3b7a4', '#5c2117')
        T(X((b[0]+b[1])/2), Y((b[2]+b[3])/2)+4, i+1, 11, '#fff' if ASM not in (nm, sz) else '#5c2117', 'middle', True)
    def dim(x, z0, z1, v, a='start'): t.append(f'<line x1="{X(x):.1f}" y1="{Y(z0):.1f}" x2="{X(x):.1f}" y2="{Y(z1):.1f}" stroke="#b3261e" stroke-width="2"/>'); T(X(x)+(5 if a == 'start' else -5), Y((z0+z1)/2)+4, v, 11.5, '#b3261e', a, True)
    dim(2395, DI[3], OUTER[2], '21 jalan'); dim(2300, HALL[3], GATE[2], '24', 'end'); dim(GATE[1]-8, GATE[3], GATE[3]+9, '9'); m = E[6][QI[0]+6]; dim(QI[0]+6, QI[3], m, '30 = saluran 3 + jalan 21 + cadangan 6'); y = Y(ZB)+22
    items = [('#4a4a4a', 'Dinding penahan (revisi); bayangannya telapak terbesar'), ('#e9e0f1', 'Dilalui jalur 9 blok, menerus'), ('#2f7fb0', 'Saluran terbuka'), ('#8a8fb5', 'Saluran tertutup'), ('#f3c9a5', 'Cadangan 6 blok, tanpa bangunan'), ('#cfe2ec', 'Moat bila melebar 6'), ('#efe2bd', 'Halaman luar samping dan utara'), ('#f7efd8', 'Halaman dalam'), ('#e3b7a4', 'Nama atau ukuran masih asumsi desain')]
    for i, (f, v) in enumerate(items): x = px+(i % 3)*318; yy = y+(i//3)*20; t.append(f'<rect x="{x}" y="{yy-10}" width="20" height="12" fill="{f}" stroke="#777"/>'); T(x+27, yy, v, 11.5)
    yy = y+66; T(px, yy, '1 dapur suci · 2 gudang suci · 3, 4 paviliun sumur · 5, 6 bangunan sudut · 7 paviliun kurban. Gapura barat dan timur berstatus OPTIONAL / UNRESOLVED dan tidak digambar.', 11.5, '#555')
    (F/'ALTERNATIVE-2-FINAL-PLAN.svg').write_text(n.head(int(px*2+(X1-X0)*k), int(yy+20), 'Alternatif 2: denah akhir (PROPOSED)', 'Koordinat lokal, dalam blok. Utara di atas. Kompleks Shouhuang belum lengkap: sisi selatannya tidak tertampung. Bukan izin bangun.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def svg_section(F):
    k = 2.55; Z0, Z1 = 1862, 2262; y0 = 330; t, T = pen(); X = lambda z: 60+(z-Z0)*k; Y = lambda y: y0-(y-64)*k; R = lambda a, b, lo, hi, f, st='none': t.append(f'<rect x="{X(a):.1f}" y="{Y(hi):.1f}" width="{(b-a)*k:.1f}" height="{(hi-lo)*k:.1f}" fill="{f}" stroke="{st}"/>'); R(Z0, Z1, 52, 64, '#cbb78d'); e0 = n.north_edge(n.MOAT, XC, XC+1); e6 = a2.EDGE[6][XC]; inner = e0+80; R(e6, e0, 57, 64, '#f6f0e0'); R(e6, e0, 57, 62.3, '#cfe2ec', '#7fa9c0'); R(e0, inner, 57, 64, '#fff'); R(e0, inner, 57, 62.3, '#8fbad0')
    t.append(f'<line x1="60" y1="{Y(58):.1f}" x2="{X(Z1):.1f}" y2="{Y(58):.1f}" stroke="#2c6480" stroke-dasharray="6 4"/>'); T(X(Z1)-4, Y(58)+12, 'air tanah acuan Y 58', 10.5, '#2c6480', 'end')
    for z in range(2000, 2130):
        v = a2.at(XC, z)
        if v: R(z, z+1.05, 64, 64+v, '#86ad6b')
    for d, s in (('utara', 1), ('selatan', -1)): q = rev.NEW[d]; f = DESIGN[d]['face']; R(*sorted((f-2*s*q['spread'], f+s*(q['base']+2))), 59, 62, '#a39d8e'); R(*sorted((f, f+s*q['base'])), 62, 64, '#4a4a4a'); [R(*sorted((f, f+s*w)), 64+i, 65.02+i, '#4a4a4a') for i, w in enumerate(q['stem'])]; [R(z, z+1.05, 64, 64+a2.at(XC, z), '#4a4a4a') for z in range(*sorted((f, f+s*q['stem'][-1])))]
    for a, b in ((n.NORTH_FACE-3, n.NORTH_FACE), (n.SOUTH_FACE, n.SOUTH_FACE+3), (QI[3], QI[3]+3)): R(a, b, 63, 64, '#2f7fb0')
    P = n.north_edge(n.PALACE, XC, XC+1)
    for (a, b), h, lab, c in (((DI[2], DI[3]), 24, "Di'anmen", '#a5442f'), ((OUTER[2], OUTER[2]+2), 8, '', '#9c5a45'), ((HALL[2], HALL[3]), 35, 'Aula Shouhuang', '#a5442f'), ((GATE[2], GATE[3]), 20, 'Gerbang', '#a5442f'), ((QI[2], QI[3]), 24, 'Qiwang Lou', '#a5442f'), ((P, min(Z1, P+41)), 50, 'Shenwumen', '#a5442f'), ((ZC-10, ZC+11), 0, '', '')):
        if c: R(a, b, 64, 64+h, c, '#5c2117'); T(X((a+b)/2) if lab != 'Shenwumen' else X(Z1), Y(64+h)-6, lab, 11.5, '#5c2117', 'middle' if lab != 'Shenwumen' else 'end', True)
    R(ZC-10, ZC+11, 82, 109, '#d9a441', '#6b4a10'); T(X(ZC+.5), Y(109)-6, 'Wanchun, puncak bukit Y 82', 11.5, '#6b4a10', 'middle', True); R(e6-6, e6, 64, 65, '#e08a3c')
    def dim(a, b, v, r=0): y = y0+44+r*24; t.append(f'<line x1="{X(a):.1f}" y1="{y}" x2="{X(b):.1f}" y2="{y}" stroke="#b3261e" stroke-width="2"/>'); T(X((a+b)/2), y+14, v, 11, '#b3261e', 'middle', True)
    dim(DI[3], OUTER[2], '21'); dim(HALL[3], GATE[2], '24'); dim(GATE[3], GATE[3]+9, '9'); dim(n.NORTH_FACE, n.SOUTH_FACE, 'bukit 75'); dim(QI[3]+3, QI[3]+24, '21'); dim(e6-6, e6, '6', 1); dim(e6, e0, '6'); dim(e0, inner, 'moat 80'); T(60, y0+104, 'Kiri utara, kanan selatan, sepanjang kolom Wanchun. Skala tegak dan mendatar sama. Biru muda: moat bila melebar 6. Oranye: cadangan 6 blok.', 12, '#555'); T(60, y0+122, 'Muka air moat Y 62,30 mengikuti usulan Sistem C (ADR-007, Proposed); dasar moat Y 57 masih acuan. Dinding memakai revisi; abu-abu muda bantalan. Tinggi bangunan perkiraan.', 12, '#555')
    (F/'ALTERNATIVE-2-FINAL-SECTION.svg').write_text(n.head(1140, y0+142, 'Alternatif 2: penampang akhir pada poros (PROPOSED)', "Dari Di'anmen sampai Shenwumen, dalam blok. Bukan izin bangun.")+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def svg_detail(F):
    k = 17; t, T = pen()
    for name, y0, left in (('utara', 330, 60), ('selatan', 700, 60)):
        d = DESIGN[name]; h, st, ba = d['h'], d['stem'], d['base']; X = lambda x: left+(x+12)*k; Y = lambda y: y0-(y-64)*k; R = lambda a, b, lo, hi, f, sk='none', op=1: t.append(f'<rect x="{X(a):.1f}" y="{Y(hi):.1f}" width="{(b-a)*k:.1f}" height="{(hi-lo)*k:.1f}" fill="{f}" stroke="{sk}" fill-opacity="{op}"/>'); T(60, y0-226, f'Dinding {name}: tinggi {h}, badan {st}, telapak {ba} × {SLAB}', 14, '#222', 'start', True); R(-12, 24, 60, 64, '#cbb78d'); top = lambda i: h+i//2
        for i in range(0, 24): R(i, i+1.02, 64, 64+min(18, top(i)), '#a08a5c' if i < ba+2 else '#8f7a4e'); R(i, i+1.02, 64+min(18, top(i))-.5, 64+min(18, top(i)), '#5f8f45')
        R(st, st+1, 64, 64+h-1, '#d9d2c0', '#8a8a8a'); R(st, ba, 64, 64.45, '#d9d2c0', '#8a8a8a'); R(0, ba, 62, 64, '#6a6a6a', '#333'); R(ba-1, ba, 61, 62, '#6a6a6a', '#333'); [R(i, i+1, 64, 64+top(i), '#6a6a6a', '#333') for i in range(st)]; R(0, 1, 64+h, 64+h+1, '#b98a4a', '#333'); R(st, st+1, 64+h-1+st//2, 64+h+st//2, '#2f7fb0', '#205a80')
        R(-3, 0, 63, 64, '#fff'); R(-3, 0, 63, 63.5, '#2f7fb0'); t.append(f'<line x1="{X(0):.1f}" y1="{Y(64.75):.1f}" x2="{X(st):.1f}" y2="{Y(64.75):.1f}" stroke="#9fd0ea" stroke-width="5"/>'); t.append(f'<circle cx="{X(st+.5):.1f}" cy="{Y(64.55):.1f}" r="6" fill="#fff" stroke="#205a80" stroke-width="2"/>')
        for lv, c, lab in ((62, '#2c6480', 'moat Y 62'), (58, '#2c6480', '')):
            if lab: t.append(f'<line x1="{X(-12):.1f}" y1="{Y(lv):.1f}" x2="{X(0):.1f}" y2="{Y(lv):.1f}" stroke="{c}" stroke-dasharray="6 4" stroke-width="1.5"/>'); T(X(-12)+4, Y(lv)+14, lab, 11, c)
        t.append(f'<line x1="{X(0)-8}" y1="{Y(64):.1f}" x2="{X(0)-8}" y2="{Y(64+h):.1f}" stroke="#b3261e" stroke-width="2"/>'); T(X(0)-14, Y(64+h/2)+4, h, 13, '#b3261e', 'end', True); t.append(f'<line x1="{X(0):.1f}" y1="{Y(60)+10:.1f}" x2="{X(ba):.1f}" y2="{Y(60)+10:.1f}" stroke="#b3261e" stroke-width="2"/>'); T(X(ba/2), Y(60)+25, f'telapak {ba}', 12, '#b3261e', 'middle', True); T(X(-7.5), Y(64)-6, 'jalur 9' if name == 'utara' else 'Qiwang Lou', 12, '#4a1f66', 'middle', True)
    x = 700
    for i, (c, v) in enumerate((('#6a6a6a', 'Batu: badan, telapak tebal 2, dan gigi penahan 1'), ('#d9d2c0', 'Lapisan pengering 1 blok, sampai atas telapak'), ('#2f7fb0', 'Saluran bibir, menangkap air lereng'), ('#9fd0ea', 'Lubang air tiap 4 blok, di atas tanah'), ('#ffffff', 'Pipa pengumpul ke dua ujung dinding'), ('#5f8f45', 'Rumput di atas lapisan kedap'), ('#b98a4a', 'Pagar pembatas'), ('#a08a5c', 'Tanah pilihan, dipadatkan berlapis'))): t.append(f'<rect x="{x}" y="{118+i*24}" width="20" height="13" fill="{c}" stroke="#555"/>'); T(x+28, 129+i*24, v)
    for i, v in enumerate(('Status: DIGANTI, tidak boleh dibangun.', 'Tanah, muka air, dan daya dukung masih asumsi.', 'Dasar saluran di kaki dinding Y 63, satu blok di', 'atas dasar telapak, supaya fondasi tidak tergerus.', 'Di ujung hilir, dasar saluran Y 62.')): T(x, 340+i*19, v, 12, '#8a2a1c' if i == 0 else '#444', 'start', i == 0)
    (F/'RETAINING-WALL-DETAIL.svg').write_text(n.head(1080, 800, 'Rancangan lama: SUPERSEDED / NOT FOR CONSTRUCTION', 'Disimpan sebagai riwayat. Gagal pada audit hidrologi; penggantinya WALL-REVISION-SECTION.svg.')+''.join(t)+'<g fill="#b3261e" fill-opacity=".3" font-weight="700" text-anchor="middle" font-size="46"><text transform="translate(330 300) rotate(-18)">SUPERSEDED</text><text transform="translate(330 650) rotate(-18)">NOT FOR CONSTRUCTION</text></g></svg>\n', encoding='utf-8', newline='\n')
def main():
    W = wall_cases(); [print('  ', r) for r in W]; rows = []
    for k, d in DESIGN.items():
        for phi, c, ru in ((30, 0, 0), (30, 5, 0), (30, 5, .3), (35, 5, .3)): rows.append([k, phi, c, ru, slip(d['h'], d['base'], phi, c, ru)])
    print('slip circles below the base [wall, phi, cohesion kPa, pore pressure ratio, factor]'); [print('  ', r) for r in rows]; print('runoff [hill area, flow m3/s, capacity of one drain m3/s]', runoff()); L = moat_levels(); print('moat level [Y, outlet freeboard, water in wall drain, water over slab underside, below weep holes, N slide, N turn, S slide, S turn, state]'); [print('  ', r) for r in L]
    C = chain(); print('axis chain [part, metres, at 1.6, now]'); [print('  ', r) for r in C]; print('   total', sum(r[2] for r in C), 'needed south of the outer north wall;', GATE[3]-OUTER[2], 'exist; south of the gate', sum(r[2] for r in C[4:]), 'needed'); p, loop, doors, street = complex_checks(); print('placed [name, w, d, x, z, to hall, gate, Di\'anmen, Qiwang, conflicts]'); [print('  ', r) for r in p]; print('9-wide loop with paifang [closed, passes the middle bay]', loop, '| side gates reached', doors, "| street south of Di'anmen", street); small = [(a[0], b[0], round(rect_gap(a[1], b[1]))) for i, a in enumerate(PLACED) for b in PLACED[i+1:] if a[2] == b[2] == IN and rect_gap(a[1], b[1]) < 32]; print('support buildings closer than 32 to each other', small); print('yards [joined by a 5-wide walk, walk beside the corner building, north strip]', yards()); N = needs(); [print('  ', r) for r in N]; area = (OUTER[1]-OUTER[0])*(OUTER[3]-OUTER[2]); print('compound', OUTER[1]-OUTER[0], 'x', OUTER[3]-OUTER[2], area, 'of', size('Tembok luar'), size('Tembok luar')[0]*size('Tembok luar')[1])
    if '--out' in sys.argv:
        F = Path(sys.argv[sys.argv.index('--out')+1])
        for f, hd, rw in (('WALL_LOAD_CASES.csv', ['wall', 'stem', 'base', 'case', 'phi', 'sliding', 'overturning', 'toe_pressure_kPa', 'target_sliding', 'target_overturning', 'passes'], W), ('WALL_SLIP_CIRCLES.csv', ['wall', 'phi', 'cohesion_kPa', 'pore_pressure_ratio', 'factor'], rows), ('MOAT_LEVEL_EFFECTS.csv', ['moat_y', 'outlet_freeboard', 'water_in_wall_drain', 'water_above_slab_underside', 'below_weep_holes', 'north_sliding', 'north_overturning', 'south_sliding', 'south_overturning', 'state'], L), ('SHOUHUANG_AXIS_CHAIN.csv', ['part', 'metres', 'blocks_at_1_6', 'blocks_now'], C), ('SHOUHUANG_NEEDS.csv', ['part', 'measured_metres', 'blocks_at_1_6', 'status', 'note'], N), ('SHOUHUANG_ADDITIONS.csv', ['part', 'state', 'name_basis', 'size_basis', 'position_basis', 'width_x', 'depth_z', 'centre_x', 'centre_z', 'to_hall', 'to_gate', 'to_dianmen', 'to_qiwang', 'conflicts'], p)):
            with open(F/f, 'w', encoding='utf-8-sig', newline='') as o: w = csv.writer(o); w.writerow(hd); w.writerows(rw)
        svg_plan(F); svg_section(F); svg_detail(F)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
