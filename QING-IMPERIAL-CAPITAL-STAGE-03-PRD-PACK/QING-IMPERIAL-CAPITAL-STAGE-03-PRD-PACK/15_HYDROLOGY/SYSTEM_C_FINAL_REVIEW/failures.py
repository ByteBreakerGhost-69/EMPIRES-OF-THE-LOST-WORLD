#!/usr/bin/env python3
"""ADR-007 final review (PROPOSED): failures that the earlier studies of System C left out. Uses the chosen design of SYSTEM_C_RESERVE without changing it.
All flows, soils and storms are ASSUMPTIONS, 1 block = 1 m; a run that balances is not proof of safety. Usage: failures.py --cache FOLDER (runs what is missing)"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'SYSTEM_C_RESERVE'))
import reserve as v
g, w, f = v.g, v.w, v.f; NEVER = 1e6; R = dict(mm=200, river=64.); SIX = {**R, 'hours': 6}; BAY1, BAY2 = 10/101, 10/61      # one 10-block flap of a river sill
def storm(mm, hours=24, river=None, rise=None, shut=False, off=(), opened=(), wet=None, design=None, rough=None, **k):
    """One storm on the chosen design. off = links that fail closed; opened = meadow outlets that stand open; design = changed sizes; rough = Manning value of every channel."""
    keep, real, lv, man = dict(v.DESIGN), g.Net, g.SYS['C'][1], g.MANN; closed = tuple(x for x in (v.RIVER if shut else ('W24', 'W27')) if x not in opened)+tuple(off); v.use({**keep, **(design or {})}); g.MANN = rough or man
    class N(real):
        def __init__(s, kk, rv=None, shut_=(), stuck=False, choke=1.): real.__init__(s, kk, rv, closed, stuck, choke)
    g.Net = N; lv['T1'] = lv['T2'] = wet or 60.
    try: return f.run('C', mm, hours, river=river, rise=rise, spill=True, **k)
    finally: g.Net = real; lv['T1'] = lv['T2'] = 60.; g.MANN = man; v.use(keep)
NORTH, SOUTH = ('W26', 'I05'), ('W22', 'W25')
S = [('F01', 'Pintu X2 tidak terbuka, sungai Y 64', {**R, 'off': ('X2',)}), ('F02', 'Pintu X2 tidak terbuka, semua pintu sungai tertutup, sungai Y 62', dict(mm=200, shut=True, off=('X2',))), ('F03', 'Pintu X2 hanya setengah terbuka', {**R, 'design': dict(x2=10)}), ('F04', 'Semua pintu di dalam kota tetap pada posisi normal', {**R, 'inner': False}), ('F05', 'Moat kota timur laut (W19b) tersumbat penuh', {**R, 'off': ('W19b',)}), ('F06', 'Moat kota utara dan timur menyempit menjadi setengah', {**R, 'design': dict(moat=10)}), ('F07', 'Semua kanal kasar oleh lumpur dan tanaman (0,035)', {**R, 'rough': .035}), ('F08', 'Semua got jalan tersumbat', {**R, 'drains': 0.}), ('F09', 'Masukan padang utara tersumbat setengah', {**R, 'design': dict(north_inlet=50)}),
 ('F10', 'Kedua petak utara dan kedua jalur selatan gagal', {**R, 'off': NORTH+SOUTH}), ('F11', 'Kedua petak utara dan satu jalur selatan gagal', {**R, 'off': NORTH+SOUTH[:1]}), ('F12', '300 mm, kedua petak utara gagal', {**R, 'mm': 300, 'off': NORTH}), ('F13', '300 mm, limpasan 20% lebih besar', {**R, 'mm': 300, 'share': 1.2}), ('F14', 'Limpasan 20% lebih besar dan satu jalur selatan gagal', {**R, 'share': 1.2, 'off': SOUTH[:1]}),
 ('F15', '200 mm dalam 6 jam, pintu terbuka, sungai Y 62', dict(mm=200, hours=6, river=62.)), ('F16', '200 mm dalam 6 jam, semua pintu sungai tertutup, sungai Y 62', dict(mm=200, hours=6, shut=True)), ('F17', '200 mm dalam 6 jam, sungai naik ke Y 64 lalu surut', dict(mm=200, hours=6, rise=(64., 18))), ('F18', '200 mm dalam 6 jam, satu jalur selatan gagal', {**SIX, 'off': SOUTH[:1]}), ('F19', '200 mm dalam 6 jam, kedua petak utara gagal', {**SIX, 'off': NORTH}), ('F20', '200 mm dalam 6 jam, pintu X2 tidak terbuka', {**SIX, 'off': ('X2',)}),
 ('F21', 'Satu klep pelimpah O1 selebar 10 macet terbuka, tanpa penutup kedua', {**R, 'stuck': {'O1': (BAY1, NEVER)}}), ('F22', 'Satu klep pelimpah O1 macet terbuka, ditutup setelah 2 jam', {**R, 'stuck': {'O1': (BAY1, 2.)}}), ('F23', 'Satu klep pelimpah O2 macet terbuka, tanpa penutup kedua', {**R, 'stuck': {'O2': (BAY2, NEVER)}}), ('F24', 'Satu klep pelimpah O3 macet terbuka, tanpa penutup kedua', {**R, 'stuck': {'O3': (BAY2, NEVER)}}), ('F25', 'Pintu pengosongan W24 tertinggal terbuka dan katupnya macet', {**R, 'opened': ('W24',), 'stuck': {'W24': (1., NEVER)}}), ('F26', 'Pintu pengosongan W27 tertinggal terbuka dan katupnya macet', {**R, 'opened': ('W27',), 'stuck': {'W27': (1., NEVER)}}), ('F27', 'Satu dari lima bukaan W21 macet, tanpa pintu cadangan', {**R, 'stuck': {'W21': (.2, NEVER)}}), ('F28', 'Satu dari lima bukaan W17 macet, pintu cadangan turun setelah 6 jam', {**R, 'stuck': {'W17': (.2, 6.)}}), ('F29', 'Katup W17 macet penuh, pintu cadangan turun setelah 1 jam', {**R, 'stuck': {'W17': (1., 1.)}}),
 ('F30', 'Badai kedua 200 mm, padang masih berisi sampai Y 62', {**R, 'wet': 62.}), ('F31', 'Badai kedua 100 mm, padang masih berisi sampai Y 62', {**R, 'mm': 100, 'wet': 62.}), ('F32', 'Sungai tetap Y 64 selama empat hari sesudah hujan', {**R, 'tail': 96}), ('F33', 'Sungai meluap ke Y 64,3, di atas tanah', {**R, 'river': 64.3}), ('F34', 'Semua keluaran reservoir dan pelimpah O4 macet, tanpa hujan tiga hari', dict(mm=0, hours=24, tail=48, river=62., off=('W02', 'I01', 'I02', 'O4'))), ('F35', '200 mm dalam 6 jam, sungai naik lalu surut, mulut dan got setengah tersumbat', dict(mm=200, hours=6, rise=(64., 18), choke=.5, drains=.5))]
T = [('U1', 'Pintu X2 dua bukaan, 42', dict(x2=42)), ('U2', 'X2 42, moat kota 31', dict(x2=42, moat=31)), ('U3', 'X2 42, moat kota 41', dict(x2=42, moat=41)), ('U4', 'X2 42, moat kota 31, jalur selatan 41', dict(x2=42, moat=31, east=41, west=41)), ('U5', 'X2 42, moat kota 41, jalur selatan 41, masukan selatan 101', dict(x2=42, moat=41, east=41, west=41, inlet=101))]
JOBS = S+[(i+a, f'{l}: {n}', {**b, 'design': d}) for i, l, d in T for a, n, b in (('a', 'badai rancangan', R), ('b', '200 mm dalam 6 jam', SIX))]
def job(a):
    i, l, k, F = a; x = storm(**k); np.savez_compressed(Path(F)/f'{i}.npz', htop=x['htop'], hours=x['hours']); json.dump(dict(id=i, label=l, inputs=k, **{a: b for a, b in x.items() if a not in ('htop', 'hours')}), open(Path(F)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
if __name__ == '__main__':
    F = sys.argv[sys.argv.index('--cache')+1]; Path(F).mkdir(exist_ok=True)
    with ProcessPoolExecutor(6) as P:
        for i in P.map(job, [(*j, F) for j in JOBS if not (Path(F)/f'{j[0]}.json').exists()]): print(i, flush=True)
