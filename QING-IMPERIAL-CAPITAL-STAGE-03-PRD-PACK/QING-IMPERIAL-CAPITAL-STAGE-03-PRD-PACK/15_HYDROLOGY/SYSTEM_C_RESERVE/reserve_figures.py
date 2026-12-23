#!/usr/bin/env python3
"""Drawings for the enlarged reserve (PROPOSED). Usage: reserve_figures.py --cache FOLDER --out FOLDER (needs SEARCH_RESULTS.csv in the output folder)"""
import csv, json, sys
from pathlib import Path
import numpy as np
import reserve as v, reserve_scenarios as sc
import figures as z
w, g, r = v.w, v.g, v.r; INK, SOFT, RED, BLUE, GREY, num, pen, save = z.INK, z.SOFT, z.RED, z.BLUE, '#8a8a8a', z.num, z.pen, z.save
def works(t, X, Y, R, PL, k):
    mk = ' marker-end="url(#m)"'
    for b in (v.AFTER['south'], *v.AFTER['north']): R(b, '#c9dfb4', '#4d7a2c', 1.6)
    wd = max(3., 21*k)
    for l in (v.EASTL, v.WESTL, [(480, 7300), (4395, 7300)]): PL(l, RED, wd)
    PL([(1850, 7290), (1850, 7500)], RED, wd, '', mk); PL([(1200, 7750), (1330, 7750)], RED, wd, '', mk)
    for l in v.N_IN: PL([(l[0][0], 1345), (l[0][0], 1215)], RED, wd, '', mk)
    for l in v.I05['line']: PL([(l[0][0], 705), (l[0][0], 820)], RED, wd, '', mk)
    for nm, (_, L, _, (x, zz)) in r.SILL.items(): R((x-3/k, x+3/k, zz-L/2-20, zz+L/2+20), '#0a7f5a')
def svg_map(F):
    t, T = pen(); t.append(f'<defs><marker id="m" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L7,3 L0,6 z" fill="{RED}"/></marker></defs>'); k = .092; X, Y, R, PL = z.base(t, 60, 96, k, (0, 5000, 0, 10000)); works(t, X, Y, R, PL, k); t.append('</g>'); L = lambda x, zz, s, a='middle', b=True: T(X(x), Y(zz), s, 11, INK, a, b)
    L(2378, 3040, 'Forbidden City'); L(1825, 7700, 'Padang'); L(1825, 7860, 'selatan'); L(3950, 7880, 'Kolam', 'middle', False); L(3880, 1050, 'Utara 1'); L(2480, 1050, 'Utara 2'); L(4700, 330, 'hulu', 'end'); L(4700, 9800, 'hilir', 'end'); L(620, 6900, 'W25', 'start'); L(4400, 6900, 'W22', 'end')
    def part(px, py, k, box, title, lab): T(px, py-8, title, 12.5, INK, 'start', True); X, Y, R, PL = z.base(t, px, py, k, box); works(t, X, Y, R, PL, k); t.append('</g>'); [T(X(x), Y(zz), s, 11.5, INK, a, b) for x, zz, s, a, b in lab]
    part(580, 120, .135, (200, 4900, 560, 1720), 'Utara: dua petak di antara kanal irigasi dan moat kota', [(3880, 960, 'Petak utara 1', 'middle', True), (3880, 1060, '1.120 × 610', 'middle', False), (2480, 960, 'Petak utara 2', 'middle', True), (2480, 1060, '1.160 × 610', 'middle', False), (3190, 655, 'koridor Andingmen', 'middle', False), (1767, 655, 'koridor Deshengmen', 'middle', False), (1400, 1420, 'Shichahai', 'middle', False)])
    part(580, 320, .135, (200, 4900, 5450, 8450), 'Selatan: padang diperkecil, jalur darurat dipersempit', [(1250, 6080, 'Permukiman barat', 'middle', False), (2500, 6080, 'Pasar', 'middle', False), (3750, 6080, 'Permukiman timur', 'middle', False), (1825, 7760, 'Padang selatan', 'middle', True), (1825, 7880, '1.150 × 680, dasar Y 60', 'middle', False), (3950, 7880, 'Kolam pengendap', 'middle', False), (560, 6800, 'Jalur barat W25', 'start', True), (4430, 6800, 'Jalur timur W22', 'end', True), (3080, 6950, 'Temple of Heaven, perkiraan', 'middle', False)])
    x, y = 580, 770
    for i, (c, s) in enumerate(((RED, 'Jalur limpasan darurat dan masukan padang'), ('#c9dfb4', 'Padang kering, dasar Y 60, terisi hanya saat badai besar'), ('#0a7f5a', 'Pelimpah tetap ke sungai'), ('#7fb2e8', 'Kanal dan moat Sistem C'))): t.append(f'<rect x="{x}" y="{y+i*22-11}" width="24" height="13" fill="{c}"/>'); T(x+32, y+i*22, s)
    for i, s in enumerate(('Tidak ada bangunan, jalan kanonis, atau kanal lain yang tertimpa.', 'Jalur barat digeser ke X 480 supaya bebas dari jalan lingkar barat di X 560.', 'Dua koridor selebar sekitar 260 blok disisakan untuk jalan gerbang utara,', 'yang letaknya masih perkiraan. Garis putus-putus: letak perkiraan.')): T(x, y+100+i*18, s, 12, SOFT)
    save(F, 'RESERVE-MAP.svg', 1250, 1030, 'Cadangan banjir Sistem C yang diperbesar (PROPOSED)', 'Koordinat lokal, utara di atas. Bukan data kanonis dan bukan izin bangun.', t)
SHORT = {'M22': '200 mm, pintu terbuka', 'M05': '100 mm, semua pintu tertutup', 'M06': '100 mm, sungai Y 64', 'M01': '200 mm, semua pintu tertutup', 'M03': '200 mm, sungai Y 63', 'M02': '200 mm, sungai Y 64', 'M04': 'Terburuk yang masuk akal', 'M07': '300 mm, semua pintu tertutup', 'M08': '300 mm, sungai Y 64', 'M10': 'Limpasan 20% lebih besar', 'M09': '200 mm dalam 6 jam', 'M16': 'Pelimpah sungai gagal', 'M11': 'Jalur timur gagal', 'M12': 'Jalur barat gagal', 'M13': 'Kedua jalur selatan gagal', 'M27': 'Satu petak utara gagal', 'M14': 'Kedua petak utara gagal', 'M15': 'Masukan padang selatan gagal', 'M24': '300 mm dan satu jalur gagal', 'M17': 'Semua padang berisi 1,5 blok', 'M19': 'Satu bukaan macet, cadangan turun 2 jam', 'M20': 'Satu bukaan macet, tanpa cadangan', 'M21': 'Katup macet penuh, cadangan turun 2 jam', 'M18': 'Katup macet penuh, tanpa cadangan (100 mm)'}
def svg_peaks(F):
    G = [('Badai', ('M22', 'M05', 'M06', 'M01', 'M03', 'M02', 'M04')), ('Lebih berat daripada rancangan, sungai Y 64', ('M08', 'M10', 'M09')), ('Satu bagian gagal, 200 mm, sungai Y 64', ('M16', 'M11', 'M12', 'M27', 'M15')), ('Kegagalan ganda atau padang terisi', ('M13', 'M14', 'M24', 'M17')), ('Katup sungai W17 gagal, sungai Y 64', ('M19', 'M20', 'M21', 'M18'))]; ref = {i: k for i, _, _, k in sc.S}; old = {x['id']: float(x['palace_moat']) for x in csv.DictReader((Path(__file__).resolve().parents[1]/'SYSTEM_C_FLOOD_RELIEF'/'RELIEF_SCENARIOS.csv').read_text(encoding='utf-8-sig').splitlines())}; t, T = pen(); X = lambda q: 340+(q-61.9)*300; n = sum(len(k) for _, k in G); y = 118; yb = 104+n*24+len(G)*34
    for q in (62, 62.5, 63, 63.5, 64): t.append(f'<line x1="{X(q)}" y1="104" x2="{X(q)}" y2="{yb}" stroke="{"#7a5b1c" if q == 64 else RED if q == 63 else "#e6e6e6"}" stroke-width="{1.6 if q in (63, 64) else 1}"/>'); T(X(q), 96, {63: 'Y 63, batas', 64: 'Y 64, tanah'}.get(q, 'Y '+num(q, 1)), 11, SOFT, 'middle')
    T(1070, 96, 'Sebelum', 11.5, INK, 'end', True); T(1140, 96, 'Sesudah', 11.5, INK, 'end', True)
    for nm, ks in G:
        y += 20; T(60, y, nm, 12.5, INK, 'start', True); y += 20
        for k in ks:
            d = json.load(open(CACHE/f'{k}.json', encoding='utf-8'))['top']; m = max(d['MW'], d['ME']); T(330, y+4, SHORT[k], 11.5, INK, 'end')
            if ref[k]: o = old[ref[k]]; t.append(f'<line x1="{X(o):.1f}" y1="{y}" x2="{X(m):.1f}" y2="{y}" stroke="#c9c9c9" stroke-width="2"/><circle cx="{X(o):.1f}" cy="{y}" r="6" fill="#fff" stroke="{GREY}" stroke-width="2"/>'); T(1070, y+4, num(o), 11.5, INK, 'end')
            t.append(f'<circle cx="{X(m):.1f}" cy="{y}" r="5.5" fill="{BLUE}" stroke="#fff" stroke-width="1.6"/>'); T(1140, y+4, num(m), 11.5, INK, 'end'); y += 24
        y -= 6
    y += 26; t.append(f'<circle cx="346" cy="{y-4}" r="6" fill="#fff" stroke="{GREY}" stroke-width="2"/>'); T(360, y, 'Pengaman banjir sebelumnya'); t.append(f'<circle cx="566" cy="{y-4}" r="5.5" fill="{BLUE}"/>'); T(580, y, 'Cadangan diperbesar'); save(F, 'RESERVE-PEAKS.svg', 1200, y+20, 'Muka air tertinggi di moat istana, sebelum dan sesudah', 'Sistem C, PROPOSED. Hitungan dengan asumsi, bukan jaminan bebas banjir.', t)
def svg_search(F):
    """Digging against reserve: every tested design as one dot, named directly."""
    rows = list(csv.DictReader((Path(F)/'SEARCH_RESULTS.csv').read_text(encoding='utf-8-sig').splitlines())); t, T = pen(); X = lambda q: 110+(q/1e6-6.5)*200; Y = lambda q: 500-(q)*1000
    for q in (0, .1, .2, .3, .4): t.append(f'<line x1="110" y1="{Y(q)}" x2="880" y2="{Y(q)}" stroke="#e6e6e6"/>'); T(102, Y(q)+4, num(q, 1), 11, SOFT, 'end')
    for q in (7, 8, 9, 10): T(X(q*1e6), 520, f'{q} juta', 11, SOFT, 'middle')
    for i, d in enumerate(rows):
        a, b = float(d['digging_blocks']), 63-float(d['moat: 200 mm']); pick = 'dipilih' in d['design']; c = BLUE if pick else GREY; k = 'ABCDEFGHIJKL'[i]; dx, dy = {'E': (-12, 14), 'J': (4, 20), 'K': (-4, -10), 'L': (4, -10)}.get(k, (0, -11)); t.append(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="{7 if pick else 5}" fill="{c}" stroke="#fff" stroke-width="1.5"/>'); T(X(a)+dx, Y(b)+dy, k, 12.5, INK, 'middle', True)
        T(930, 118+i*22, k, 12.5, INK, 'start', True); T(950, 118+i*22, ('Rancangan sebelumnya' if d['design'] == 'sebelum' else d['design']), 11.5, INK, 'start', pick)
    T(110, 84, 'Cadangan sampai Y 63 pada hujan 200 mm, sungai Y 64, dalam blok', 12, SOFT); T(495, 542, 'Seluruh galian pengaman banjir, blok', 12, SOFT, 'middle'); save(F, 'RESERVE-SEARCH.svg', 1240, 560, 'Mencari cadangan yang paling efisien', 'Setiap titik satu rancangan yang diuji dengan badai yang sama. PROPOSED.', t)
def svg_risk(F):
    d = lambda k: np.load(CACHE/f'{k}.npz')['htop'] >= .02; v.use(v.AFTER); M = r.f.land(50); q = np.zeros(M['X'].shape, int); q[np.any([d(k) for k in ('M07', 'M08', 'M09', 'M10', 'M11', 'M12', 'M13', 'M14', 'M15', 'M17', 'M24', 'M27')], axis=0)] = 1; q[np.any([d(k) for k in ('M18', 'M20', 'M21')], axis=0) & (q == 0)] = 3; q[d('M01') | d('M02') | d('M04')] = 2; q[(M['water'] >= 0) | M['river']] = -1; C = {1: '#f6dfa0', 2: '#eda25a', 3: '#d9d4ea'}; t, T = pen(); k = .092; t.append(f'<rect x="60" y="96" width="{5000*k}" height="{10000*k}" fill="#f1f0ec" stroke="#999"/>')
    for a in range(q.shape[0]):
        s = q[a]; b = 0
        for e in range(1, len(s)+1):
            if e == len(s) or s[e] != s[b]:
                if s[b] > 0: t.append(f'<rect x="{60+b*50*k:.1f}" y="{96+a*50*k:.1f}" width="{(e-b)*50*k:.2f}" height="{50*k+.15:.2f}" fill="{C[s[b]]}"/>')
                b = e
    at = len(t); X, Y, R, PL = z.base(t, 60, 96, k, (0, 5000, 0, 10000)); t[at] = t[at].replace('fill="#fbfaf6"', 'fill="none"'); [R(b, '#c9dfb4', '#4d7a2c', 1.4) for b in (v.AFTER['south'], *v.AFTER['north'])]; [PL(l, RED, 3) for l in (v.EASTL, v.WESTL)]; t.append('</g>'); x = 570; row = {n: [round(float((q[(M['zone'] == i) & (q >= 0)] == c).mean()*100)) for c in (2, 1, 3, 0)] for i, n in enumerate(r.f.ZONES)}
    for i, (c, s) in enumerate((('#eda25a', 'Basah pada badai rancangan 200 mm'), ('#f6dfa0', 'Basah hanya pada badai lebih berat atau satu bagian gagal'), ('#d9d4ea', 'Basah hanya bila katup sungai jebol'), ('#f1f0ec', 'Di bawah 2 cm di semua skenario'), ('#c9dfb4', 'Padang tahan banjir'))): t.append(f'<rect x="{x}" y="{120+i*24-11}" width="24" height="13" fill="{c}" stroke="#999"/>'); T(x+34, 120+i*24, s)
    T(x, 280, 'Bagian luas setiap kawasan, persen', 12.5, INK, 'start', True); [T(x+210+i*78, 304, s, 11, SOFT, 'end') for i, s in enumerate(('Rancangan', 'Lebih berat', 'Katup jebol', 'Kering'))]
    for i, (n, vs) in enumerate(row.items()): T(x, 328+i*22, n); [T(x+210+m*78, 328+i*22, str(u), 12, INK, 'end') for m, u in enumerate(vs)]
    for i, s in enumerate(('Basah berarti 2 cm atau lebih di tanah rata Y 64.', 'Got jalan dianggap bekerja; cekungan alami belum ada di data.')): T(x, 460+i*18, s, 12, SOFT)
    save(F, 'RESERVE-RISK-MAP.svg', 1080, 1040, 'Peta risiko banjir dengan cadangan yang diperbesar (PROPOSED)', 'Hitungan dengan asumsi. Bukan jaminan bebas banjir.', t); return row
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); CACHE, F = (Path(sys.argv[sys.argv.index(a)+1]) for a in ('--cache', '--out')); svg_map(F); svg_peaks(F); svg_search(F); print(svg_risk(F))
