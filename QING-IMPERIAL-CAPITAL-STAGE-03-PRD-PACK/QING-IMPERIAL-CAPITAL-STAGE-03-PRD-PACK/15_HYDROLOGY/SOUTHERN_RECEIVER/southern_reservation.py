#!/usr/bin/env python3
"""PROVISIONAL SOUTHERN FLOOD RECEIVER RESERVATION (proposal, Java world only): the tiered receiver beside the older reservation of 121.0 km2, which stays as it is. Land use of the whole Java envelope, conflicts with settlements, and one map.
Every 50-block cell counts once; areas stay whole cells and only the last figure is rounded. Usage: southern_reservation.py --out FOLDER"""
import sys
from pathlib import Path
import numpy as np
import receiver as r, receiver_tables as tb, receiver_drawings as rd
z, dr, num = tb.z, rd.dr, tb.z.num; STATUS, INLET_STATUS = 'PROVISIONAL SOUTHERN FLOOD RECEIVER RESERVATION', 'PROVISIONAL SOUTHERN RECEIVER INLET RESERVATION'; T = r.ALT['T']
H = [('H1', 'Calon telaga penerima', T['s1'], 'Muka normal Y 60, dasar Y 57'), ('H2', 'Calon dataran penerima', T['s2'], 'Tanah diandaikan Y 60,25'), ('H3', 'Calon kanal pembagi', T['canal'], 'Lebar air 81, dasar Y 57')]; IDS = z.IDS+[h[0] for h in H]+['A1']
CLASS = {'K': 'Peta kota', 'R': 'Tampungan kandidat', 'J': 'Koridor pengalihan kandidat', 'L': 'Jalur limpasan', 'H': 'Kawasan penerima hilir', 'A': 'Ambang masuk penerima', 'U': 'Belum dapat dipastikan', 'D': 'Masih dapat dikembangkan'}; INLET = (4300, 4700, 10200, 19700)
state = lambda k: z.STATUS if k in 'RJL' else STATUS if k == 'H' else INLET_STATUS if k == 'A' else 'kanonis' if k == 'K' else 'di luar reservasi'
def mask(b): m = np.zeros(z.grid().shape, bool); m[(b[2]-z.JAVA[2])//z.DX:(b[3]-z.JAVA[2])//z.DX, (b[0]-z.JAVA[0])//z.DX:(b[1]-z.JAVA[0])//z.DX] = True; return m
def grid():
    """Older zones keep their cells; the receiver only takes land that was free to develop (D2)."""
    g = z.grid(); free = g == z.IDS.index('D2')
    for i, h in enumerate(H): g[mask(h[2]) & free] = len(z.IDS)+i
    g[mask(INLET) & ((g == z.IDS.index('U4')) | (g == z.IDS.index('D2')))] = len(IDS)-1              # land between the river and the receiver that is not used by anything else
    return g
def cells(): g = grid(); return {k: int((g == i).sum()) for i, k in enumerate(IDS)}
def total(): c = cells(); return {k: sum(n for q, n in c.items() if q[0] == k)/z.KM2 for k in CLASS}
def lost(): old = z.grid(); return {h[0]: {z.IDS[i]: int((old[mask(h[2])] == i).sum())/z.KM2 for i in np.unique(old[mask(h[2])])} for h in H}      # what each part of the receiver lies on
def inlet(): old = z.grid(); m = grid() == len(IDS)-1; return {z.IDS[i]: int((old[m] == i).sum())/z.KM2 for i in np.unique(old[m])}      # what the inlet land was before
def tables(P):
    c, t = cells(), total(); s = lambda f: sum(n for k, n in c.items() if f(k))/z.KM2; one = lambda v: num(v).replace(',', '.')
    tb.write(P, 'SOUTHERN_RESERVATION_ZONES.csv', ['zone', 'name', 'status', *[f'local_{q}' for q in ('x0', 'x1', 'z0', 'z1')], *[f'world_{q}' for q in ('x0', 'x1', 'z0', 'z1')], 'net_km2', 'taken_from', 'settlements', 'note'], [[k, n, STATUS, *b, *z.world(b), c[k]/z.KM2, ' '.join(lost()[k]), z.HOLD, q] for k, n, b, q in H]+[['A1', 'Ambang masuk penerima', INLET_STATUS, *INLET, *z.world(INLET), c['A1']/z.KM2, ' '.join(inlet()), z.HOLD, 'Kotak luar; kanal H3 di dalamnya tidak dihitung di sini']])
    tb.write(P, 'COMBINED_LAND_USE.csv', ['class', 'name', 'status', 'net_km2', 'share_of_java_pct', 'share_outside_city_pct', 'settlements', 'ground_verified'], [[k, n, state(k), t[k], round(t[k]/3, 1), '' if k == 'K' else round(t[k]/2.5, 1), 'tidak berlaku' if k == 'K' else z.LOOK if k == 'D' else z.HOLD, '' if k == 'K' else 'belum'] for k, n in CLASS.items()])
    tb.write(P, 'COMBINED_TOTALS.csv', ['total', 'exact_km2', 'rounded_km2'], [[n, v, one(v)] for n, v in ((z.STATUS, z.reserved()), (STATUS, t['H']), (INLET_STATUS, t['A']), ('Ketiga reservasi sementara', s(lambda k: k[0] in 'RJLHA')), ('Penempatan final permukiman ditunda', s(lambda k: k[0] in 'RJLHAU')), ('Masih dapat dikembangkan', t['D']), ('Di luar peta kota', s(lambda k: k != 'K')), ('Dunia Java wilayah Qing', s(lambda k: True)))])
    tb.write(P, 'SETTLEMENT_CONFLICTS.csv', ['zone', 'class', 'km2', 'possible_conflict', 'treatment'], [[k, CLASS[k[0]], c[k]/z.KM2, {'R': 'tinggi: terendam saat banjir ekstrem', 'H': 'tinggi: terendam saat banjir ekstrem', 'A': 'tinggi: ambang masuk', 'J': 'tinggi: bendung atau sungai', 'L': 'tinggi: limpasan', 'U': 'belum diketahui', 'D': 'tidak dengan rancangan ini'}[k[0]], z.LOOK if k[0] == 'D' else z.HOLD] for k in IDS if k != 'K']); return t
def draw(P):
    c, tot = cells(), total(); t, T_, R, L = rd.pen(); k = .034; X, Y = lambda q: 50+(q+2500)*k, lambda q: 92+(q+10000)*k; INK, SOFT, RED = dr.INK, dr.SOFT, dr.RED; F = {'K': dr.IN, 'R': 'url(#d)', 'J': 'url(#h)', 'L': 'url(#l)', 'H': rd.NEW, 'A': '#f2b8d4', 'U': 'url(#u)', 'D': '#dff0c8'}; g = grid(); keys = list(CLASS); cls = np.array([keys.index(i[0]) for i in IDS])[g]
    for n, q in enumerate(keys):
        run = {}
        for row in range(g.shape[0]+1):
            now = set()
            if row < g.shape[0]: e = np.flatnonzero(np.diff(np.concatenate([[0], (cls[row] == n).astype(int), [0]]))); now = set(zip(e[::2].tolist(), e[1::2].tolist()))
            for s in [s for s in run if s not in now]: a = run.pop(s); R(X(z.JAVA[0]+s[0]*z.DX), Y(z.JAVA[2]+a*z.DX), (s[1]-s[0])*z.DX*k, (row-a)*z.DX*k, F[q])
            [run.setdefault(s, row) for s in now]
    for b, col in [(q[2][0], dr.STORE) for q in z.Z if q[0][0] == 'R']+[(h[2], '#1b5c93') for h in H]: R(X(b[0]), Y(b[2]), (b[1]-b[0])*k, (b[3]-b[2])*k, 'none', col, 2)
    R(X(0), Y(0), 5000*k, 10000*k, 'none', INK, 3); R(X(z.JAVA[0]), Y(z.JAVA[2]), 10000*k, 30000*k, 'none', INK, 1.4); dr.city(R, L, X, Y, k); L([(X(r.x.w.river_x(q)), Y(q)) for q in range(500, 9501, 100)], '#2f6d92', 3); L([(X(4800), Y(19000)), (X(4800), Y(20000)+20)], '#2f6d92', 3, '', 'k'); T_(X(4500), Y(20000)+18, 'batas terkendali, 17 m³/detik', 12, INK, 'end')
    for i, a, b in (('R1', 1000, -6200), ('R2', 6300, -6200), ('R3', 6300, 3700), ('R4', 6300, 15000), ('J1', 4800, -3050), ('J5', 4800, 16500), ('L1', 5000, -950), ('L2', 5100, 6900), ('U1', 4750, -7800), ('U2', 900, -1350), ('D1', -1250, 5600), ('D2', -1500, 12400), ('H1', 1900, 12400), ('H2', 1000, 17300), ('H3', 4150, 11000), ('A1', 4500, 18600)): R(X(a)-14, Y(b)-10, 28, 20, '#fff', INK, 1.2); T_(X(a), Y(b)+5, i, 12.5, INK, 'middle', True)
    T_(X(2300), Y(4200), 'PETA KOTA', 12.5, INK, 'middle', True); p = 440; T_(p, 104, 'Penggunaan lahan di dunia Java, 300 km²', 15, INK, 'start', True); say = {'K': 'Tidak diubah', 'R': 'Reservasi lama, tidak berubah', 'J': 'Reservasi lama, tidak berubah', 'L': 'Reservasi lama; bukan jalur aman', 'H': 'Reservasi tersendiri: kanal, telaga, dan dataran', 'A': 'Reservasi tersendiri: antara sungai dan penerima', 'U': 'Di luar reservasi; permukiman ditunda', 'D': 'Calon lokasi permukiman boleh dicari'}
    for i, (q, n) in enumerate(CLASS.items()): y = 122+i*46; R(p, y, 32, 24, F[q], INK, 1.2); T_(p+44, y+11, n, 13.5, INK, 'start', True); T_(p+44, y+28, say[q], 12, SOFT); T_(p+440, y+18, f'{num(tot[q], 3)} km²', 14, INK, 'end', True)
    y = 526; T_(p, y, 'Tiga reservasi sementara, dicatat terpisah', 15, INK, 'start', True); w = sum(tot[q] for q in 'RJLHA')
    for i, (n, v, b) in enumerate((('Pengendalian banjir (R, J, L)', z.reserved(), False), ('Penerima banjir selatan (H)', tot['H'], False), ('Ambang masuk penerima (A)', tot['A'], False), ('Jumlah tepat', w, True))): T_(p, y+26+i*22, n, 13, INK, 'start', b); T_(p+440, y+26+i*22, f'{num(v, 3)} km²', 13, INK, 'end', b)
    T_(p, y+114, f'Dibulatkan sesudah dijumlahkan: {num(w)} km².', 13, INK); y = 676; T_(p, y, 'Kawasan penerima hilir', 15, INK, 'start', True)
    for i, h in enumerate(H): T_(p, y+24+i*21, h[0], 13, INK, 'start', True); T_(p+34, y+24+i*21, h[1], 13); T_(p+440, y+24+i*21, num(c[h[0]]/z.KM2, 3), 13, INK, 'end')
    for i, (s, col) in enumerate((('Tidak berlaku di Bedrock. Semuanya di dalam batas dunia Java.', INK), ('Rencana 24–36 permukiman tetap utuh; penempatan final ditunda', INK), (f'di {num(sum(tot[q] for q in "RJLHAU"), 2)} km². Tersisa {num(tot["D"], 2)} km² untuk calon lokasi.', INK), ('Tanah dan elevasi belum disurvei di zona mana pun.', RED), ('Rancangan tetap PROPOSED. Kegagalan pengalihan hulu belum teratasi.', RED))): T_(p, 792+i*21, s, 13, col)
    dr.save(P, 'COMBINED-RESERVATION-MAP.svg', 920, 1160, 'Tiga reservasi sementara di dunia Java', 'Proposal terpisah. Masterplan dan koordinat kanonis tidak diubah. Utara di atas.', t)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); P = Path(sys.argv[sys.argv.index('--out')+1]); t = tables(P); draw(P); print(t, sum(t.values()), {k: v/z.KM2 for k, v in cells().items() if k[0] in 'HD'}, lost(), 'ambang di luar reservasi', inlet())
