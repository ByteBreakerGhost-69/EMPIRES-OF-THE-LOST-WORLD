#!/usr/bin/env python3
"""Storms and failures on System C with the enlarged reserve (PROPOSED). Usage: reserve_scenarios.py --cache FOLDER (runs what is missing)"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import reserve as v
R = dict(mm=200, river=64.)
S = [('M01', '200 mm, semua pintu tertutup, sungai Y 62', dict(mm=200, shut=True), 'K01'), ('M02', '200 mm, sungai Y 64', R, 'K04'), ('M03', '200 mm, sungai Y 63', dict(mm=200, river=63.), 'K05'), ('M04', 'Terburuk yang masuk akal: sungai naik ke Y 64 lalu surut, mulut tersumbat 50%, got jalan setengah tersumbat', dict(mm=200, rise=(64., 18), choke=.5, drains=.5), 'K06'), ('M05', '100 mm, semua pintu tertutup', dict(mm=100, shut=True), 'K07'), ('M06', '100 mm, sungai Y 64', dict(mm=100, river=64.), 'K08'),
 ('M07', '300 mm, semua pintu tertutup, sungai Y 62', dict(mm=300, shut=True), 'K15'), ('M08', '300 mm, sungai Y 64', dict(mm=300, river=64.), 'K16'), ('M09', '200 mm dalam 6 jam, sungai Y 64', {**R, 'hours': 6}, 'K14'), ('M10', '200 mm, sungai Y 64, limpasan 20% lebih besar', {**R, 'share': 1.2}, 'K13'), ('M11', '200 mm, sungai Y 64, jalur timur gagal', {**R, 'east': False}, 'K09'), ('M12', '200 mm, sungai Y 64, jalur barat gagal', {**R, 'west': False}, 'K10'), ('M13', '200 mm, sungai Y 64, kedua jalur selatan gagal', {**R, 'east': False, 'west': False}, 'K11'), ('M14', '200 mm, sungai Y 64, kedua petak utara gagal', {**R, 'north': False}, ''), ('M15', '200 mm, sungai Y 64, masukan padang selatan gagal', {**R, 'south': False}, ''),
 ('M16', '200 mm, semua pintu tertutup, pelimpah sungai gagal', dict(mm=200, shut=True, sills=False), 'K02'), ('M17', '200 mm, sungai Y 64, semua padang sudah berisi 1,5 blok air', {**R, 'wet': 61.5}, 'K12'), ('M18', '100 mm, sungai Y 64, katup W17 macet penuh tanpa pintu cadangan', dict(mm=100, river=64., stuck={'W17': (1., 1e6)}), 'K17'), ('M19', '200 mm, sungai Y 64, satu dari lima bukaan W17 macet, pintu cadangan turun setelah 2 jam', {**R, 'stuck': {'W17': (.2, 2.)}}, ''), ('M20', '200 mm, sungai Y 64, satu dari lima bukaan W17 macet tanpa pintu cadangan', {**R, 'stuck': {'W17': (.2, 1e6)}}, ''), ('M21', '200 mm, sungai Y 64, katup W17 macet penuh, pintu cadangan turun setelah 2 jam', {**R, 'stuck': {'W17': (1., 2.)}}, ''),
 ('M22', '200 mm, pintu terbuka, sungai Y 62', dict(mm=200, river=62.), 'K18'), ('M23', '50 mm, pintu terbuka, sungai Y 62', dict(mm=50, river=62.), 'K20'), ('M24', '300 mm, sungai Y 64, satu jalur selatan gagal', dict(mm=300, river=64., east=False), ''), ('M27', '200 mm, sungai Y 64, satu petak utara gagal', {**R, 'petak': 0}, ''), ('M28', 'Tanpa hujan tiga hari, semua keluaran reservoir macet', dict(mm=0, hours=24, tail=48, river=62., jam=('W02', 'I01', 'I02')), ''), ('M25', '200 mm, sungai Y 64, langkah waktu setengah', {**R, 'dt': 300}, 'K21'), ('M26', '200 mm, sungai Y 64, sel 100 blok', {**R, 'dx': 100}, 'K22')]
def job(a):
    i, l, k, F = a; x = v.case(**k); np.savez_compressed(Path(F)/f'{i}.npz', htop=x['htop'], hours=x['hours']); json.dump(dict(id=i, label=l, inputs=k, **{a: b for a, b in x.items() if a not in ('htop', 'hours')}), open(Path(F)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
if __name__ == '__main__':
    F = sys.argv[sys.argv.index('--cache')+1]; Path(F).mkdir(exist_ok=True)
    with ProcessPoolExecutor(6) as P:
        for i in P.map(job, [(i, l, k, F) for i, l, k, _ in S if not (Path(F)/f'{i}.json').exists()]): print(i, flush=True)
