#!/usr/bin/env python3
"""ADR-007 final review (PROPOSED): the critical findings. A river with a limited capacity, gates that fail during the storm, passive forms of gate X2,
a second way to the meadows (X3), the city without the river sills O1-O3, and several failures at once. X3 and the passive X2 are only TESTED here; neither belongs to the design.
All flows and storms are ASSUMPTIONS, 1 block = 1 m. Usage: critical.py --cache FOLDER (runs what is missing)"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import failures as x
v, g, w, f, NEVER = x.v, x.g, x.w, x.f, x.NEVER; R, SIX, SILLS = x.R, x.SIX, ('O1', 'O2', 'O3')
X3 = dict(line=[(1910, 4503), (1910, 5560)], width=21, crest=62.2)         # tested only: Outer Golden Water to the southern city moat, a fixed sill
Z = {'I1b': 700, 'W27': 1000, 'W17': 4503, 'O1': 4503, 'W21': 5560, 'O2': 5560, 'D05': 7620, 'O3': 7620, 'W24': 8310, 'I03': 9400}; STEP = 50; NS = 180      # river from local Z 9500 up to Z 500
if 'X3' not in g.EID: g.E.append(('X3', 'J2', 'J5', 1057, 21, 0, 1, 1)); g.EID[:] = [e[0] for e in g.E]; v.LINK['X3'] = 57; g._P.clear()
def profile(q, south=62., bed=56., bank=64., n=.03, width=31):
    """Level at every station from south to north for the inflows q (m3/s) at the stations. Water above the banks spills over both sides (broad weir). Returns levels and spill per station."""
    spill, y = np.zeros(NS), np.full(NS, south); Q0 = np.cumsum(q[::-1])[::-1]
    for it in range(60):
        Q = np.maximum(0, Q0-np.cumsum(spill[::-1])[::-1]); h = south
        for i in range(NS): d = h-bed; A = width*d; h += (Q[i]*n/(A*(A/(width+2*d))**(2/3)))**2*STEP; y[i] = h
        new = 1.7*2*STEP*np.maximum(0, y-bank)**1.5; new = np.minimum(new, Q); s2 = spill+.15*(new-spill)
        if np.abs(s2-spill).max() < .02: break
        spill = s2
    return y.copy(), spill
station = lambda z: min(NS-1, max(0, int((9500-z)/STEP)))
def storm(mm, hours=24, key='C', flow=None, south=None, timed=None, x3=False, off=(), base=False, **k):
    """flow = water of the river itself at the northern end in m3/s; the river level then follows from its own profile. timed = {gate: (hour it closes, hour it opens)}. base = network of the C and D comparison, without the flood works."""
    real = g.Net; log = dict(top=0., spill=np.zeros(NS), surge=0., peak=0., when=0., mouths={}, series=[]); S0 = 62. if key == 'C' else 61.; south = S0 if south is None else south; bed = 56. if key == 'C' else 55.; M = f.land(k.get('dx', 50)); near = float((np.array(f.RUN)[M['zone']]*((M['node'] == g.NR) & (M['water'] < 0) & ~M['river'])).sum())*M['dx']**2; rain = f.storm(mm, hours); mouth = {e: station(z) for e, z in Z.items()}
    class N(real):
        def __init__(s, *a, **b):
            real.__init__(s, *a, **b); s.rise = np.zeros(len(g.E)); s.next_rise = s.rise.copy(); s.next_hour = 0.; s.mask = np.array([(timed or {}).get(e[0], (NEVER, NEVER)) for e in g.E], float); s.hour = 0.; i = g.EID.index('X3'); s.crest[i] = X3['crest']; s.wid[i] = X3['width']; s.open[i] = float(x3); s.oneway[i] = True; j = g.EID.index('X2')
            if v.DESIGN.get('x2sill'): s.crest[j] = v.DESIGN['x2sill']; s.fix[j] = True
            if base: s.open = np.array([o*(e[0] not in v.DRY or e[0] == 'W22') for o, e in zip(s.open, g.E)])
        def raw(s, A, B):
            a, b = s.a, s.b; big = np.concatenate([A, B]); s.a, s.b = np.arange(len(g.E)), np.arange(len(g.E))+len(g.E)
            try: return real.flow(s, big[:-1], big[-1])*~((s.hour >= s.mask[:, 0]) & (s.hour < s.mask[:, 1]))
            finally: s.a, s.b = a, b
        def flow(s, h, river): H = np.append(h, river); return s.raw(H[s.a], H[s.b]+s.rise)
        def _edge(s, H, side, e): A, B = H[s.a].copy(), H[s.b]+s.rise; (A if side == 0 else B).__iadd__(e); return s.raw(A, B)
        def step(s, h0, inflow, dt, river, deep=0):
            if deep == 0: s.rise = s.next_rise.copy(); s.hour = s.next_hour                      # river level and gates stand still until the flows of this step are booked
            h = real.step(s, h0, inflow, dt, river, deep)
            if deep == 0:
                s.next_hour = s.hour+dt/3600
                if flow is not None and s.flood:
                    q = s.flow(h, river); lat = np.full(NS, rain(s.hour*3600)*near/NS); lat[NS-1] += flow
                    for i, e in enumerate(g.E):
                        if e[0] in mouth: lat[mouth[e[0]]] += max(0, q[i])
                    y, sp = profile(lat, south, bed); tot = lat.sum()
                    if s.hour > 2: log['spill'] += sp*dt
                    else: log['surge'] += float(sp.sum())*dt                       # short wave when every gate opens at once; log['series'].append((round(s.next_hour, 2), round(float(tot)), round(float(y[mouth['W17']]), 3), round(float(y.max()), 3)))
                    if tot > log['peak'] and s.hour > 2: log['peak'], log['when'], log['mouths'] = float(tot), s.hour, {e: round(float(y[m]), 2) for e, m in mouth.items()}
                    log['top'] = max(log['top'], float(y.max())) if s.hour > 2 else log['top']
                    for i, e in enumerate(g.E):
                        if e[0] in mouth: s.next_rise[i] = s.rise[i]+.3*(y[mouth[e[0]]]-river-s.rise[i])
            return h
    g.Net = N
    try:
        if base: lv = g.SYS[key][1]; lv['T1'] = lv['T2'] = 60.; d = f.run(key, mm, hours, spill=True, **k)
        else: d = x.storm(mm, hours, off=off, **k)
    finally: g.Net = real
    if flow is not None: sp = log['spill']; hit = [int(9500-i*STEP) for i in range(NS) if sp[i] > 100]; d['river_model'] = dict(own_flow=flow, highest=round(log['top'], 2), peak_flow=round(log['peak']), hour=round(log['when'], 1), mouths=log['mouths'], spill_Mm3=round(float(sp.sum())/1e6, 3), opening_surge_Mm3=round(log['surge']/1e6, 3), spill_from=max(hit) if hit else None, spill_to=min(hit) if hit else None, worst_z=int(9500-int(sp.argmax())*STEP) if hit else None, series=log['series'][::6])
    return d
GATE = {'W17': (.2, 2.)}; REV = dict(x2=42)                                # tested package: X2 an open joint of two 21-block openings without a gate, no river sills O1-O3
PACK = [('V01', 'badai rancangan', R), ('V02', '200 mm, semua pintu tertutup, sungai Y 62', dict(mm=200, shut=True)), ('V03', '300 mm, sungai Y 64', {**R, 'mm': 300}), ('V04', '200 mm dalam 6 jam, sungai Y 64', SIX), ('V05', 'tiga perempat sambungan X2 tersumbat', {**R, 'design': dict(x2=10)}), ('V06', 'satu jalur selatan gagal', {**R, 'off': ('W22',)}), ('V07', 'kedua petak utara gagal', {**R, 'off': x.NORTH}), ('V08', 'satu bukaan W17 macet, pintu cadangan 2 jam', {**R, 'stuck': GATE}), ('V09', 'W17 macet penuh, pintu cadangan 2 jam', {**R, 'stuck': {'W17': (1., 2.)}}), ('V10', 'badai kedua, padang masih berisi sampai Y 62', {**R, 'wet': 62.}), ('V11', 'limpasan 20% lebih besar', {**R, 'share': 1.2}), ('V12', '300 mm, pintu tertutup, sungai Y 62', dict(mm=300, shut=True)), ('V13', 'sungai nyata, 200 mm dalam 6 jam, debit sendiri 150', dict(mm=200, hours=6, flow=150))]
S = [('G01', 'X2 terbuka, lalu menutup sendiri pada jam ke-12', {**R, 'timed': {'X2': (12, NEVER)}}), ('G02', 'X2 baru terbuka pada jam ke-12', {**R, 'timed': {'X2': (0, 12)}}), ('G03', 'X2 tidak terbuka, 100 mm', {**R, 'mm': 100, 'off': ('X2',)}), ('G04', 'X2 tidak terbuka, pintu sungai terbuka, sungai Y 62', dict(mm=200, river=62., off=('X2',))), ('G05', 'X2 tidak terbuka dan satu petak utara gagal', {**R, 'off': ('X2',), 'design': dict(north=(v.AFTER['north'][0],), north_inlet=51)}),
 ('G06', 'Uji: X2 pasif, ambang tetap Y 62,2 selebar 42', {**R, 'design': dict(x2=42, x2sill=62.2)}), ('G07', 'Uji: X2 pasif, satu dari dua bukaan tersumbat', {**R, 'design': dict(x2=21, x2sill=62.2)}), ('G08', 'Uji: X2 pasif, 200 mm dalam 6 jam', {**SIX, 'design': dict(x2=42, x2sill=62.2)}), ('G09', 'Uji: jalur kedua X3 bekerja saat X2 gagal', {**R, 'off': ('X2',), 'x3': True}), ('G10', 'Uji: jalur kedua X3 saat X2 gagal, 200 mm dalam 6 jam', {**SIX, 'off': ('X2',), 'x3': True}), ('G11', 'Uji: X2 pasif dan X3 bersama', {**R, 'x3': True, 'design': dict(x2=42, x2sill=62.2)}), ('G12', 'Uji: X2 pasif dan X3 bersama, 200 mm dalam 6 jam', {**SIX, 'x3': True, 'design': dict(x2=42, x2sill=62.2)}), ('G13', 'Uji: X2 pasif, X3, dan moat kota 41, 200 mm dalam 6 jam', {**SIX, 'x3': True, 'design': dict(x2=42, x2sill=62.2, moat=41)}),
 ('G14', 'Uji: tanpa pelimpah O1-O3, 200 mm, pintu tertutup, sungai Y 62', dict(mm=200, shut=True, off=SILLS)), ('G15', 'Uji: tanpa pelimpah O1-O3, 300 mm, pintu tertutup, sungai Y 62', dict(mm=300, shut=True, off=SILLS)), ('G16', 'Uji: tanpa pelimpah O1-O3, 200 mm dalam 6 jam, pintu tertutup, sungai Y 62', dict(mm=200, hours=6, shut=True, off=SILLS)), ('G17', 'Klep ketiga pelimpah bocor 1%', {**R, 'stuck': {k: (.01, NEVER) for k in SILLS}}), ('G18', 'Klep ketiga pelimpah bocor 5%', {**R, 'stuck': {k: (.05, NEVER) for k in SILLS}}),
 ('G19', 'W17 macet penuh, cadangan 2 jam, dan X2 tidak terbuka', {**R, 'stuck': {'W17': (1., 2.)}, 'off': ('X2',)}), ('G20', 'Satu bukaan W17 macet, cadangan 2 jam, dan kedua petak utara gagal', {**R, 'stuck': GATE, 'off': x.NORTH}), ('G21', 'Satu bukaan W17 dan satu bukaan W21 macet, cadangan 2 jam', {**R, 'stuck': {'W17': (.2, 2.), 'W21': (.2, 2.)}}), ('G22', 'Satu bukaan W17 macet, cadangannya hanya menutup setengah', {**R, 'stuck': {'W17': (.1, NEVER)}}), ('G23', 'Satu bukaan W17 macet, cadangan 2 jam, 200 mm dalam 6 jam', {**SIX, 'stuck': GATE}), ('G24', 'Satu bukaan W17 dan satu klep O1 macet, ditutup setelah 2 jam', {**R, 'stuck': {'W17': (.2, 2.), 'O1': (x.BAY1, 2.)}}), ('G25', 'Satu bukaan W17 macet, cadangan 2 jam, dan X2 tidak terbuka', {**R, 'stuck': GATE, 'off': ('X2',)}),
 ('G26', '100 mm dalam 6 jam, sungai Y 64', {**SIX, 'mm': 100}), ('G27', '150 mm dalam 6 jam, sungai Y 64', {**SIX, 'mm': 150}),
 ('R01', 'Sungai nyata: 200 mm, debit sungai sendiri 30', dict(mm=200, flow=30)), ('R02', 'Sungai nyata: 200 mm, debit sungai sendiri 150', dict(mm=200, flow=150)), ('R03', 'Sungai nyata: 200 mm, debit sungai sendiri 300', dict(mm=200, flow=300)), ('R04', 'Sungai nyata: 200 mm dalam 6 jam, debit sendiri 30', dict(mm=200, hours=6, flow=30)), ('R05', 'Sungai nyata: 200 mm dalam 6 jam, debit sendiri 150', dict(mm=200, hours=6, flow=150)), ('R06', 'Sungai nyata: 200 mm dalam 6 jam, debit sendiri 300', dict(mm=200, hours=6, flow=300)), ('R07', 'Sungai nyata: 300 mm, debit sungai sendiri 150', dict(mm=300, flow=150)), ('R08', 'Sungai nyata: 200 mm, debit sendiri 150, hilir peta Y 63', dict(mm=200, flow=150, south=63.)), ('R09', 'Sungai nyata melewati kapasitas: 200 mm, debit sendiri 450', dict(mm=200, flow=450)), ('R10', 'Sungai nyata melewati kapasitas: 200 mm dalam 6 jam, debit sendiri 450', dict(mm=200, hours=6, flow=450)),
 *[(i, 'Usulan revisi: '+n, {**k, 'off': SILLS+tuple(k.get('off', ())), 'design': {**REV, **k.get('design', {})}}) for i, n, k in PACK],
 *[(f'{a}{s}', f'Sistem {s} tanpa padang: {n}', dict(key=s, base=True, **k)) for a, n, k in (('B1', '200 mm, debit sungai sendiri 30', dict(mm=200, flow=30)), ('B2', '200 mm, debit sungai sendiri 150', dict(mm=200, flow=150)), ('B3', '200 mm dalam 6 jam, debit sungai sendiri 150', dict(mm=200, hours=6, flow=150))) for s in 'CD']]
def job(a):
    i, l, k, F = a; d = storm(**k); np.savez_compressed(Path(F)/f'{i}.npz', htop=d['htop'], hours=d['hours']); json.dump(dict(id=i, label=l, inputs=k, **{a: b for a, b in d.items() if a not in ('htop', 'hours')}), open(Path(F)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
if __name__ == '__main__':
    F = sys.argv[sys.argv.index('--cache')+1]; Path(F).mkdir(exist_ok=True)
    with ProcessPoolExecutor(6) as P:
        for i in P.map(job, [(*j, F) for j in S if not (Path(F)/f'{j[0]}.json').exists()]): print(i, flush=True)
