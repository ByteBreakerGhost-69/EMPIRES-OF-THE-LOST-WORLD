#!/usr/bin/env python3
"""Systems C and D of the ADR-007 study (PROPOSED) under one identical list of storms. Runs what is missing in the cache folder; places no block and changes no project data.
Usage: scenarios.py --cache FOLDER [--part N/M]"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import flood_ground as f
A = dict(spill=True)                                                       # design state: emergency overflow works, supply runs, street drains work, river gates one-way
S = [('01', '100 mm, pintu terbuka, sungai Y 62', dict(mm=100, river=62.)), ('02', '200 mm, pintu terbuka, sungai Y 62', dict(mm=200, river=62.)), ('03', '100 mm, pintu terbuka, sungai Y 63', dict(mm=100, river=63.)), ('04', '200 mm, pintu terbuka, sungai Y 63', dict(mm=200, river=63.)), ('05', '100 mm, pintu terbuka, sungai Y 64', dict(mm=100, river=64.)), ('06', '200 mm, pintu terbuka, sungai Y 64', dict(mm=200, river=64.)),
 ('07', '100 mm, semua pintu sungai tertutup', dict(mm=100, shut=True)), ('08', '200 mm, semua pintu sungai tertutup', dict(mm=200, shut=True)), ('09', '100 mm, semua pintu tertutup, juga pintu di dalam kota', dict(mm=100, shut=True, inner=False)), ('10', '200 mm, semua pintu tertutup, juga pintu di dalam kota', dict(mm=200, shut=True, inner=False)), ('11', '100 mm, mulut sungai tersumbat 75%, sungai Y 62', dict(mm=100, river=62., choke=.25)), ('12', '200 mm, mulut sungai tersumbat 75%, sungai Y 62', dict(mm=200, river=62., choke=.25)),
 ('13', '100 mm, pintu sungai tertutup, pelimpah darurat gagal', dict(mm=100, shut=True, spill=False)), ('14', '200 mm, pintu sungai tertutup, pelimpah darurat gagal', dict(mm=200, shut=True, spill=False)), ('15', '200 mm dalam 6 jam, pintu terbuka, sungai Y 62', dict(mm=200, hours=6, river=62.)), ('16', '100 mm, sungai Y 64, satu pintu satu arah macet terbuka', dict(mm=100, river=64., stuck=('W17',))),
 ('17', '100 mm, pintu sungai tertutup, pasokan dihentikan, tingkat bawah dikuras dulu', dict(mm=100, shut=True, feed=0., prelower=.5)), ('18', '200 mm, pintu sungai tertutup, pasokan dihentikan, tingkat bawah dikuras dulu', dict(mm=200, shut=True, feed=0., prelower=.5)),
 ('19', 'Terburuk yang masuk akal: 200 mm, sungai naik ke Y 64 lalu surut, mulut sungai tersumbat 50%, pelimpah gagal, got jalan setengah tersumbat', dict(mm=200, rise=(64., 18), choke=.5, spill=False, drains=.5))]
SAME = [('20', '100 mm, banjir sungai yang sama: naik 2 blok lalu surut', dict(mm=100), 2.), ('21', '200 mm, banjir sungai yang sama: naik 2 blok lalu surut', dict(mm=200), 2.)]
ONLY_D = [('D1', '100 mm, pintu terbuka, sungai Y 61', dict(mm=100, river=61.)), ('D2', '200 mm, pintu terbuka, sungai Y 61', dict(mm=200, river=61.)), ('D3', '100 mm, pintu sungai tertutup, hilir peta tetap Y 62', dict(mm=100, shut=True, start=62.)), ('D4', '200 mm, pintu terbuka, hilir peta tetap Y 62', dict(mm=200, river=62., start=62.)), ('D5', '200 mm, pintu sungai tertutup, hilir peta tetap Y 62', dict(mm=200, shut=True, start=62.))]
CHECK = [('Q1', 'limpasan 20% lebih kecil', dict(mm=100, shut=True, share=.8, dx=100)), ('Q2', 'limpasan dasar', dict(mm=100, shut=True, dx=100)), ('Q3', 'limpasan 20% lebih besar', dict(mm=100, shut=True, share=1.2, dx=100)), ('Q4', 'langkah waktu setengah', dict(mm=100, shut=True, dx=100, dt=300))]
BASE = {'C': 62., 'D': 61.}
JOBS = [(c+s, l, s, {**A, **k}) for c, l, k in S+CHECK for s in 'CD']+[(c+s, l, s, {**A, **k, 'rise': (BASE[s]+up, 18)}) for c, l, k, up in SAME for s in 'CD']+[(c, l, 'D', {**A, **k}) for c, l, k in ONLY_D]
def job(a):
    i, l, s, k, F = a; r = f.run(s, **k); np.savez_compressed(Path(F)/f'{i}.npz', htop=r['htop'], hours=r['hours']); json.dump(dict(id=i, label=l, system=s, inputs={x: y for x, y in k.items()}, **{x: y for x, y in r.items() if x not in ('htop', 'hours')}), open(Path(F)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
if __name__ == '__main__':
    F = sys.argv[sys.argv.index('--cache')+1]; Path(F).mkdir(exist_ok=True); n, m = map(int, sys.argv[sys.argv.index('--part')+1].split('/')) if '--part' in sys.argv else (0, 1)
    with ProcessPoolExecutor(6) as P:
        for i in P.map(job, [(*j, F) for j in JOBS[n::m] if not (Path(F)/f'{j[0]}.json').exists()]): print(i, flush=True)
