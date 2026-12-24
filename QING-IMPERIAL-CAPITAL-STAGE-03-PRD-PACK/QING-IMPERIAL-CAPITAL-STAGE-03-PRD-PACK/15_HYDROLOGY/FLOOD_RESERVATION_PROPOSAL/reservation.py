#!/usr/bin/env python3
"""PROVISIONAL FLOOD MANAGEMENT RESERVATION (proposal, Java world only): divides the canonical Java envelope of the Qing region into land-use zones and draws them.
Reads project data; changes none of it. Zone limits outside the reserved land are WORKING ASSUMPTIONS, no ground was surveyed. Usage: reservation.py --out FOLDER"""
import csv, sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'EXTREME_FLOOD_DIVERSION'))
import diversion as x, drawings as dr
STATUS, RESERVED = 'PROVISIONAL FLOOD MANAGEMENT RESERVATION', 'RJL'; JAVA = (-2500, 7500, -10000, 20000); CITY = (0, 5000, 0, 10000); DX = 50; HOLD, LOOK = 'penempatan final ditunda', 'calon lokasi boleh dicari; final menunggu survei'
CLASS = {'K': 'Peta kota', 'R': 'Tampungan kandidat', 'J': 'Koridor pengalihan kandidat', 'L': 'Jalur limpasan', 'U': 'Belum dapat dipastikan', 'D': 'Masih dapat dikembangkan'}
# id, name, boxes (local x0, x1, z0, z1), note. The first zone that covers a cell owns it.
Z = [('K', 'Peta kota, sama dengan dunia Bedrock', [CITY], 'Tidak diubah oleh proposal ini'),
 ('R1', 'Calon retensi barat', [x.H1_BOX], 'Tanah diandaikan Y 60,5'), ('R2', 'Calon retensi timur', [x.H2_BOX], 'Tanah diandaikan Y 60,5'), ('R3', 'Calon dataran banjir timur', [x.F_BOX], 'Tanah diandaikan Y 61,5 turun ke 60,5'), ('R4', 'Calon telaga tenggara', [x.G_BOX], 'Tanah diandaikan Y 60'),
 ('J1', 'Kolam bendung utara dan ambangnya', [x.P_BOX, (4300, 4650, -4000, -2700), (4950, 5200, -4000, -2000)], 'Pembagi air ke R1, R2, dan R3'), ('J2', 'Sungai dari bendung ke peta kota', [(4700, 4900, -2000, 0)], 'Perpanjangan sungai, belum kanonis'), ('J3', 'Penghubung R2 ke R3', [(5200, 7400, -2700, -2500)], 'Pengosongan retensi timur'), ('J4', 'Penghubung R3 ke R4', [(5200, 7400, 9900, 10200)], 'Aliran dataran ke telaga'), ('J5', 'Sungai hilir', [(4700, 4900, 10000, 20000)], 'Lebar air 81 ditambah tepi; penerima sesudah tepi selatan tidak ada datanya'),
 ('L1', 'Limpasan di atas tanggul utara', [(4450, 5200, -2000, 0)], 'Bekerja bila pengalihan hulu gagal; menuju kota, bukan jalur aman'), ('L2', 'Limpasan tepi timur sungai', [(5000, 5200, 0, 10000), (4900, 5200, 10000, 20000)], 'Air di atas Y 64 menuju R3 dan R4'), ('L3', 'Pelimpah telaga ke tepi selatan', [(6800, 7000, 19700, 20000)], 'Ambang Y 62 selebar 130'),
 ('U1', 'Hulu bendung', [(4300, 5200, -10000, -4000)], 'Tanggul pengarah banjir belum dirancang'), ('U2', 'Antara bendung, retensi, dan kota', [(-2500, 5200, -2700, 0)], 'Sebaran air bila bendung gagal belum dimodelkan; jalan ke utara belum ditetapkan'), ('U3', 'Pinggiran tampungan dan tepi dunia', [(-2500, -2300, -10000, -2700), (-2300, 4300, -10000, -9700), (5200, 7500, -10000, -9700), (7400, 7500, -10000, 20000), (5200, 7400, 19700, 20000)], 'Tapak tanggul Y 65 belum dirancang'), ('U4', 'Tepi barat sungai hilir', [(4500, 4700, 10000, 20000)], 'Lebar sempadan belum ditetapkan'), ('U5', 'Jalur air masuk dari barat', [(-2500, 0, 1550, 1750)], 'Rute pasokan ke W01 di luar peta belum digambar'),
 ('D1', 'Barat kota', [(-2500, 0, 0, 10000)], 'Tidak dipakai alternatif D'), ('D2', 'Barat daya', [(-2500, 4500, 10000, 20000)], 'Tidak dipakai alternatif D')]
world = lambda b: (b[0]+21500, b[1]+21500, b[2]-5000, b[3]-5000); IDS = [z[0] for z in Z]; NOTE = {z[0]: z for z in Z}
def grid():
    """Index of the zone that owns each 50-block cell of the Java envelope; -1 where none does."""
    g = np.full(((JAVA[3]-JAVA[2])//DX, (JAVA[1]-JAVA[0])//DX), -1)
    for i, (_, _, B, _) in enumerate(Z):
        for a, b, c, d in B: m = np.zeros(g.shape, bool); m[(c-JAVA[2])//DX:(d-JAVA[2])//DX, (a-JAVA[0])//DX:(b-JAVA[0])//DX] = True; g[m & (g < 0)] = i
    return g
KM2 = 1_000_000//(DX*DX)                                                     # cells in one km2; areas stay whole cells until the last step
def cells(): g = grid(); return {k: int((g == i).sum()) for i, k in enumerate(IDS)}
def covers():
    """For every zone the cells inside its own boxes, split by the zone that owns them: {zone: {owner: cells}}. The sum is the gross area, the part owned by the zone itself the net area."""
    g, out = grid(), {}
    for k, _, B, _ in Z:
        m = np.zeros(g.shape, bool)
        for a, b, c, d in B: m[(c-JAVA[2])//DX:(d-JAVA[2])//DX, (a-JAVA[0])//DX:(b-JAVA[0])//DX] = True
        out[k] = {IDS[i]: int((g[m] == i).sum()) for i in np.unique(g[m])}
    return out
def areas(): return {k: n/KM2 for k, n in cells().items()}
def total(): a = cells(); return {c: sum(n for k, n in a.items() if k[0] == c)/KM2 for c in CLASS}
def reserved(): return sum(n for k, n in cells().items() if k[0] in RESERVED)/KM2            # official total: whole net cells first, rounding afterwards
rule = lambda k: 'tidak berlaku' if k == 'K' else LOOK if k[0] == 'D' else HOLD
num = lambda q, d=1: str(Decimal(repr(float(q))).quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP)).replace('.', ',')
def tables(P):
    a, t, v = areas(), total(), covers(); gross = {k: sum(o.values())/KM2 for k, o in v.items()}; out = lambda f, h, r: (lambda p: (csv.writer(p).writerow(h), csv.writer(p).writerows(r), p.close()))(open(P/f, 'w', encoding='utf-8-sig', newline=''))
    out('RESERVATION_ZONES.csv', ['zone', 'class', 'name', 'status', 'part', *[f'local_{q}' for q in ('x0', 'x1', 'z0', 'z1')], *[f'world_{q}' for q in ('x0', 'x1', 'z0', 'z1')], 'zone_gross_km2', 'zone_net_km2', 'counted_in_other_zones_km2', 'settlements', 'note'], [[k, CLASS[k[0]], n, STATUS if k[0] in RESERVED else 'kanonis' if k == 'K' else 'di luar reservasi', j, *map(int, b), *map(int, world(b)), gross[k], a[k], sum(n for o, n in v[k].items() if o != k)/KM2, rule(k), s] for k, n, B, s in Z for j, b in enumerate(B, 1)])
    out('LAND_USE.csv', ['class', 'name', 'status', 'net_km2', 'share_of_java_pct', 'share_outside_city_pct', 'settlements', 'ground_verified'], [[c, n, STATUS if c in RESERVED else 'kanonis' if c == 'K' else 'di luar reservasi', t[c], round(t[c]/3, 1), '' if c == 'K' else round(t[c]/2.5, 1), rule(c), '' if c == 'K' else 'belum'] for c, n in CLASS.items()])
    out('ZONE_OVERLAPS.csv', ['zone', 'counted_in', 'overlap_km2', 'both_reserved'], [[k, o, n/KM2, 'ya' if k[0] in RESERVED and o[0] in RESERVED else 'tidak'] for k in IDS for o, n in v[k].items() if o != k])
    c = cells(); s = lambda f: sum(n for k, n in c.items() if f(k))/KM2; out('AREA_TOTALS.csv', ['total', 'exact_km2', 'rounded_km2'], [[n, q, str(num(q)).replace(',', '.')] for n, q in ((STATUS, reserved()), ('Koridor pengalihan dan jalur limpasan', s(lambda k: k[0] in 'JL')), ('Penempatan final permukiman ditunda', s(lambda k: k[0] in 'RJLU')), ('Di luar peta kota', s(lambda k: k != 'K')), ('Dunia Java wilayah Qing', s(lambda k: True)))]); return a, t
def draw(P):
    a, tot = areas(), total(); t, T, R, L = dr.pen(); k = .034; X, Y = lambda q: 50+(q+2500)*k, lambda q: 92+(q+10000)*k; INK, SOFT, RED = dr.INK, dr.SOFT, dr.RED
    t.append('<defs><pattern id="u" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="8" height="8" fill="#ececec"/><path d="M0 0V8" stroke="#8c8c8c" stroke-width="1.4"/></pattern><pattern id="l" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#fbd9c2"/><path d="M0 3H6" stroke="#c4501a" stroke-width="1.5"/></pattern></defs>')
    F = {'K': dr.IN, 'R': 'url(#d)', 'J': 'url(#h)', 'L': 'url(#l)', 'U': 'url(#u)', 'D': '#dff0c8'}; g = grid(); cls = np.array([list(CLASS).index(z[0][0]) for z in Z])[g]
    for c in range(len(CLASS)):                                             # merge equal cells into strips, then equal strips into boxes
        run, col = {}, F[list(CLASS)[c]]
        for r in range(g.shape[0]+1):
            now = set()
            if r < g.shape[0]:
                e = np.flatnonzero(np.diff(np.concatenate([[0], (cls[r] == c).astype(int), [0]]))); now = set(zip(e[::2].tolist(), e[1::2].tolist()))
            for s in [s for s in run if s not in now]: q = run.pop(s); R(X(JAVA[0]+s[0]*DX), Y(JAVA[2]+q*DX), (s[1]-s[0])*DX*k, (r-q)*DX*k, col)
            [run.setdefault(s, r) for s in now]
    for z, _, B, _ in Z:
        if z[0] == 'R': b = B[0]; R(X(b[0]), Y(b[2]), (b[1]-b[0])*k, (b[3]-b[2])*k, 'none', dr.STORE, 2)
    R(X(0), Y(0), 5000*k, 10000*k, 'none', INK, 3); R(X(JAVA[0]), Y(JAVA[2]), 10000*k, 30000*k, 'none', INK, 1.4); dr.city(R, L, X, Y, k); L([(X(dr.w.river_x(z)), Y(z)) for z in range(500, 9501, 100)], '#2f6d92', 3)
    for z, p, q in (('R1', 1000, -6200), ('R2', 6300, -6200), ('R3', 6300, 3700), ('R4', 6300, 15000), ('J1', 4800, -3050), ('J5', 4800, 16500), ('L1', 5000, -950), ('L2', 5100, 6900), ('U1', 4750, -7800), ('U2', 900, -1350), ('U5', -1250, 1650), ('D1', -1250, 5600), ('D2', 1000, 15000)): R(X(p)-14, Y(q)-10, 28, 20, '#fff', INK, 1.2); T(X(p), Y(q)+5, z, 12.5, INK, 'middle', True)
    T(X(2300), Y(4200), 'PETA KOTA', 12.5, INK, 'middle', True); L([(X(JAVA[0]), 1130), (X(JAVA[0]+5000), 1130)], INK, 3); T(X(JAVA[0]), 1150, '5.000 blok', 12); T(X(7500), 1130, 'Utara di atas', 12, SOFT, 'end'); T(X(7500), 1147, 'Dunia X 19000–29000, Z −15000–15000', 12, SOFT, 'end')
    p = 440; T(p, 104, 'Penggunaan lahan di dunia Java, 300 km²', 15, INK, 'start', True); say = {'K': 'Tidak diubah', 'R': 'Reservasi sementara; permukiman ditunda', 'J': 'Reservasi sementara; permukiman ditunda', 'L': 'Reservasi sementara; bukan jalur aman', 'U': 'Di luar reservasi; permukiman ditunda', 'D': 'Calon lokasi permukiman boleh dicari'}
    for i, (c, n) in enumerate(CLASS.items()): y = 122+i*46; R(p, y, 32, 24, F[c], INK, 1.2); T(p+44, y+11, n, 13.5, INK, 'start', True); T(p+44, y+28, say[c], 12, SOFT); T(p+440, y+18, f'{num(tot[c])} km²', 14, INK, 'end', True)
    y = 428; T(p, y, 'Zona', 15, INK, 'start', True); T(p+440, y, 'luas bersih, km²', 12, SOFT, 'end')
    for i, z in enumerate(q for q in IDS if q != 'K'): T(p, y+24+i*21, z, 13, INK, 'start', True); T(p+34, y+24+i*21, NOTE[z][1], 13); T(p+440, y+24+i*21, num(a[z], 3), 13, INK, 'end')
    y = 862
    for i, (s, c) in enumerate(((STATUS, RED), (f'Zona R, J, dan L: {num(reserved(), 3)} km², dibulatkan {num(reserved())}; hanya di dunia Java.', INK), ('Setiap petak dihitung satu kali. J2 dan L1 bertumpang tindih 0,4 km²,', INK), ('dihitung sebagai J2. L1 bruto 1,5 km², bersih 1,1 km².', INK), ('Tidak berlaku di Bedrock: di sana wilayah ini tidak ada.', INK), ('Ketinggian dan jenis tanah belum diverifikasi di zona mana pun.', INK), ('Alternatif D tetap PROPOSED; 2 dari 10 skenario wajib belum terpenuhi.', INK), ('"Masih dapat dikembangkan" berarti tidak dipakai alternatif D,', INK), ('bukan terbukti aman dari banjir.', INK))): T(p, y+i*21, s, 13.5 if i == 0 else 13, c, 'start', i == 0)
    dr.save(P, 'RESERVATION-MAP.svg', 920, 1170, 'Usulan reservasi pengendalian banjir di dunia Java', 'Proposal terpisah untuk ditinjau pemilik. Masterplan dan koordinat kanonis tidak diubah.', t)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); P = Path(sys.argv[sys.argv.index('--out')+1]); a, t = tables(P); draw(P); print('sel tanpa zona', int((grid() < 0).sum())); print({k: round(v, 3) for k, v in a.items()}); print({k: round(v, 3) for k, v in t.items()}, sum(t.values()))
