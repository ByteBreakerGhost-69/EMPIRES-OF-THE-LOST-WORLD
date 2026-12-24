#!/usr/bin/env python3
"""Tables and drawings of the Eastern River flood study (PROPOSED). Usage: tables.py --cache FOLDER --out FOLDER"""
import csv, json, sys
from pathlib import Path
import numpy as np
import east_river as e, outlet_river as o, review_checks as rc
r, g, w = e.r, e.g, e.w; num = lambda q, d=2: f'{q:.{d}f}'.replace('.', ','); peak = lambda d: round(max(d['top']['MW'], d['top']['ME']), 2)
def normal(flow):
    """Steady level of the river alone for its own flow, by the energy method."""
    return {k: round(o.level_exact(flow, total=9500-z, step=50.), 3) for k, z in (('ujung utara', 500), ('W27', 1000), ('W17', 4503), ('W21', 5560), ('W24', 8310))}
def overflow(F, i, base, reaches):
    """Ground west of the river that the river itself reaches: wetter than in the twin run, and joined without a gap to the bank of a reach that stood over Y 64."""
    a, b = (np.load(F/f'{k}.npz')['htop'] for k in (i, base)); M = e.f.land(50); near = M['node'] >= g.IX['Q01']; more = (a > .02) & (a-b > .01) & (M['water'] < 0) & ~M['river']; west = more & (M['X'] < np.array([w.river_x(min(9500, max(500, z))) for z in M['Z'][:, 0]])[:, None]); seen = west & np.isin(M['node'], [g.IX[q] for q in reaches]) & (M['near'] < 75)
    while True:                                                            # spread over neighbours
        wide = seen.copy(); wide[1:] |= seen[:-1]; wide[:-1] |= seen[1:]; wide[:, 1:] |= seen[:, :-1]; wide[:, :-1] |= seen[:, 1:]; wide &= west
        if (wide == seen).all(): break
        seen = wide
    west = seen
    if not west.any(): return None
    X, Z = M['X'][west], M['Z'][west]; hit = [k for k, q in w.fixed().items() if ((X > q[0]-25) & (X < q[1]+25) & (Z > q[2]-25) & (Z < q[3]+25)).any()]; return dict(cells=west, x=int(X.min()-25), z=(int(Z.min()-25), int(Z.max()+25)), area=int(west.sum()*2500), depth=round(float(a[west].max())*100), places=hit)
def pen():
    t = []
    def T(x, y, s, z=12, col='#333', an='start', b=False): t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{col}" text-anchor="{an}"{" font-weight=%s700%s" % (chr(34), chr(34)) if b else ""}>{s}</text>')
    def R(x, y, a, b, f, st='none', op=1): t.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{a:.1f}" height="{b:.1f}" fill="{f}" stroke="{st}" fill-opacity="{op}"/>')
    def L(p, col, sw=2, dash=''): t.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="none" stroke="{col}" stroke-width="{sw}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')
    return t, T, R, L
def svg(F, name, W, H, title, sub, t): (F/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Segoe UI, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/><text x="40" y="36" font-size="20" font-weight="700" fill="#1d1d1d">{title}</text><text x="40" y="57" font-size="12" fill="#555">{sub}</text>'+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def waves(F):
    t, T, R, L = pen(); TOP = 400
    for x0, title, h, runs in ((80, 'Hujan 24 jam, puncak sungai 6 jam sesudah puncak hujan', 24, ((250, 6.), (150, 6.), (75, 6.))), (620, 'Hujan 6 jam, puncak 250', 6, ((250, 6.), (250, 0.)))):
        X, Y = lambda a: x0+a*5.6, lambda q: 420-q/TOP*310; T(x0, 98, title, 14, '#222', 'start', True); R(X(0), Y(TOP), h*5.6, 310, '#dfe8ee'); T(X(h/2), Y(TOP)+16, 'hujan', 11.5, '#4a6474', 'middle')
        for q in range(0, 401, 100): L([(X(0), Y(q)), (X(84), Y(q))], '#e2e2e2', 1); T(X(0)-8, Y(q)+4, q, 11, '#666', 'end')
        for a in range(0, 85, 12): T(X(a), 438, a, 11, '#666', 'middle')
        T(X(42), 456, 'jam sejak hujan mulai', 11.5, '#666', 'middle')
        for q, s in ((231, 'kapasitas rendah 231'), (306, 'kapasitas nominal 306'), (365, 'kapasitas tinggi 365')): L([(X(0), Y(q)), (X(84), Y(q))], '#a3271f', 1.6 if q == 306 else 1, '' if q == 306 else '6 4'); T(X(84), Y(q)-5, s, 11.5, '#a3271f', 'end')
        for (p, lag), col, (lx, ls) in zip(runs, ('#1f5f86', '#4d93b8', '#93bfd6') if h == 24 else ('#1f5f86', '#c4661f'), ((28, '250, dipakai'), (28, '150'), (28, '75')) if h == 24 else ((33, 'datang 6 jam sesudahnya'), (1.5, 'bersamaan'))): q = e.wave(float(p), storm=float(h), lag=lag); L([(X(a/4), Y(q(a/4))) for a in range(0, 337)], col, 3); T(X(lx), Y(q(lx))-9 if ls != 'bersamaan' else Y(262), ls, 12, col if col != '#93bfd6' else '#5b8ba4', 'start', True)
    T(80, 76, 'm³/detik', 11.5, '#666'); T(620, 76, 'm³/detik', 11.5, '#666'); svg(F, 'HYDROGRAPH.svg', 1130, 480, 'Gelombang banjir Sungai Timur di ujung utara peta (asumsi)', 'Debit normal 15. Naik halus, puncak 2 jam, lalu surut dengan tetapan 24 jam. Bentuknya asumsi proyek, bukan pengukuran.', t)
def boundary(F, D):
    t, T, R, L = pen(); a, b = D['P01']['balance_Mm3'], D['H01']['balance_Mm3']; t.append('<defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1f5f86"/></marker></defs>')
    def A(p, s, x, y, an='middle', dash=False): t.append(f'<polyline points="{" ".join(f"{q[0]},{q[1]}" for q in p)}" fill="none" stroke="#1f5f86" stroke-width="3" marker-end="url(#m)"{" stroke-dasharray=%s7 5%s" % (chr(34), chr(34)) if dash else ""}/>'); [T(x, y+i*16, q, 12, '#1d4e6e', an, i == 0) for i, q in enumerate(s)]
    for x0, d, ttl, hrs in ((60, a, 'Badai rancangan, puncak 250', 42), (590, b, 'Banjir alami 2.200 seperti 1939', 120)):
        T(x0, 92, f'{ttl}, {hrs} jam', 15, '#222', 'start', True); R(x0+70, 230, 300, 300, '#f4eedd', '#555'); T(x0+82, 252, 'batas peta', 11.5, '#666'); R(x0+290, 230, 22, 300, '#6fa5c4'); T(x0+160, 372, 'Kota, padang,', 13, '#5c2117', 'middle', True); T(x0+160, 390, 'dan tanah', 13, '#5c2117', 'middle', True); T(x0+160, 412, f'tertinggal {num(d["kept_in_water"]+d["kept_on_ground"], 1)}', 12, '#5c2117', 'middle'); A([(x0+301, 140), (x0+301, 226)], [f'masuk {num(d["river_north"], 1)}'], x0+318, 168, 'start'); A([(x0+301, 532), (x0+301, 600)], [f'keluar {num(d["river_south"], 1)}'], x0+318, 580, 'start'); A([(x0+170, 150), (x0+170, 226)], [f'hujan {num(d["rain_run_off"]+d["rain_on_water"], 1)}'], x0+158, 168, 'end'); A([(x0+18, 300), (x0+68, 300)], [f'pasokan {num(d["supply"], 1)}'], x0+4, 286, 'start'); A([(x0+314, 330), (x0+400, 330)], ['tepi timur', num(d['over_east_bank'], 1)], x0+406, 326, 'start', True); A([(x0+225, 440), (x0+288, 440)], [f'{num(d["city_to_river"], 1)}'], x0+250, 432)
        if d['led_outside'] > 0: A([(x0+301, 128), (x0+490, 128), (x0+490, 600)], ['dialihkan', 'di luar peta', num(d['led_outside'], 1)], x0+480, 430, 'end', True); T(x0+318, 118, f'banjir alami {num(d["natural_flood"], 1)}', 12, '#1d4e6e', 'start', True)
    T(60, 640, 'Semua angka dalam juta m³. Penguapan 0,04 dan 0,10 tidak digambar. Selisih neraca di bawah 0,0001. Garis putus-putus: air yang meninggalkan sistem.', 12, '#555'); T(60, 658, 'Pengalihan di luar peta adalah syarat batas yang diandaikan. Tidak ada bangunan pengalih yang dirancang di dalam proyek.', 12, '#a3271f'); svg(F, 'SYSTEM-BOUNDARY.svg', 1150, 680, 'Batas sistem dan neraca air seluruh domain (PROPOSED)', 'Yang masuk peta dibatasi 250 m³/detik. Sisanya tidak dianggap tertampung palung proyek.', t)
def spill_map(F, O):
    t, T, R, L = pen(); k = .2; X, Y = lambda a: 50+(a-2900)*k, lambda b: 84+b*k; R(50, 84, 2100*k, 4050*k, '#f4eedd', '#888'); M = e.f.land(50)
    for q, b in w.BASINS.items():
        if b[1] and b[1][1] > 2900 and b[1][2] < 4050: R(X(max(2900, b[1][0])), Y(b[1][2]), (b[1][1]-max(2900, b[1][0]))*k, (min(4050, b[1][3])-b[1][2])*k, '#cfe0b8' if q[0] == 'T' else '#a9cbdc')
    for i, col in (('P17', '#f3d7a2'), ('P57', '#e6a55a'), ('P14', '#c4661f')):
        for x, z in zip(M['X'][O[i]['cells']], M['Z'][O[i]['cells']]):
            if x > 2900 and z < 4050 and M['node'][int(z//50), int(x//50)] >= 0: R(X(x-25), Y(z-25), 50*k, 50*k, col)
    for ch in w.CH.values():
        for a, b in zip(ch['line'], ch['line'][1:]):
            if min(a[1], b[1]) < 4050 and max(a[0], b[0]) > 2900: L([(X(max(2900, a[0])), Y(min(4050, a[1]))), (X(max(2900, b[0])), Y(min(4050, b[1])))], '#6fa5c4', 2)
    for nm, q in w.WALLS.items():
        if q[1] > 2900 and q[2] < 4050: R(X(max(2900, q[0])), Y(q[2]), (q[1]-max(2900, q[0]))*k, max(2, (min(4050, q[3])-q[2])*k), '#6b4a3a')
    L([(X(w.river_x(z)), Y(z)) for z in range(500, 4051, 50)], '#2f6d92', 6); T(X(3880), Y(1030), 'Petak timur', 12, '#33491c', 'middle', True); T(X(3700), Y(2600), 'Inner City', 13, '#6b4a3a', 'middle', True); T(X(4710), Y(3400), 'Sungai', 12, '#2f6d92'); x = 520; T(x, 108, 'Tanah di tepi barat yang basah oleh luapan', 14, '#222', 'start', True)
    for i, (key, col, s) in enumerate((('P14', '#c4661f', 'Kapasitas 231, 6 jam, puncak bersamaan'), ('P57', '#e6a55a', 'Kapasitas 231, hilir peta Y 63'), ('P17', '#f3d7a2', 'Sama, dan lahan di timur tidak menampung air'))): R(x, 124+i*56, 22, 14, col, '#8a6a3a'); T(x+32, 135+i*56, s, 12.5, '#222'); T(x+32, 152+i*56, f'Z {O[key]["z"][0]}–{O[key]["z"][1]}, sampai X {O[key]["x"]}, paling dalam {O[key]["depth"]} cm', 12, '#555')
    for i, s in enumerate(('Luapan mulai di ujung utara, ruas Z 500–1000.', 'Ke barat: mengalir di atas ladang, masuk petak timur', 'dan kanal, lalu kembali ke sungai saat surut.', 'Ke timur: meninggalkan peta. Itu syarat batas,', 'bukan jalur yang sudah dirancang.', 'Tidak ada bangunan bernama yang terkena.')): T(x, 330+i*20, s, 12.5)
    svg(F, 'OVERFLOW-MAP.svg', 960, 920, 'Letak luapan Sungai Timur pada puncak 250 (PROPOSED)', 'Koordinat lokal, utara di atas. Pada kapasitas nominal 306 tidak ada luapan.', t)
def results(F, D):
    t, T, R, L = pen(); G = (('Puncak 250, kapasitas 306', (('P01', '200 mm, 24 jam'), ('P03', 'Badai kedua, 24 jam'), ('P04', '300 mm, 24 jam'), ('P02', '200 mm, 6 jam; puncak sungai 6 jam sesudahnya'), ('P52', '200 mm, 6 jam; puncak bersamaan'))), ('Hujan 6 jam, puncak bersamaan', (('P24', 'Kapasitas 365'), ('P14', 'Kapasitas 231'), ('P34', 'Puncak 150'), ('P44', 'Puncak 75'), ('P58', 'Badai kedua'), ('P59', 'Badai kedua, kapasitas 231'))), ('Hujan 24 jam', (('P11', 'Kapasitas 231'), ('P13', 'Badai kedua, kapasitas 231'), ('P31', 'Puncak 150'), ('P41', 'Puncak 75'), ('P55', 'Hilir peta Y 63'))), ('Kegagalan komponen, 24 jam', (('P71', 'Satu bukaan W21 macet, tanpa cadangan'), ('P73', 'Sambungan X2 tersumbat penuh'), ('P75', 'Kedua petak utara gagal'), ('P78', 'Semua mulut tertutup, badai kedua'))), ('Kegagalan komponen, 6 jam bersamaan', (('P85', 'Satu bukaan W21 macet, tanpa cadangan'), ('P88', 'Lengan utara tersumbat'), ('P87', 'Kedua petak utara gagal')))); X = lambda y: 430+(y-62.2)/1.3*430; y = 118; top = y-14
    H = y+sum(26+len(q)*21 for _, q in G)
    for a in (62.5, 63, 63.5): L([(X(a), top), (X(a), H-10)], '#a3271f' if a == 63 else '#ddd', 1.6 if a == 63 else 1); T(X(a), top-6, '63 batas' if a == 63 else num(a, 1), 11.5, '#a3271f' if a == 63 else '#555', 'middle', a == 63)
    for ttl, q in G:
        T(40, y+4, ttl, 12.5, '#222', 'start', True); y += 22
        for i, s in q: m = peak(D[i]); bad = m > 63.005; T(416, y+4, s, 12, '#333', 'end'); L([(X(62.2), y), (X(m), y)], '#d5d5d5', 2); t.append(f'<rect x="{X(m)-5:.1f}" y="{y-5}" width="10" height="10" fill="#b3261e"/>' if bad else f'<circle cx="{X(m):.1f}" cy="{y}" r="5" fill="#2a6f97"/>'); T(900, y+4, num(m), 12, '#a3271f' if bad else '#333', 'start', bad); y += 21
        y += 4
    svg(F, 'RIVER-RESULTS.svg', 960, H+8, 'Muka moat tertinggi dengan gelombang banjir Sungai Timur', 'Rancangan revisi 1. Lingkaran biru: batas Y 63 terjaga. Kotak merah: terlewati. Uji sungai Y 64 terpisah dan lebih berat.', t)
def main():
    F, O = (Path(sys.argv[sys.argv.index(a)+1]) for a in ('--cache', '--out')); D = {s[0]: json.load(open(F/f'{s[0]}.json', encoding='utf-8')) for s in e.S}; rows, bal, jing, emp, spill, over = [], [], [], [], [], {}
    for i, l, k in e.S:
        d = D[i]; m, t, b = d['river'], d['top'], d['balance_Mm3']; hi = peak(d); rows.append([i, l, k.get('peak', e.HISTORIC if 'natural' in k else e.PEAK), m['peak_in'], m['bankfull'], hi, round(63-hi, 2), 'ya' if max(hi, t['L1']) <= 63.005 else 'TIDAK', round(max(d['over63']['MW'], d['over63']['ME']), 1), t['L1'], t['T1'], t['T2'], t['T3'], m['highest'], m['levels'][e.Q[e.reach(4503)]], m['levels'][e.Q[e.reach(5560)]], m['spill_hours'], ' '.join(m['spill_reaches']) or '-', b['over_east_bank'], round(d['peak']*100), *[z[0] for z in d['zones'].values()], *[m['most'][q] for q in ('W17', 'W21', 'W24', 'W27')], round(max(q[-1] for q in m['rows']), 2), b['river_to_city'], f"{abs(d['error']):.0e}"]); bal.append([i, l, *b.values()])
        if k.get('mm', 200) and i not in ('H04',): q = o.outlet(d); jing.append([i, l, *q.values()])
        if 'opened' in k and 'stuck' not in k: at = lambda c: 'tidak pernah di atasnya' if max(q[c] for q in m['rows']) <= 62.1 else next((q[0] for q in m['rows'] if q[0] > 24 and q[c] <= 62.1), 'tidak tercapai'); emp.append([i, l, t['T1'], t['T2'], t['T3'], at(9), at(10), at(11), d['end']['T1'], d['end']['T2'], d['end']['T3'], m['most']['W24'], m['most']['W27'], round(max(q[-1] for q in m['rows']), 2)])
        if m['spill_hours']: twin = {'P14': 'P52', 'P59': 'P58', 'P13': 'P03', 'P94': 'P03', 'H02': 'H01'}.get(i, 'P02' if k.get('hours') == 6 else 'P01'); q = overflow(F, i, twin, m['spill_reaches']); over[i] = q; spill.append([i, l, m['spill_hours'], m['spill_from_hour'], ' '.join(m['spill_reaches']), m['highest'], b['over_east_bank'], *( (q['x'], f"{q['z'][0]}-{q['z'][1]}", q['area'], q['depth'], ', '.join(q['places']) or 'tidak ada') if q else ('-', '-', 0, 0, 'tidak ada'))])
    lv = [[q, *normal(q).values()] for q in (15, 75, 150, 250)]; hyd = [[h, *[round(e.wave(float(p), storm=24.)(h), 1) for p in (250, 150, 75)], round(e.wave(250., storm=6.)(h), 1), round(e.wave(250., storm=6., lag=0.)(h), 1), round(e.wave(e.HISTORIC, storm=24.)(h), 1), round(e.wave(e.HISTORIC, storm=24., cap=e.PEAK)(h), 1)] for h in range(0, 121, 3)]
    for f, hd, rw in (('RIVER_SCENARIOS.csv', ['id', 'scenario', 'natural_peak_m3s', 'peak_into_map_m3s', 'bank_full_m3s', 'moat_max', 'reserve_to_63', 'limit_63_kept', 'hours_above_63', 'lakes', 'south_meadow', 'east_meadow', 'west_meadow', 'river_highest', 'river_at_W17', 'river_at_W21', 'spill_hours', 'spill_reaches', 'over_east_bank_Mm3', 'deepest_ground_cm', 'wet_forbidden_city_pct', 'wet_imperial_city_pct', 'wet_inner_city_pct', 'wet_outer_city_pct', 'wet_expansion_pct', 'W17_m3s', 'W21_m3s', 'W24_m3s', 'W27_m3s', 'W28_m3s', 'river_to_city_Mm3', 'balance_error'], rows), ('WATER_BALANCE.csv', ['id', 'scenario', *(f'{q}_Mm3' for q in D['P01']['balance_Mm3'])], bal), ('JINGSHAN_OUTLET.csv', ['id', 'scenario', 'moat_max', 'hours_moat_above_outlet', 'foot_channel_max', 'spill_over_bank_m3', 'court_drain_max', 'court_pond_cm', 'hill_runoff_m3', 'court_runoff_m3'], jing), ('EMPTYING.csv', ['id', 'scenario', 'south_max', 'east_max', 'west_max', 'south_hour_62_1', 'east_hour_62_1', 'west_hour_62_1', 'south_end', 'east_end', 'west_end', 'W24_most_m3s', 'W27_most_m3s', 'W28_most_m3s'], emp), ('OVERFLOW.csv', ['id', 'scenario', 'hours', 'first_hour', 'reaches', 'river_highest', 'over_east_bank_Mm3', 'west_as_far_as_x', 'west_z', 'west_area_m2', 'west_deepest_cm', 'named_places_reached'], spill), ('RIVER_LEVELS.csv', ['flow_m3s', 'north_end', 'at_W27', 'at_W17', 'at_W21', 'at_W24'], lv), ('HYDROGRAPHS.csv', ['hour', 'peak_250_storm_24h', 'peak_150_storm_24h', 'peak_75_storm_24h', 'peak_250_storm_6h', 'peak_250_storm_6h_coinciding', 'natural_2200', 'natural_2200_let_into_map'], hyd)):
        with open(O/f, 'w', encoding='utf-8-sig', newline='') as p: q = csv.writer(p); q.writerow(hd); q.writerows(rw)
    waves(O); boundary(O, D); spill_map(O, over); results(O, D); print(*lv, *spill, *emp, sep='\n'); print(*[q for q in jing if q[3] > 0], sep='\n'); print(len(rows), 'baris; galat terbesar', max(float(q[-1]) for q in rows)); return D
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
