#!/usr/bin/env python3
"""Drawings of the southern receiver study (PROPOSED). Usage: receiver_drawings.py --cache FOLDER --out FOLDER"""
import sys
from pathlib import Path
import numpy as np
import receiver as r, receiver_tables as t_, drawings as dr
x, z, num = r.x, t_.z, t_.z.num; INK, SOFT, RED = dr.INK, dr.SOFT, dr.RED; NEW = '#8fc1ea'
def pen():
    t, T, R, L = dr.pen(); t.append('<defs><pattern id="l" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#fbd9c2"/><path d="M0 3H6" stroke="#c4501a" stroke-width="1.5"/></pattern><pattern id="u" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="8" height="8" fill="#ececec"/><path d="M0 0V8" stroke="#8c8c8c" stroke-width="1.4"/></pattern></defs>'); return t, T, R, L
FILL = (('D', '#dff0c8'), ('U', 'url(#u)'), ('L', 'url(#l)'), ('J', 'url(#h)'), ('R', 'url(#d)'))
def maps(P, D):
    t, T, R, L = pen(); k = .03; top = 9000; lap = {v[0]: v for v in t_.overlap()}
    for i, a in enumerate('PWT'):
        A = r.ALT[a]; x0 = 40+i*325; X, Y = lambda q: x0+(q+2500)*k, lambda q: 146+(q-top)*k; T(x0, 100, {'P': '1. ', 'W': '2. ', 'T': '3. '}[a]+{'P': 'Dataran banjir buatan', 'W': 'Telaga retensi besar', 'T': 'Bertingkat (rekomendasi)'}[a], 14.5, INK, 'start', True); T(x0, 120, f'{num(lap[a][2])} km²; sisa lahan pengembangan {num(lap[a][7])} km²', 12, SOFT); R(X(0), Y(top), 5000*k, 1000*k, dr.IN)
        for c, f in FILL:
            for id_, _, B, _ in reversed(z.Z):
                if id_[0] == c:
                    for b in B:
                        if b[3] > 10000: R(X(b[0]), Y(max(b[2], 10000)), (b[1]-b[0])*k, (b[3]-max(b[2], 10000))*k, f)
        for _, b, _ in t_.basins(a): R(X(b[0]), Y(b[2]), (b[1]-b[0])*k, (b[3]-b[2])*k, NEW, '#1b5c93', 2)
        if 'canal' in A: b = A['canal']; L([(X(4400), Y(b[2])), (X(4400), Y(b[3]))], '#1b5c93', 3)
        L([(X(0), Y(top)), (X(0), Y(10000)), (X(5000), Y(10000)), (X(5000), Y(top))], INK, 3); R(X(-2500), Y(top), 10000*k, 11000*k, 'none', INK, 1.4); L([(X(4800), Y(top)), (X(4800), Y(20000))], '#2f6d92', 4); T(X(2500), Y(9600)+4, 'peta kota', 11.5, INK, 'middle'); T(X(6300), Y(15000), 'R4', 12.5, INK, 'middle', True)
        for n, (zz, w) in enumerate({'P': ((11800, 'XS1'), (17200, 'XS2')), 'W': ((11800, 'XS1'), (17000, 'XS1')), 'T': ((11400, 'XS1'), (17800, 'XS2'))}[a]): L([(X(4700), Y(zz)), (X(3500), Y(zz))], dr.ROUTE, 3, '', 'p')
        for (_, b, y), nm in zip(t_.basins(a), {'P': ('Dataran utara', 'Dataran selatan'), 'W': ('Telaga',), 'T': ('Telaga', 'Dataran')}[a]): T(X((b[0]+3400)/2), Y((b[2]+b[3])/2), nm, 13, INK, 'middle', True); T(X((b[0]+3400)/2), Y((b[2]+b[3])/2)+17, f'kosong di Y {num(y, 2).rstrip("0").rstrip(",")}', 12, INK, 'middle')
        L([(X(4800), Y(19400)), (X(4800), Y(20000)+22)], '#2f6d92', 3, '', 'k'); T(X(4600), Y(20000)+20, 'aliran normal', 11.5, SOFT, 'end')
    y = 536; T(40, y, 'Cara membaca', 14.5, INK, 'start', True)
    for i, (f, s) in enumerate(((NEW, 'Kawasan hilir: calon penerima'), ('url(#d)', 'Tampungan alternatif D (R4)'), ('url(#h)', 'Koridor pengalihan (J5)'), ('url(#l)', 'Jalur limpasan (L2, L3)'), ('url(#u)', 'Belum dapat dipastikan (U)'), ('#dff0c8', 'Masih dapat dikembangkan'))): a, b = 40+(i % 3)*325, y+16+(i//3)*30; R(a, b, 28, 20, f, INK, 1); T(a+38, b+15, s, 13)
    T(40, y+100, 'Alternatif 3 dicadangkan sementara, terpisah dari reservasi 121,0 km². Semuanya di dalam batas dunia Java; envelope tidak diperluas.', 13, INK); T(40, y+120, 'Letak dan ketinggian tanah adalah asumsi rancangan, belum disurvei. Tidak berlaku di Bedrock.', 13, RED); dr.save(P, 'RECEIVER-MAP.svg', 1010, y+140, 'Tiga usulan penerima air di selatan (PROPOSED)', 'Koordinat lokal, utara di atas, Z 9000 sampai 20000. Tepi bawah adalah batas dunia Java.', t)
def matrix(P, D):
    t, T, R, L = pen(); C = {'T': ('#dcefe0', '#1d6b34', '✓'), 'M': ('#fdebd3', '#8a4a06', '▲'), 'G': ('#f8dad6', '#8f1d15', '✕')}
    for j, a in enumerate('PWT'): T(551+j*195, 98, {'P': '1. Dataran', 'W': '2. Telaga', 'T': '3. Bertingkat'}[a], 14, INK, 'middle', True)
    for i, (n, l, _) in enumerate(r.cases('T')):
        y = 112+i*42; T(440, y+24, l, 13, INK, 'end')
        for j, a in enumerate('PWT'): d = D[a+n]; f = t_.facts(d); v = t_.verdict(d); c = C[v[0]]; R(455+j*195, y, 189, 38, c[0], INK if a == 'T' else 'none', 1.3); T(466+j*195, y+24, c[2], 15, c[1], 'start', True); T(488+j*195, y+16, f'penerima {num(f["basin"], 2)}' if f['basin'] else 'penerima tidak terpakai', 12, c[1]); T(488+j*195, y+31, f'moat {num(f["moat"], 2)}  sungai {num(f["river"], 2)}'.replace('  ', ' · '), 12, c[1])
    y = 112+15*42+22
    for j, (k, s) in enumerate((('T', 'Semua batas terjaga'), ('M', 'Sungai atau penerima melewati Y 64'), ('G', 'Moat di atas 63'))): a = (40, 260, 560)[j]; R(a, y, 22, 20, C[k][0]); T(a+5, y+15, C[k][2], 13, C[k][1], 'start', True); T(a+32, y+15, s, 13)
    T(40, y+46, 'Bila pengalihan hulu gagal, sungai di kota meluap lebih dulu. Penerima di selatan tidak bisa mencegahnya.', 13, RED); dr.save(P, 'RECEIVER-COMPARISON.svg', 1060, y+64, 'Tiga penerima pada lima belas keadaan', 'Muka air tertinggi. Batas: moat Y 63, sungai di kota dan penerima Y 64.', t)
def hydro(P, D):
    t, T, R, L = pen(); d = np.array(D['T16']['receiver']['rows'], float); h = d[:, 0]; X = lambda q: 80+q*2.4; END = 360
    def axes(y0, hh, lo, hi, step, ttl, unit): Y = lambda q: y0+hh-(q-lo)/(hi-lo)*hh; T(80, y0-26, ttl, 14.5, INK, 'start', True); T(80, y0-9, unit, 12, SOFT); [(L([(80, Y(q)), (X(END), Y(q))], '#e4e4e4', 1), T(72, Y(q)+4, num(q, 0) if step >= 1 else num(q, 1), 11.5, SOFT, 'end')) for q in np.arange(lo, hi+1e-6, step)]; [T(X(q), y0+hh+18, q//24, 11.5, SOFT, 'middle') for q in range(0, END+1, 48)]; T(X(END/2), y0+hh+36, 'hari sejak hujan mulai', 12, SOFT, 'middle'); return Y
    Y = axes(130, 250, 0, 250, 50, 'Debit', 'm³/detik'); line = lambda c, col, dash='': L([(X(a), Y(b)) for a, b in zip(h, c)], col, 2.4, dash); line(d[:, 1]+d[:, 2], '#555', '6 4'); line(d[:, 3], '#257de0'); line(d[:, 4], '#f47230')
    for i, (s, col) in enumerate(((f'Datang dari kota, puncak {round((d[:, 1]+d[:, 2]).max())}', '#555'), (f'Masuk penerima, puncak {round(d[:, 3].max())}', '#257de0'), (f'Keluar di tepi selatan, puncak {round(d[:, 4].max())}', '#f47230'))): R(620, 148+i*22, 16, 4, col); T(644, 154+i*22, s, 13)
    Y = axes(490, 250, 60, 64, 1, 'Muka air', 'Y'); L([(80, Y(64)), (X(END), Y(64))], RED, 1.6, '6 4'); T(X(END), Y(64)-6, 'tanah sekitar, Y 64', 12, RED, 'end'); line = lambda c, col: L([(X(a), Y(b)) for a, b in zip(h, c)], col, 2.4); line(d[:, 7], '#6a4ce2'); line(d[:, 5], '#257de0'); line(d[:, 6], '#00a888')
    for i, (s, col) in enumerate((('Ujung sungai hilir', '#6a4ce2'), ('Telaga', '#257de0'), ('Dataran', '#00a888'))): R(100+i*200, 806, 18, 5, col); T(126+i*200, 813, s, 13)
    T(40, 842, 'Banjir 2.200 m³/detik dengan pengalihan D bekerja. Aliran normal 15 m³/detik ikut dihitung.', 12.5, SOFT); dr.save(P, 'RECEIVER-HYDROGRAPH.svg', 980, 860, 'Lima belas hari di penerima bertingkat', 'Skenario T16.', t)
def sections(P, D):
    t, T, R, L = pen(); q = D['T16']['receiver']['top']; h = D['T16']['outer']['highest']; V = 14; W = '#a9cbe8'; S = '#e6d9bd'
    for y0, ttl, ground, water, notes, dims in ((96, '1. Telaga, irisan barat–timur di Z 12000', [(40+30, 64), (110, 64), (150, 57), (430, 57), (470, 64), (490, 64), (500, 62.1), (560, 62.1), (570, 56), (640, 56), (650, 64), (700, 64), (740, 60), (1000, 60), (1020, 65), (1040, 65)], [(120, 490, q['XS1'], 57), (490, 648, h['XD1'], 56), (700, 1010, h['XG'], 60)], [(300, 63.3, f'Telaga {num(q["XS1"], 2)}, normal Y 60'), (530, 64.6, 'ambang 62,1'), (606, 63.2, f'Sungai {num(h["XD1"], 2)}'), (860, 63.2, f'Telaga R4 {num(h["XG"], 2)}'), (300, 55.6, 'dasar Y 57')], [(110, 470, '4.800'), (565, 645, '81'), (720, 1010, '2.200')]), (400, '2. Dataran, irisan barat–timur di Z 17000', [(70, 64), (100, 64), (125, 60.25), (445, 60.25), (470, 64), (490, 64), (500, 62.35), (560, 62.35), (570, 56), (640, 56), (650, 64), (700, 64), (740, 60), (1000, 60), (1020, 65), (1040, 65)], [(115, 460, q['XS2'], 60.25), (565, 648, h['XD3'], 56), (720, 1010, h['XG'], 60)], [(290, 63, f'Dataran {num(q["XS2"], 2)}, tanah Y 60,25'), (530, 64.6, 'ambang 62,35'), (606, 63.2, f'Sungai {num(h["XD3"], 2)}'), (860, 63.2, f'Telaga R4 {num(h["XG"], 2)}')], [(100, 470, '6.600'), (565, 645, '81'), (720, 1010, '2.200')])):
        Y = lambda y: y0+30+(68-y)*V; T(40, y0+8, ttl, 14.5, INK, 'start', True); [(L([(66, Y(y)), (1040, Y(y))], '#e4e4e4', 1), T(60, Y(y)+4, f'Y {y}', 11, SOFT, 'end')) for y in (56, 60, 64, 68)]
        for a, c, y, bed in water: R(a, Y(y), c-a, (y-bed)*V, W)
        t.append(f'<polygon points="{" ".join(f"{a},{Y(y):.1f}" for a, y in ground)} {ground[-1][0]},{Y(54)} {ground[0][0]},{Y(54)}" fill="{S}" stroke="#7a6844" stroke-width="1.5"/>'); [L([(a, Y(y)), (c, Y(y))], '#2f6d92', 2) for a, c, y, _ in water]; [T(a, Y(y), s, 12.5, INK, 'middle') for a, y, s in notes]
        for a, c, s in dims: L([(a+4, Y(54)+14), (c-4, Y(54)+14)], SOFT, 1); T((a+c)/2, Y(54)+29, s, 11.5, SOFT, 'middle')
    T(40, 690, 'Tinggi berskala, lebar tidak. Muka air tertinggi dalam 15 hari, skenario T16. Tanah adalah asumsi rancangan.', 12.5, RED); dr.save(P, 'RECEIVER-SECTIONS.svg', 1080, 710, 'Penampang penerima bertingkat (PROPOSED)', 'Permukaan simpanan tetap di bawah tanah sekitar, Y 64. 1 blok = 1 m.', t)
if __name__ == '__main__': F, P = (Path(sys.argv[sys.argv.index(q)+1]) for q in ('--cache', '--out')); D = t_.load(F); maps(P, D); matrix(P, D); hydro(P, D); sections(P, D)
