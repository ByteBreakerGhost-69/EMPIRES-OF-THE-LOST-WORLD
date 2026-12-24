#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): the Eastern River as part of the network of System C revision 1. The river is 18 reaches of 500 blocks with storage, a flood wave at its northern end,
friction that sets its bank-full flow, and banks at Y 64 on both sides: western water runs over the ground of the city model, eastern water leaves the map.
Owner's decision of 24 December 2026: 15 m3/s on normal days, 250 m3/s at the peak of the design storm, 150 and 75 as sensitivity. The test with the river at Y 64 stays in SYSTEM_C_REVISION_1.
The shape of the wave, the friction and all storms are ASSUMPTIONS, 1 block = 1 m. Usage: east_river.py --cache FOLDER [--jobs N] (runs what is missing)"""
import json, math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'SYSTEM_C_REVISION_1'))
import revision as r
c, g, w, v, f, NEVER = r.c, r.g, r.w, r.v, r.f, r.NEVER
NORMAL, PEAK, HISTORIC = 15., 250., 2200.                                  # m3/s; HISTORIC: largest flood measured at Tongzhou, 27 July 1939
WIDTH, BED, BANK, REACH, N = 31., 56., 64., 500., 18; Q = [f'Q{i+1:02d}' for i in range(N)]; ROUGH = {231: .040, 306: .030, 365: .025}      # bank-full flow in m3/s: Manning value that gives it
LAG, HOLD, FALL = 6., 2., 24.                                              # hours: river peak after the peak of the rain; length of the peak; time constant of the recession
MOUTHS = ('I1b', 'W27', 'W17', 'W21', 'D05', 'W24', 'I03'); reach = lambda z: min(N-1, max(0, int((z-500)/REACH)))
def build():
    if 'Q01' in g.NODES: return
    r.build(); g.NODES += Q; g.NR += N; g.IX.update({k: i for i, k in enumerate(g.NODES)}); g.IX['T2b'] = g.IX['T3']; g.AREA = np.append(g.AREA, [WIDTH*REACH]*N); g.LOSS = np.append(g.LOSS, [0.]*N); g.NAME.update({k: f'Sungai Timur, ruas {i+1}' for i, k in enumerate(Q)})
    for k, (_, lv, r0) in g.SYS.items(): lv.update({q: r0 for q in Q})
    g.E[:] = [e[:2]+(Q[reach(c.Z[e[0]])],)+e[3:] if e[2] == 'RIV' else e for e in g.E]+[(f'Y{i+1:02d}', Q[i], Q[i+1] if i < N-1 else 'RIV', REACH if i < N-1 else REACH/2, WIDTH, 0, 0, 0) for i in range(N)]+[(f'B{i+1:02d}', Q[i], 'RIV', 5, REACH, 0, 1, 1) for i in range(N)]; g.EID[:] = [e[0] for e in g.E]; v.LINK.update({e[0]: 56 for e in g.E if e[0][0] in 'YB' and len(e[0]) == 3}); g._P.clear(); old, land = g.Net.__init__, f.land
    def init(s, *a, **k):
        old(s, *a, **k)
        for i, e in enumerate(g.E):
            if e[0][0] == 'B' and len(e[0]) == 3: s.crest[i] = BANK
    def land2(dx=50): M = land(dx); m = M['node'] == g.NR; M['node'][m] = g.IX['Q01']+np.clip(((M['Z'][m]-500)/REACH).astype(int), 0, N-1); return M      # ground beside the river drains to its reach, and takes its water above the bank
    g.Net.__init__ = init; f.land = land2
def wave(peak=PEAK, base=NORMAL, storm=24., lag=LAG, hold=HOLD, fall=FALL, cap=None, constant=False):
    """Flow at the northern end against time in hours: a smooth rise that ends `lag` hours after the peak of the rain, a short peak, and an exponential recession. cap: the most that is let into the map."""
    top = storm/2+lag; rise = max(6., storm/2)
    def q(t):
        if constant: return peak
        x = 0. if t < top-rise else .5*(1-math.cos(math.pi*(t-top+rise)/rise)) if t < top else 1. if t < top+hold else math.exp(-(t-top-hold)/fall); y = base+(peak-base)*x; return y if cap is None else min(y, cap)
    return q
def storm(mm=200, hours=24, bankfull=306, south=62., tail=18, natural=None, dt=600, **k):
    """One storm with the flood wave. natural = peak of a larger natural flood of which only PEAK is let into the map; the rest is counted as water led round outside it. k: failures as in revision.storm, and the shape of the wave."""
    build(); shape = {a: k.pop(a) for a in ('peak', 'base', 'lag', 'hold', 'fall', 'constant') if a in k}; full = wave(storm=hours, **{**shape, **({'peak': natural} if natural else {})}); q_in = wave(storm=hours, **{**shape, **({'peak': natural, 'cap': PEAK} if natural else {})}); real, n = g.Net, ROUGH[bankfull]; ri = np.array([e[0][0] == 'Y' and len(e[0]) == 3 for e in g.E]); length = np.array([e[3] for e in g.E], float)[ri]; first, last = g.IX['Q01'], g.IX[Q[-1]]; ids = {e: g.EID.index(e) for e in MOUTHS}; east = np.array([e[0][0] == 'B' and len(e[0]) == 3 for e in g.E]); out = g.EID.index(f'Y{N:02d}'); L = dict(t=0., wave=0., natural=0., south=0., east=np.zeros(N), city=0., back={e: 0. for e in MOUTHS}, top=np.zeros(N), rows=[], most={e: 0. for e in MOUTHS}, spill_from=None, spill_hours=0.); mo = [g.IX[a] for a in ('MW', 'ME')]
    class R(real):
        def flow(s, h, river):
            q = real.flow(s, h, river); H = np.append(h, river); a, b = H[s.a][ri], H[s.b][ri]; d = np.maximum((a+b)/2-BED, .2); A = WIDTH*d; q = q.copy(); q[ri] = A*(A/(WIDTH+2*d))**(2/3)/n/np.sqrt(length)*(a-b)/np.sqrt(np.abs(a-b)+1e-6); return q
        def step(s, h0, inflow, dt_, river, deep=0):
            if deep == 0: inflow = inflow.copy(); qi = q_in(L['t']+dt_/7200); inflow[first] += qi
            h = real.step(s, h0, inflow, dt_, river, deep)
            if deep == 0:
                q = s.flow(h, river); L['wave'] += qi*dt_; L['natural'] += full(L['t']+dt_/7200)*dt_; L['south'] += float(q[out])*dt_; L['east'] += q[east]*dt_; L['t'] += dt_/3600; L['top'] = np.maximum(L['top'], h[first:last+1]); wet = bool((h[first:last+1] > BANK+1e-3).any()); L['spill_hours'] += wet*dt_/3600; L['spill_from'] = L['t'] if wet and L['spill_from'] is None else L['spill_from']
                for e, i in ids.items(): L['city'] += max(0., float(q[i]))*dt_; L['back'][e] += max(0., -float(q[i]))*dt_; L['most'][e] = max(L['most'][e], float(q[i]))
                L['rows'].append((round(L['t'], 3), round(qi, 1), round(float(q[out]), 1), round(float(q[east].sum()), 2), *[round(float(h[g.IX[a]]), 3) for a in ('Q01', Q[reach(4503)], Q[reach(5560)], Q[-1])], round(float(max(h[mo])), 3), *[round(float(h[g.IX[a]]), 3) for a in ('T1', 'T2', 'T3')], *[round(float(q[ids[e]]), 2) for e in ('W17', 'W21', 'W24', 'W27')], round(float(q[g.EID.index('W28')]), 2)))
            return h
    g.Net = R; start = float(sum(g.AREA[g.IX[a]]*62. for a in Q))
    try: d = r.storm(mm, hours, river=south, tail=tail, dt=dt, **k)
    finally: g.Net = real
    feed = sum(g.SOURCES.values())*(hours+tail)*3600; loss = float((g.AREA*g.LOSS).sum())*(hours+tail)*3600; inn = d['runoff']+d['pool_rain']+feed+L['wave']; gone = L['south']+float(L['east'].sum())+loss; keep = d['stored']+d['ground']; d['error'] = (inn-gone-keep)/inn
    d['river'] = dict(bankfull=bankfull, south=south, peak_in=round(max(a[1] for a in L['rows']), 1), highest=round(float(L['top'].max()), 2), levels=dict(zip(Q, L['top'].round(2).tolist())), most={e: round(q, 1) for e, q in L['most'].items()}, back_Mm3={e: round(q/1e6, 3) for e, q in L['back'].items()}, spill_hours=round(L['spill_hours'], 1), spill_from_hour=None if L['spill_from'] is None else round(L['spill_from'], 1), spill_reaches=[a for a, q in zip(Q, L['top']) if q > BANK+1e-3], rows=L['rows'][5::6])
    d['balance_Mm3'] = {a: round(b/1e6, 4) for a, b in dict(rain_run_off=d['runoff'], rain_on_water=d['pool_rain'], supply=feed, river_north=L['wave'], river_south=L['south'], over_east_bank=float(L['east'].sum()), evaporation=loss, kept_in_water=d['stored'], kept_on_ground=d['ground'], unbooked=inn-gone-keep, city_to_river=L['city'], river_to_city=sum(L['back'].values()), natural_flood=L['natural'], led_outside=L['natural']-L['wave']).items()}; return d
EASTBANK = tuple(f'B{i+1:02d}' for i in range(N)); SECOND = dict(wet=62.); OPEN = dict(opened=('W24', 'W27')); BAY = {'stuck': {'W21': (.2, 2.)}}; HUNG = {'stuck': {'W21': (.2, NEVER)}}; SIX = dict(hours=6)
S = [('P01', '200 mm dalam 24 jam', {}), ('P02', '200 mm dalam 6 jam', SIX), ('P03', 'Badai kedua 200 mm, padang berisi sampai Y 62', SECOND), ('P04', '300 mm dalam 24 jam', dict(mm=300)), ('P05', 'Badai kedua, 200 mm dalam 6 jam', {**SIX, **SECOND}),
 *[(f'P{a+i}', f'{l}, kapasitas palung {b}', {**k, 'bankfull': b}) for a, b in ((11, 231), (21, 365)) for i, (l, k) in enumerate((('200 mm dalam 24 jam', {}), ('200 mm dalam 6 jam', SIX), ('Badai kedua', SECOND)))], *[(f'P{a+i}', f'{l}, puncak {p}', {**k, 'peak': float(p)}) for a, p in ((31, 150), (41, 75)) for i, (l, k) in enumerate((('200 mm dalam 24 jam', {}), ('200 mm dalam 6 jam', SIX), ('Badai kedua', SECOND)))],
 ('P51', '24 jam, puncak sungai bersamaan dengan puncak hujan', dict(lag=0.)), ('P52', '6 jam, puncak sungai bersamaan dengan puncak hujan', {**SIX, 'lag': 0.}), ('P53', '24 jam, puncak sungai 12 jam sesudah hujan', dict(lag=12.)), ('P54', '24 jam, sungai surut dua kali lebih lambat', dict(fall=48.)), ('P55', '24 jam, hilir peta Y 63', dict(south=63.)), ('P56', '6 jam, hilir peta Y 63', {**SIX, 'south': 63.}), ('P57', '24 jam, kapasitas 231, hilir peta Y 63', dict(south=63., bankfull=231)),
 *[(f'P{a}', f'6 jam, puncak bersamaan, {l}', {**SIX, 'lag': 0., **k}) for a, l, k in ((14, 'kapasitas 231', dict(bankfull=231)), (24, 'kapasitas 365', dict(bankfull=365)), (34, 'puncak 150', dict(peak=150.)), (44, 'puncak 75', dict(peak=75.)), (58, 'badai kedua', SECOND), (59, 'kapasitas 231, badai kedua', {**SECOND, 'bankfull': 231}))],
 ('P60', 'Pembanding lama: 24 jam, debit tetap 250', dict(constant=True)), ('P61', 'Pembanding lama: 6 jam, debit tetap 250', {**SIX, 'constant': True}), ('P62', 'Pembanding lama: badai kedua, debit tetap 250', {**SECOND, 'constant': True}),
 ('P70', 'Satu bukaan W21 macet, pintu cadangan 2 jam', BAY), ('P71', 'Satu bukaan W21 macet, tanpa cadangan', HUNG), ('P72', 'Satu bukaan W17 macet, tanpa cadangan', {'stuck': {'W17': (.2, NEVER)}}), ('P73', 'Kedua lengan X2 tersumbat penuh', dict(joint=False)), ('P74', 'Lengan utara tersumbat penuh', dict(off=('W19b',))), ('P75', 'Kedua petak utara gagal', dict(off=r.NORTH)), ('P76', 'Satu jalur selatan gagal', dict(off=('W22',))), ('P77', 'Kelima mulut sungai tertutup', dict(shut=True)), ('P78', 'Kelima mulut sungai tertutup, badai kedua', {**SECOND, 'shut': True}), ('P79', 'W24 terbuka, kedua katupnya macet', {'opened': ('W24',), 'stuck': {'W24': (1., NEVER)}}), ('P80', 'W27 terbuka, kedua katupnya macet', {'opened': ('W27',), 'stuck': {'W27': (1., NEVER)}}), ('P81', '6 jam, satu bukaan W21 macet, tanpa cadangan', {**SIX, **HUNG}), ('P82', '6 jam, satu jalur selatan gagal', {**SIX, 'off': ('W22',)}), ('P83', 'Kapasitas 231, satu bukaan W21 macet, tanpa cadangan', {**HUNG, 'bankfull': 231}), ('P84', '6 jam, kelima mulut sungai tertutup', {**SIX, 'shut': True}), ('P85', '6 jam, puncak bersamaan, satu bukaan W21 macet tanpa cadangan', {**SIX, **HUNG, 'lag': 0.}), ('P86', '6 jam, puncak bersamaan, satu jalur selatan gagal', {**SIX, 'lag': 0., 'off': ('W22',)}), ('P87', '6 jam, puncak bersamaan, kedua petak utara gagal', {**SIX, 'lag': 0., 'off': r.NORTH}), ('P88', '6 jam, puncak bersamaan, lengan utara tersumbat', {**SIX, 'lag': 0., 'off': ('W19b',)}),
 ('P90', 'Pengosongan: 24 jam, lalu lima hari tanpa hujan', {**OPEN, 'tail': 120}), ('P91', 'Pengosongan, kapasitas palung 231', {**OPEN, 'tail': 120, 'bankfull': 231}), ('P92', 'Pengosongan sesudah badai kedua, tanpa W28', {**OPEN, **SECOND, 'tail': 120, 'off': ('W28',)}), ('P93', 'Pengosongan sesudah badai kedua', {**OPEN, **SECOND, 'tail': 120}), ('P94', 'Pengosongan sesudah badai kedua, kapasitas 231', {**OPEN, **SECOND, 'tail': 120, 'bankfull': 231}), ('P95', 'Pengosongan: kelima mulut sungai tertutup', {**OPEN, 'shut': True, 'tail': 120}),
 ('H01', 'Banjir alami 2.200, hanya 250 masuk peta', {**OPEN, 'natural': HISTORIC, 'tail': 96}), ('H02', 'Banjir alami 2.200, hanya 250 masuk peta, kapasitas 231', {**OPEN, 'natural': HISTORIC, 'tail': 96, 'bankfull': 231}), ('H03', 'Pengalihan di luar peta gagal: 2.200 masuk peta', dict(peak=HISTORIC)), ('H04', 'Pengalihan gagal, dan lahan di timur peta tidak bisa menampung air', dict(peak=HISTORIC, off=EASTBANK)), ('P16', 'Kapasitas 231, lahan di timur peta tidak bisa menampung air', dict(bankfull=231, off=EASTBANK)), ('P17', 'Kapasitas 231, hilir Y 63, lahan di timur tidak bisa menampung air', dict(bankfull=231, south=63., off=EASTBANK)), ('P98', '24 jam, langkah waktu sepertiga', dict(dt=200)), ('P99', '24 jam, sel 100 blok', dict(dx=100))]
def job(a):
    i, l, k, F = a; d = storm(**k); np.savez_compressed(Path(F)/f'{i}.npz', htop=d['htop'], hours=d['hours']); json.dump(dict(id=i, label=l, **{a: b for a, b in d.items() if a not in ('htop', 'hours', 'inputs')}, inputs={'mm': 200, 'hours': 24, **k}), open(Path(F)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
build()
if __name__ == '__main__':
    F = sys.argv[sys.argv.index('--cache')+1]; Path(F).mkdir(exist_ok=True); n = int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    with ProcessPoolExecutor(n) as P:
        for i in P.map(job, [(*s, F) for s in S if not (Path(F)/f'{s[0]}.json').exists()]): print(i, flush=True)
