#!/usr/bin/env python3
"""ADR-007 study (PROPOSED), System C revision 1. Builds on SYSTEM_C_RESERVE and SYSTEM_C_FINAL_REVIEW in memory only and leaves their results as they are.
1. X2 is an open joint of two arms, each 21 wide, without a gate; grooves for stop logs stay empty.  2. The river sills O1-O3 are left out.
3. The drains W24 and W27 follow checked routes, and W28 joins the two northern meadows, which are now two separate bodies of water.
All flows, storms and soils are ASSUMPTIONS, 1 block = 1 m; a run that balances is not proof of safety. Usage: revision.py --cache FOLDER [--jobs N] (runs what is missing)"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'SYSTEM_C_FINAL_REVIEW'))
import critical as c, routes
v, g, w, f, NEVER, SILLS = c.v, c.g, c.w, c.f, c.NEVER, c.SILLS; R, SIX, GATE = c.R, c.SIX, c.GATE
W24 = [(2380, 8100), (2380, 8310), (routes.mouth(8310), 8310)]; W27 = [(4440, 1000), (routes.mouth(1000), 1000)]; W28 = [(3060, 1000), (3320, 1000)]
SILL, BED28, WIDE28 = 62.02, 60., 9                                       # sill of both drains; W28 lies on the floor of the meadows, so no water stays behind in it
EAST, WEST = v.AFTER['north']; A = lambda b: float((b[1]-b[0])*(b[3]-b[2])); JOINT = dict(x2=42); NORTH = ('W26', 'I05', 'W26b', 'I05b'); WATCH = ('X2', 'W17', 'W21', 'W24', 'W27', 'W28', 'W19b', 'W22')
def build():
    """Splits the northern meadow in the network module of this process."""
    if 'T3' in g.NODES: return
    g.NODES.append('T3'); g.NR += 1; g.IX.update({k: i for i, k in enumerate(g.NODES)}); g.AREA = np.append(g.AREA, A(WEST)); g.LOSS = np.append(g.LOSS, 0.); g.NAME.update(T2='Padang utara, petak timur', T3='Padang utara, petak barat')
    for k, (_, lv, _) in g.SYS.items(): lv['T3'] = 60.
    ln = {'W24': w.length(W24), 'W27': w.length(W27)}; g.E[:] = [e[:3]+(ln[e[0]],)+e[4:] if e[0] in ln else e for e in g.E]+[('W26b', 'J10', 'T3', 40, 51, 0, 1, 1), ('I05b', 'JN', 'T3', 40, 21, 0, 1, 1), ('W28', 'T3', 'T2', w.length(W28), WIDE28, 0, 1, 0)]; g.EID[:] = [e[0] for e in g.E]; v.LINK.update(W26b=57, I05b=57, W28=BED28); g._P.clear(); old, use = g.Net.__init__, v.use
    def init(s, *a, **k):
        old(s, *a, **k)
        for i, e in enumerate(g.E):
            if e[0] in ('W26', 'W26b'): s.wid[i], s.crest[i] = 51, v.DESIGN['crest']
            if e[0] == 'I05b': s.crest[i] = v.I05['crest']
            if e[0] == 'W28': s.crest[i], s.oneway[i] = BED28, False
            if e[0] in ('W24', 'W27'): s.crest[i] = SILL
    def use2(d): use(d); g.AREA[g.IX['T2']], g.AREA[g.IX['T3']] = A(EAST), A(WEST); g.IX['T2b'] = g.IX['T3']; g._P.clear()
    g.Net.__init__ = init; v.use = use2; v.use(v.AFTER)
def storm(mm, hours=24, wet=None, off=(), opened=(), sills=False, joint=True, design=None, **k):
    """One storm on the revised design. joint = False: stop logs stand in both arms of X2. Records the flow through the watched links every step."""
    build(); real, log, lv = g.Net, [], g.SYS['C'][1]; pick = [g.EID.index(e) for e in WATCH]
    class Log(real):
        def step(s, h0, inflow, dt, river, deep=0):
            h = real.step(s, h0, inflow, dt, river, deep)
            if deep == 0: q = s.flow(h, river); log.append((dt, *[float(q[i]) for i in pick], float(q[s.b == g.NR].sum())))
            return h
    g.Net = Log; lv['T3'] = wet or 60.
    try: d = c.storm(mm, hours, wet=wet, off=tuple(off)+tuple(q for q in SILLS if not (sills is True or sills and q in sills))+(() if joint else ('X2',)), opened=opened, design={**JOINT, **(design or {})}, **k)
    finally: g.Net = real; lv['T3'] = 60.
    L = np.array(log); t = np.cumsum(L[:, 0])/3600; d['flows'] = {}
    for i, e in enumerate(WATCH, 1): q = L[:, i]; b = q < -.01; d['flows'][e] = dict(most=round(float(q.max()), 1), back=round(float(-q.min()), 1), back_hours=round(float((L[:, 0]*b).sum()/3600), 1), back_Mm3=round(float(-(q*L[:, 0]*b).sum())/1e6, 3), hourly=[round(float(q[j]), 2) for j in range(5, len(q), 6)])
    d['from_river_Mm3'] = round(float(-(np.minimum(L[:, -1], 0)*L[:, 0]).sum())/1e6, 3); d['t_end'] = round(float(t[-1]), 1); return d
DRY = dict(mm=0, hours=24, river=64.); FLAP = lambda **k: {**R, 'opened': tuple(k), 'stuck': {a: (b, NEVER) for a, b in k.items() if b}}
S = [('N01', '200 mm, sungai Y 64 (badai rancangan)', R, 'M02'), ('N02', '200 mm, semua pintu tertutup, sungai Y 62', dict(mm=200, shut=True), 'M01'), ('N03', '100 mm, semua pintu tertutup, sungai Y 62', dict(mm=100, shut=True), 'M05'), ('N04', '300 mm, sungai Y 64', {**R, 'mm': 300}, 'M08'), ('N05', '300 mm, semua pintu tertutup, sungai Y 62', dict(mm=300, shut=True), 'M07'), ('N06', '200 mm dalam 6 jam, sungai Y 64', SIX, 'M09'), ('N07', 'Badai kedua 200 mm, padang masih berisi sampai Y 62', {**R, 'wet': 62.}, 'F30'), ('N08', 'Badai kedua 100 mm, padang masih berisi sampai Y 62', {**R, 'mm': 100, 'wet': 62.}, 'F31'), ('N09', 'Limpasan 20% lebih besar', {**R, 'share': 1.2}, 'M10'), ('N10', '200 mm, pintu terbuka, sungai Y 62', dict(mm=200, river=62.), 'M22'), ('N11', '50 mm, pintu terbuka, sungai Y 62', dict(mm=50, river=62.), 'M23'), ('N12', '200 mm, pintu sungai terbuka, debit sungai 150 m3/detik', dict(mm=200, flow=150), 'R02'), ('N13', '200 mm dalam 6 jam, pintu sungai terbuka, debit sungai 150', dict(mm=200, hours=6, flow=150), 'R05'), ('N14', 'Sungai tetap Y 64 empat hari sesudah hujan', {**R, 'tail': 96}, 'F32'), ('N15', 'Terburuk yang masuk akal: sungai naik ke Y 64 lalu surut, mulut dan got setengah tersumbat', dict(mm=200, rise=(64., 18), choke=.5, drains=.5), 'M04'), ('N16', 'Badai kedua 200 mm, pintu tertutup, sungai Y 62, tanpa O1-O3', dict(mm=200, shut=True, wet=62.), ''), ('N17', 'Pembanding: badai kedua yang sama, dengan O1-O3', dict(mm=200, shut=True, wet=62., sills=True), ''), ('N18', 'Badai kedua 200 mm, hanya W21 masih terbuka, sungai Y 62, tanpa O1-O3', dict(mm=200, river=62., wet=62., off=('W17', 'D05', 'I1b', 'I03')), ''), ('N19', 'Badai kedua 200 mm, hanya satu dari lima bukaan W21 masih terbuka, tanpa O1-O3', dict(mm=200, river=62., wet=62., choke=.2, off=('W17', 'D05', 'I1b', 'I03')), ''), ('N33', 'Pembanding: badai kedua, pintu tertutup, sungai Y 62, hanya O2 dipertahankan', dict(mm=200, shut=True, wet=62., sills=('O2',)), ''), ('N34', 'Pembanding: satu klep O2 macet, hanya O2 dipertahankan', {**R, 'sills': ('O2',), 'stuck': {'O2': (10/61, NEVER)}}, ''), ('N35', 'Badai kedua 100 mm, pintu tertutup, sungai Y 62, tanpa O1-O3', dict(mm=100, shut=True, wet=62.), ''),
 ('N20', 'Sambungan X2 tersumbat tiga perempat', {**R, 'design': dict(x2=10)}, 'F03'), ('N21', 'Kedua lengan X2 tertutup penuh', {**R, 'joint': False}, 'F01'), ('N22', 'Lengan utara tertutup penuh: moat kota timur laut terputus', {**R, 'off': ('W19b',)}, 'F05'), ('N23', 'Lengan selatan tertutup penuh: kedua jalur selatan terputus', {**R, 'off': ('W22', 'W25')}, 'M13'), ('N24', 'Satu jalur selatan gagal', {**R, 'off': ('W22',)}, 'M11'), ('N25', 'Masukan petak timur gagal', {**R, 'off': ('W26', 'I05')}, 'M27'), ('N26', 'Masukan petak barat gagal', {**R, 'off': ('W26b', 'I05b')}, 'M27'), ('N27', 'Kedua petak utara gagal', {**R, 'off': NORTH}, 'M14'), ('N28', 'W28 tersumbat penuh', {**R, 'off': ('W28',)}, ''), ('N29', 'Semua kanal kasar oleh lumpur dan tanaman', {**R, 'rough': .035}, 'F07'), ('N30', 'Semua got jalan tersumbat', {**R, 'drains': 0.}, 'F08'),
 ('N40', 'Satu bukaan W17 macet, pintu cadangan 2 jam', {**R, 'stuck': GATE}, 'M19'), ('N41', 'Satu bukaan W17 macet, tanpa cadangan', {**R, 'stuck': {'W17': (.2, NEVER)}}, 'M20'), ('N42', 'W17 macet penuh, pintu cadangan 2 jam', {**R, 'stuck': {'W17': (1., 2.)}}, 'M21'), ('N43', 'Satu bukaan W21 macet, pintu cadangan 2 jam', {**R, 'stuck': {'W21': (.2, 2.)}}, ''), ('N44', 'Satu bukaan W21 macet, tanpa cadangan', {**R, 'stuck': {'W21': (.2, NEVER)}}, 'F27'), ('N45', 'Satu bukaan W21 macet tanpa cadangan, kedua lengan X2 ditutup balok', {**R, 'stuck': {'W21': (.2, NEVER)}, 'joint': False}, ''), ('N46', 'Tanpa hujan: satu bukaan W21 macet, sungai Y 64, X2 terbuka', {**DRY, 'stuck': {'W21': (.2, NEVER)}}, ''), ('N47', 'Tanpa hujan: satu bukaan W21 macet, sungai Y 64, X2 ditutup balok', {**DRY, 'stuck': {'W21': (.2, NEVER)}, 'joint': False}, ''), ('N48', 'Tanpa hujan, sungai Y 64, semua katup bekerja', DRY, ''), ('N49', 'Tanpa hujan: satu bukaan W21 macet, pintu cadangan 2 jam, X2 terbuka', {**DRY, 'stuck': {'W21': (.2, 2.)}}, ''),
 ('N50', 'W24 dan W27 dibiarkan terbuka, katupnya bekerja', FLAP(W24=0, W27=0), ''), ('N52', 'W27 terbuka, kedua katupnya macet', FLAP(W27=1.), 'F26'), ('N53', 'W24 terbuka, kedua katupnya macet', FLAP(W24=1.), 'F25'), ('N54', 'W24 dan W27 terbuka, sungai Y 62', dict(mm=200, river=62., opened=('W24', 'W27')), ''), ('N60', 'Langkah waktu setengah', {**R, 'dt': 300}, 'M25'), ('N61', 'Sel 100 blok', {**R, 'dx': 100}, 'M26')]
# one hung valve of two in series lets nothing through, so for W24 and W27 that case is N50
def job(a):
    i, l, k, _, F = a; d = storm(**k); np.savez_compressed(Path(F)/f'{i}.npz', htop=d['htop'], hours=d['hours']); json.dump(dict(id=i, label=l, inputs=k, **{a: b for a, b in d.items() if a not in ('htop', 'hours')}), open(Path(F)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
build()
if __name__ == '__main__':
    F = sys.argv[sys.argv.index('--cache')+1]; Path(F).mkdir(exist_ok=True); n = int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    with ProcessPoolExecutor(n) as P:
        for i in P.map(job, [(*s, F) for s in S if not (Path(F)/f'{s[0]}.json').exists()]): print(i, flush=True)
