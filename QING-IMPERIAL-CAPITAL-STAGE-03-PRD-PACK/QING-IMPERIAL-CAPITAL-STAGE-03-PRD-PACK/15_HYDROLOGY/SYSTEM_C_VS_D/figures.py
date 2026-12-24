#!/usr/bin/env python3
"""Drawings that put Systems C and D side by side (PROPOSED). Usage: figures.py --cache FOLDER --out FOLDER"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import water_network as w, gravity_network as g, flood_ground as f, reconciliation as rc, impacts as im
n = w.n; INK, SOFT = '#191919', '#666666'; CC, CD = '#257de0', '#f47230'; num = lambda v, d=2: f'{v:.{d}f}'.replace('.', ',')
def pen(): t = []; return t, (lambda x, y, v, z=12, c=INK, a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{v}</text>'))
def save(F, name, wd, ht, title, sub, t): (Path(F)/name).write_text(n.head(wd, int(ht), title, sub)+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
load = lambda k: json.load(open(CACHE/f'{k}.json', encoding='utf-8'))
BANDS = [(63.9, 65, '#0e3d7e', 'Y 64'), (62.9, 63.9, '#1b64be', 'Y 63'), (62.25, 62.9, '#338ced', '62,3–62,5'), (62.05, 62.25, '#6aabf1', '62,1–62,2'), (61.95, 62.05, '#9dc8f7', '62,0'), (61.6, 61.95, '#f7b48e', '61,7–61,9'), (61.3, 61.6, '#f18a4e', '61,5'), (60, 61.3, '#c4521a', '61,0–61,3')]
band = lambda v: next(c for a, b, c, _ in BANDS if a <= v < b)
def city(t, px, py, k, colour, river, faint=False):
    """Outline of the capital with every water body in the colour of its level."""
    X, Y = (lambda x: px+x*k), (lambda z: py+z*k); R = lambda b, fill, st='none', sw=1: t.append(f'<rect x="{X(b[0]):.1f}" y="{Y(b[2]):.1f}" width="{(b[1]-b[0])*k:.1f}" height="{(b[3]-b[2])*k:.1f}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'); P = lambda W_, L_: ' '.join(f'{X(x):.1f},{Y(z):.1f}' for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)) for x, z in [(w.PC[0]+a*W_/2*w.CO+b*L_/2*w.SI, w.PC[1]-a*W_/2*w.SI+b*L_/2*w.CO)])
    if not faint:
        for m, b in w.fixed().items():
            if b[1]-b[0] > 150 and not m.startswith(('Zona', 'Temple', 'Tembok', 'Jingshan')): R(b, '#e4e1d9', '#a9a498', .8)
    for k_, b in w.BASINS.items():
        if b[1] and k_ != 'G1': R(b[1], colour(k_), '#33506e', .8)
    mid = lambda a: ' '.join(f'{X(x):.1f},{Y(z):.1f}' for x, z in a); C2 = lambda u, v: (w.PC[0]+u*w.CO+v*w.SI, w.PC[1]-u*w.SI+v*w.CO)
    for s, node in ((-1, 'MW'), (1, 'ME')): t.append(f'<polygon points="{mid([C2(0, -875), C2(s*700, -875), C2(s*700, 875), C2(0, 875), C2(0, 795), C2(s*620, 795), C2(s*620, -795), C2(0, -795)])}" fill="{colour(node)}" stroke="#33506e" stroke-width=".8"/>')
    t.append(f'<polygon points="{P(1201, 1551)}" fill="none" stroke="#7a2f1f" stroke-width="1.6"/>')
    for q in w.WALLS.values(): R((q[0], max(q[1], q[0]+1.6/k), q[2], max(q[3], q[2]+1.6/k)), '#6d6353')
    for c_, c in w.CH.items():
        l = c['line']
        if c_ == 'W15': parts = [(l[:3]+[(3750, 3600)], 'JY'), ([(3750, 3600)]+l[3:], 'J4')]
        else: parts = [(l, 'R1' if c_ in ('W01', 'W02') else g.OWN[c_])]
        for q, node in parts: t.append(f'<polyline points="{mid(q)}" fill="none" stroke="{colour(node)}" stroke-width="{max(2, c["width"]*k*1.4):.1f}"/>')
    t.append(f'<polyline points="{mid([(3300, 3750), (4200, 3750), (4200, 4250), (3300, 4250), (3300, 3750)])}" fill="none" stroke="{colour("G1")}" stroke-width="2.4"/><polyline points="{mid(w.RIVER)}" fill="none" stroke="{colour(None)}" stroke-width="5"/>')
def svg_levels(F):
    t, T = pen(); k = .092
    for i, s in enumerate('CD'):
        lv = im.level(s); px = 60+i*600; t.append(f'<rect x="{px}" y="100" width="{5000*k}" height="{10000*k}" fill="#fbfaf6" stroke="#999"/>'); T(px, 90, f'Sistem {s}: ' + ('muka air data kanonis dipertahankan' if s == 'C' else 'Sungai Timur dan Taman Timur turun'), 13.5, INK, 'start', True); city(t, px, 100, k, lambda a: band(g.SYS[s][2] if a is None else lv[a]), None); L_ = lambda x, z, v, a='middle': T(px+x*k, 100+z*k, v, 11, INK, a, True)
        for x, z, nm in ((300, 2050, 'R1'), (1350, 1880, 'S3'), (1000, 2900, 'L1'), (2378, 3000, None), (2550, 4720, 'J2'), (3760, 4060, 'G1'), (3950, 8450, 'B1'), (2200, 5880, 'J6')): L_(x, z, f'{num(lv["MW"])} / {num(lv["ME"])}' if nm is None else num(lv[nm]))
        T(px+4860*k+8, 100+4900*k, 'Sungai '+num(g.SYS[s][2]), 11, INK, 'middle', True); t[-1] = t[-1].replace('<text ', f'<text transform="rotate(90 {px+4860*k+8:.1f} {100+4900*k:.1f})" ')
    y = 1050; T(60, y, 'Muka air normal', 12.5, INK, 'start', True)
    for i, (_, _, c, v) in enumerate(BANDS): x = 60+(i % 4)*180; yy = y+22+(i//4)*22; t.append(f'<rect x="{x}" y="{yy-11}" width="24" height="13" fill="{c}"/>'); T(x+32, yy, v)
    T(60, y+72, 'Biru: Y 62 ke atas. Jingga: di bawah Y 62, muka air yang diwajibkan data dan validator proyek sekarang. Moat ditulis barat / timur.', 12, SOFT); save(F, 'ELEVATION-MAP-C-AND-D.svg', 1160, y+90, 'Peta elevasi air: Sistem C dan D (PROPOSED)', 'Koordinat lokal, utara di atas. Tidak ada elevasi kanonis yang diubah.', t)
def svg_flow(F):
    """One drawing for both systems: the discharges are the same to within a litre a second, the levels differ."""
    H = {s: g.proof(s) for s in 'CD'}; q = {s: {x[0]: round(float(x[6])*1000) for x in H[s][2]} for s in 'CD'}; lv = {s: im.level(s) for s in 'CD'}; assert max(abs(q['C'][k]-q['D'][k]) for k in q['C']) <= 1; alt = g.Net('D', 62.); h62 = alt.steady(); L62 = {k: float(h62[i]) for k, i in g.IX.items()}; t, T = pen()
    def node(x, y, a, k, wd=190):
        t.append(f'<rect x="{x}" y="{y}" width="{wd}" height="66" rx="4" fill="#f5f7fa" stroke="#6b7785"/>'); T(x+wd/2, y+18, a, 12.5, INK, 'middle', True)
        for i, (v, c) in enumerate(((lv['C'][k], CC), (lv['D'][k], CD), (L62[k], '#8a8a8a'))): xx = x+34+i*61; t.append(f'<rect x="{xx-24}" y="{y+27}" width="48" height="4" fill="{c}"/>'); T(xx, y+49, num(v), 12, INK, 'middle')
    def arrow(l, lab, at, gate=None, dash=False):
        t.append('<polyline points="' + ' '.join(f'{x},{y}' for x, y in l) + '" fill="none" stroke="#3c6e8f" stroke-width="2.2" marker-end="url(#a)"' + (' stroke-dasharray="6 4"' if dash else '')+'/>')
        if gate: t.append(f'<rect x="{gate[0]-(3 if gate[2] else 9)}" y="{gate[1]-(9 if gate[2] else 3)}" width="{6 if gate[2] else 18}" height="{18 if gate[2] else 6}" fill="#5f4d2e"/>')
        T(*at, lab, 11, SOFT, 'middle')
    t.append('<defs><marker id="a" markerWidth="9" markerHeight="9" refX="7" refY="3.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L8,3.5 L0,7 z" fill="#3c6e8f"/></marker></defs>'); s = lambda k: f'{k}: {q["C"][k]}'
    node(60, 110, 'Reservoir Barat Laut', 'R1'); node(350, 110, 'Shichahai', 'S3'); node(640, 110, 'Danau kekaisaran', 'L1'); node(350, 250, 'Yuhe', 'JY'); node(350, 390, 'Taman Timur', 'G1'); node(930, 110, 'Moat, sisi barat', 'MW'); node(930, 250, 'Moat, sisi timur', 'ME'); node(640, 250, 'Air Emas Luar', 'J2'); node(640, 390, 'Kanal buangan utama', 'J4'); node(60, 530, 'Moat kota', 'J6'); node(350, 530, 'Kolam selatan', 'B1'); node(640, 530, 'Irigasi', 'J9'); t.append('<rect x="930" y="390" width="190" height="206" rx="4" fill="#e3edf7" stroke="#6b7785"/>'); T(1025, 420, 'Sungai Timur', 13, INK, 'middle', True)
    for i, (v, c, nm) in enumerate(((62., CC, 'C'), (61., CD, 'D'), (62., '#8a8a8a', 'D, hilir Y 62'))): t.append(f'<rect x="952" y="{447+i*30}" width="24" height="5" fill="{c}"/>'); T(986, 454+i*30, f'{num(v)}  {nm}', 12)
    arrow([(250, 143), (348, 143)], f"W02, W03: {q['C']['W02']}, {q['C']['W03']}", (299, 100), (300, 143, 1)); arrow([(540, 143), (638, 143)], s('W06'), (589, 128), (590, 143, 1)); arrow([(830, 143), (928, 143)], s('W09'), (879, 128), (880, 143, 1)); arrow([(1025, 176), (1025, 248)], f"W10 dan X1: {q['C']['W10']}, {q['C']['X1']}", (1090, 216), (1025, 205, 0)); arrow([(735, 176), (735, 248)], s('W13'), (775, 216), (735, 205, 0)); arrow([(928, 170), (890, 170), (890, 270), (832, 270)], s('W11'), (858, 226)); arrow([(928, 300), (880, 300), (880, 410), (832, 410)], s('W12'), (912, 372)); arrow([(735, 316), (735, 388)], s('W14'), (775, 356)); arrow([(445, 176), (445, 248)], s('W15'), (485, 216), (445, 205, 0)); arrow([(445, 316), (445, 388)], s('G01'), (485, 356)); arrow([(540, 423), (638, 423)], s('G02'), (570, 400), (590, 423, 1)); arrow([(540, 283), (600, 283), (600, 402), (638, 402)], s('W15b'), (568, 340)); arrow([(830, 440), (928, 440)], s('W17'), (879, 432)); arrow([(155, 176), (155, 528)], f"W18, W19: {q['C']['W18']+q['C']['W19']}", (215, 350), (155, 210, 0)); arrow([(250, 563), (300, 563), (300, 500), (900, 500), (900, 520), (928, 520)], s('W21'), (780, 493)); arrow([(445, 596), (445, 620), (905, 620), (905, 560), (928, 560)], s('D05'), (560, 613)); arrow([(830, 575), (928, 575)], f"I01, I03: {q['C']['I1b']+q['C']['I03']}", (872, 568)); arrow([(250, 580), (348, 580)], 'W22', (299, 596), None, True); y = 662
    for i, (c, v) in enumerate(((CC, 'Sistem C'), (CD, 'Sistem D, sungai Y 61'), ('#8a8a8a', 'Sistem D bila air di hilir peta tetap Y 62'))): x = 60+(0, 130, 350)[i]; t.append(f'<rect x="{x}" y="{y-9}" width="24" height="5" fill="{c}"/>'); T(x+32, y-3, v)
    T(60, y+20, f'Debit dalam liter per detik. Pada keadaan normal debit C dan D sama. Batang cokelat: ambang dengan pintu. Garis putus-putus: pelimpah darurat.', 12, SOFT); T(60, y+38, 'Bila hilir tetap Y 62, semua tingkat bawah Sistem D menjadi Y 62 rata: airnya masih mengalir, tetapi tanpa cadangan terhadap sungai.', 12, SOFT); save(F, 'FLOW-DIAGRAM-C-AND-D.svg', 1180, y+56, 'Diagram aliran: Sistem C dan D (PROPOSED)', 'Arah dan debit adalah hasil hitungan. Tidak berskala.', t)
def svg_profiles(F):
    t, T = pen(); lv = {s: im.level(s) for s in 'CD'}; W_, kY, y = 1040, 25, 116; routes = [('Reservoir – Shichahai – danau kekaisaran – moat – kanal buangan – Sungai Timur', [('R1', 460, 'Reservoir'), ('J1', 90, ''), ('S1', 540, 'Jishuitan'), ('S2', 500, 'Houhai'), ('S3', 400, 'Qianhai'), ('L1', 1000, 'Beihai'), ('MW', 1700, 'Moat, sisi barat'), ('J2', 600, ''), ('J3', 1195, 'Air Emas Luar'), ('J4', 1470, 'Kanal buangan utama'), (None, 150, '')]), ('Shichahai – Yuhe – Taman Timur – kanal buangan – Sungai Timur', [('S3', 400, 'Qianhai'), ('JY', 3459, 'Yuhe dan Jembatan Wanning'), ('G1', 1400, 'Taman Timur'), ('J4', 700, 'Kanal'), (None, 110, '')]), ('Pintu barat laut – moat kota – Sungai Timur', [('J1', 90, ''), ('J5', 3960, 'Moat kota barat'), ('J6', 4180, 'Moat kota selatan'), (None, 150, '')])]
    for title, sg in routes:
        tot = sum(s[1] for s in sg); X = lambda d: 90+d/tot*W_; Y = lambda v: y+(64.6-v)*kY; T(90, y-14, title, 13.5, INK, 'start', True); d = 0; line = {'C': [], 'D': []}; [(t.append(f'<line x1="86" y1="{Y(v)}" x2="{90+W_}" y2="{Y(v)}" stroke="#e6e6e6"/>'), T(80, Y(v)+4, f'Y {v}', 11, SOFT, 'end')) for v in range(55, 65, 1) if v % 2 == 0 or v in (61, 63)]
        for k, ln, nm in sg:
            a, b = X(d), X(d+ln); bc = 56 if k is None else im.BED[k]; bd = 55 if k is None else bc-(k in im.LOWER)
            t.append(f'<rect x="{a:.1f}" y="{Y(bc)}" width="{b-a:.1f}" height="{(bc-54.6)*kY:.1f}" fill="#e2dac6"/>')
            if bd < bc: t.append(f'<rect x="{a:.1f}" y="{Y(bc)}" width="{b-a:.1f}" height="{(bc-bd)*kY:.1f}" fill="{CD}" fill-opacity=".28"/>')
            for s in 'CD': v = g.SYS[s][2] if k is None else lv[s][k]; line[s] += [(a, Y(v)), (b, Y(v))]
            if nm and b-a > 40: T((a+b)/2, Y(59.6), nm, 11, INK, 'middle')
            if k and k != 'R1' and b-a > 60: T((a+b)/2, Y(max(lv['C'][k], lv['D'][k]))-6, num(lv['C'][k]) if abs(lv['C'][k]-lv['D'][k]) < .02 else f"{num(lv['C'][k])}", 11, INK, 'middle'); (T((a+b)/2, Y(lv['D'][k])+15, num(lv['D'][k]), 11, INK, 'middle') if abs(lv['C'][k]-lv['D'][k]) >= .02 else None)
            d += ln
        t.append(f'<line x1="90" y1="{Y(64)}" x2="{90+W_}" y2="{Y(64)}" stroke="#7a5b1c" stroke-width="2"/>')
        for s, c in (('D', CD), ('C', CC)): t.append('<polyline points="' + ' '.join(f'{x:.1f},{yy:.1f}' for x, yy in line[s]) + f'" fill="none" stroke="{c}" stroke-width="2.4"/>')
        y += 292
    Y = lambda v: y+(64-v)*48; X = lambda d: 90+(9014-d)/9014*W_; T(90, y-14, 'Sungai Timur, utara (kiri) ke selatan (kanan), pada debit 25, 75, dan 150 m³/detik', 13.5, INK, 'start', True); [(t.append(f'<line x1="86" y1="{Y(v)}" x2="{90+W_}" y2="{Y(v)}" stroke="#e6e6e6"/>'), T(80, Y(v)+4, f'Y {v}', 11, SOFT, 'end')) for v in (61, 62, 63, 64)]; t.append(f'<line x1="90" y1="{Y(64)}" x2="{90+W_}" y2="{Y(64)}" stroke="#7a5b1c" stroke-width="2"/>')
    for s, c, r0 in (('C', CC, 62.), ('D', CD, 61.)):
        for q in (25, 75, 150): p = g.backwater(q, r0, bed=r0-6); t.append('<polyline points="' + ' '.join(f'{X(d):.1f},{Y(v):.1f}' for d, v in p[::4]) + f'" fill="none" stroke="{c}" stroke-width="2"/>'); (T(96, Y(p[-1][1])-4, f'{q}', 10.5, SOFT) if q != 25 else None)
        for nm, z, k in (('W17', 4503, 'J4'), ('W21', 5560, 'J6'), ('D05', 7620, 'B1')): x = X(9500-z); t.append(f'<circle cx="{x:.1f}" cy="{Y(lv[s][k]):.1f}" r="5" fill="{c}" stroke="#fff" stroke-width="2"/>'); T(x, Y(lv[s][k])-(24 if s == 'C' else 10), nm, 10.5, SOFT, 'middle')
    y += 190
    for i, (c, v) in enumerate(((CC, 'Sistem C'), (CD, 'Sistem D'), ('#7a5b1c', 'Tepi Y 64'))): t.append(f'<rect x="{90+i*120}" y="{y-9}" width="24" height="5" fill="{c}"/>'); T(122+i*120, y-3, v)
    t.append(f'<rect x="450" y="{y-14}" width="24" height="13" fill="{CD}" fill-opacity=".28"/>'); T(482, y-3, 'Galian tambahan Sistem D'); T(660, y-3, 'Titik: muka air kota di mulut sungai. Bila titik di bawah garis sungai, buangan tertahan.', 12, SOFT); save(F, 'LONG-PROFILES-C-AND-D.svg', 1200, y+16, 'Profil memanjang: Sistem C dan D (PROPOSED)', 'Elevasi dalam blok. Tinggi jauh dilebihkan dibanding panjang. Tanggul reservoir Y 66 tidak digambar.', t)
RISK = {3: '#c8452f', 2: '#eda25a', 1: '#f6dfa0', 0: '#f1f0ec'}
def risk(s):
    """3 wet in the 100 mm design storm, 2 wet at 200 mm with open gates, 1 wet only with shut, drowned or failed works, 0 below 2 cm in every run."""
    d = lambda k: np.load(CACHE/f'{k}{s}.npz')['htop'] >= .02; M = f.land(50); r = np.zeros(M['X'].shape, int); r[np.any([d(k) for k in ('05', '06', '07', '08', '10', '13', '14', '16', '19')], axis=0)] = 1; r[d('02') | d('15') | d('12')] = 2; r[d('01') | d('11')] = 3; r[(M['water'] >= 0) | M['river']] = -1; return M, r
def svg_risk(F):
    t, T = pen(); k = .092
    for i, s in enumerate('CD'):
        px = 60+i*600; M, r = risk(s); T(px, 90, f'Sistem {s}', 13.5, INK, 'start', True); t.append(f'<rect x="{px}" y="100" width="{5000*k}" height="{10000*k}" fill="{RISK[0]}" stroke="#999"/>')
        for a in range(r.shape[0]):
            q = r[a]; b = 0
            for e in range(1, len(q)+1):
                if e == len(q) or q[e] != q[b]:
                    if q[b] > 0: t.append(f'<rect x="{px+b*50*k:.1f}" y="{100+a*50*k:.1f}" width="{(e-b)*50*k:.2f}" height="{50*k+.15:.2f}" fill="{RISK[q[b]]}"/>')
                    b = e
        city(t, px, 100, k, lambda a: '#6aabf1', None, True)
    y = 1050
    for i, (c, v) in enumerate(((3, 'Tinggi: basah pada hujan 100 mm dengan pintu terbuka'), (2, 'Sedang: basah pada hujan 200 mm dengan pintu terbuka'), (1, 'Bersyarat: hanya saat pintu tertutup, sungai tinggi, atau ada kegagalan'), (0, 'Rendah: di bawah 2 cm di semua skenario'))): t.append(f'<rect x="{60+(i % 2)*560}" y="{y+(i//2)*22-11}" width="24" height="13" fill="{RISK[c]}" stroke="#999"/>'); T(92+(i % 2)*560, y+(i//2)*22, v)
    T(60, y+50, 'Basah: 2 cm atau lebih di sel 50 blok. Tanah dianggap rata di Y 64; cekungan alami belum ada di data.', 12, SOFT); save(F, 'FLOOD-RISK-MAP-C-AND-D.svg', 1160, y+68, 'Peta risiko banjir: Sistem C dan D (PROPOSED)', 'Skenario yang sama untuk kedua sistem. Hitungan dengan asumsi, bukan ramalan.', t)
SHORT = {'01': '100 mm, sungai Y 62', '02': '200 mm, sungai Y 62', '15': '200 mm dalam 6 jam, sungai Y 62', '11': '100 mm, mulut tersumbat 75%', '12': '200 mm, mulut tersumbat 75%', '03': '100 mm, sungai Y 63', '04': '200 mm, sungai Y 63', '05': '100 mm, sungai Y 64', '06': '200 mm, sungai Y 64', '20': '100 mm, banjir sungai sama', '21': '200 mm, banjir sungai sama', '07': '100 mm, pintu sungai tertutup', '08': '200 mm, pintu sungai tertutup', '09': '100 mm, semua pintu tertutup', '10': '200 mm, semua pintu tertutup', '13': '100 mm, tertutup, pelimpah gagal', '14': '200 mm, tertutup, pelimpah gagal', '17': '100 mm, tertutup, dikuras dulu', '18': '200 mm, tertutup, dikuras dulu', '16': '100 mm, sungai Y 64, satu katup macet', '19': 'Terburuk yang masuk akal'}
GROUPS = [('Pintu terbuka', ('01', '02', '15', '11', '12')), ('Sungai tinggi', ('03', '04', '05', '06', '20', '21')), ('Pintu tertutup', ('07', '08', '09', '10', '13', '14', '17', '18')), ('Kegagalan', ('16', '19'))]
def svg_peaks(F):
    t, T = pen(); X = lambda v: 330+(v-61.6)*270; y = 120
    for v in (62, 62.5, 63, 63.5, 64): t.append(f'<line x1="{X(v)}" y1="104" x2="{X(v)}" y2="{104+21*24+4*34}" stroke="{"#7a5b1c" if v == 64 else "#b3261e" if v == 63 else "#e6e6e6"}" stroke-width="{1.6 if v in (63, 64) else 1}"/>'); T(X(v), 96, {63: 'Y 63, batas', 64: 'Y 64, tanah'}.get(v, 'Y '+num(v, 1)), 11, SOFT, 'middle')
    for nm, ks in GROUPS:
        y += 20; T(60, y, nm, 12.5, INK, 'start', True); y += 20
        for k in ks:
            v = {s: max(load(k+s)['top'][q] for q in ('MW', 'ME')) for s in 'CD'}; T(320, y+4, SHORT[k], 11.5, INK, 'end'); a, b = X(v['C']), X(v['D']); t.append(f'<line x1="{a:.1f}" y1="{y}" x2="{b:.1f}" y2="{y}" stroke="#c9c9c9" stroke-width="2"/>')
            for s, c, r_ in (('C', CC, 6), ('D', CD, 4.5)): t.append(f'<circle cx="{X(v[s]):.1f}" cy="{y}" r="{r_}" fill="{c}" stroke="#fff" stroke-width="1.6"><title>{SHORT[k]}: Sistem {s} Y {num(v[s])}</title></circle>')
            T(1085, y+4, num(v['C']), 11.5, INK, 'end'); T(1145, y+4, num(v['D']), 11.5, INK, 'end'); y += 24
        y -= 6
    T(1085, 96, 'C', 12, INK, 'end', True); T(1145, 96, 'D', 12, INK, 'end', True); y += 24
    for i, (c, v) in enumerate(((CC, 'Sistem C'), (CD, 'Sistem D'))): t.append(f'<circle cx="{340+i*120}" cy="{y-4}" r="6" fill="{c}"/>'); T(354+i*120, y, v)
    T(600, y, 'Titik di kanan garis merah melewati batas banjir.', 12, SOFT); save(F, 'SCENARIO-PEAKS-C-AND-D.svg', 1200, y+18, 'Muka air tertinggi di moat istana pada skenario yang sama', 'Nilai tertinggi dari kedua sisi moat. PROPOSED, hitungan dengan asumsi.', t)
if __name__ == '__main__': CACHE, F = (Path(sys.argv[sys.argv.index(a)+1]) for a in ('--cache', '--out')); [x(F) for x in (svg_levels, svg_flow, svg_profiles, svg_risk, svg_peaks)]
