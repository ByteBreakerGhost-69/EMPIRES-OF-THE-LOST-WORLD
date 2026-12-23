#!/usr/bin/env python3
"""Storms on System C with the flood relief works (PROPOSED). Usage: scenarios.py --cache FOLDER (runs what is missing)"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import relief as r
R64 = dict(mm=200, river=64.)
S = [('K01', '200 mm, semua pintu tertutup, sungai Y 62', dict(mm=200, shut=True)), ('K02', '200 mm, semua pintu tertutup, pelimpah sungai gagal', dict(mm=200, shut=True, sills=False)), ('K03', '200 mm, semua pintu tertutup, padang tidak bisa dipakai', dict(mm=200, shut=True, field=False)), ('K04', '200 mm, sungai Y 64', R64), ('K05', '200 mm, sungai Y 63', dict(mm=200, river=63.)), ('K06', 'Terburuk yang masuk akal: sungai naik ke Y 64 lalu surut, mulut tersumbat 50%, got jalan setengah tersumbat', dict(mm=200, rise=(64., 18), choke=.5, drains=.5)), ('K07', '100 mm, semua pintu tertutup', dict(mm=100, shut=True)), ('K08', '100 mm, sungai Y 64', dict(mm=100, river=64.)),
 ('K09', '200 mm, sungai Y 64, jalur timur gagal', {**R64, 'east': False}), ('K10', '200 mm, sungai Y 64, jalur barat gagal', {**R64, 'west': False}), ('K11', '200 mm, sungai Y 64, kedua jalur gagal', {**R64, 'east': False, 'west': False}), ('K12', '200 mm, sungai Y 64, padang sudah berisi 1,5 blok air', {**R64, 'start_field': 61.5}), ('K13', '200 mm, sungai Y 64, limpasan 20% lebih besar', {**R64, 'share': 1.2}), ('K14', '200 mm dalam 6 jam, sungai Y 64', {**R64, 'hours': 6}), ('K15', '300 mm, semua pintu tertutup, sungai Y 62', dict(mm=300, shut=True)), ('K16', '300 mm, sungai Y 64', dict(mm=300, river=64.)),
 ('K17', '100 mm, sungai Y 64, satu katup macet terbuka', dict(mm=100, river=64., stuck=('W17',))), ('K18', '200 mm, pintu terbuka, sungai Y 62', dict(mm=200, river=62.)), ('K19', '200 mm, sungai Y 64, pasokan dihentikan dan tingkat bawah dikuras dulu', {**R64, 'feed': 0., 'prelower': .5}), ('K20', '50 mm, pintu terbuka, sungai Y 62', dict(mm=50, river=62.)), ('K21', '200 mm, sungai Y 64, langkah waktu setengah', {**R64, 'dt': 300}), ('K22', '200 mm, sungai Y 64, sel 100 blok', {**R64, 'dx': 100})]
def job(a):
    i, l, k, F = a; x = r.case(**k); np.savez_compressed(Path(F)/f'{i}.npz', htop=x['htop'], hours=x['hours']); json.dump(dict(id=i, label=l, inputs=k, **{a: b for a, b in x.items() if a not in ('htop', 'hours')}), open(Path(F)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
if __name__ == '__main__':
    F = sys.argv[sys.argv.index('--cache')+1]; Path(F).mkdir(exist_ok=True)
    with ProcessPoolExecutor(6) as P:
        for i in P.map(job, [(*s, F) for s in S if not (Path(F)/f'{s[0]}.json').exists()]): print(i, flush=True)
