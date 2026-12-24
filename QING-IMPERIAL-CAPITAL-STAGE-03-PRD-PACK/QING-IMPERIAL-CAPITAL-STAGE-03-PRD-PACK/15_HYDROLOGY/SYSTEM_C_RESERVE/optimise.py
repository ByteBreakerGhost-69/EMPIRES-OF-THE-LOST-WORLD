#!/usr/bin/env python3
"""Search for the cheapest reserve (PROPOSED): each design is run through the same storms on a 100-block grid. Usage: optimise.py --out FOLDER"""
import csv, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import reserve as v
R = dict(mm=200, river=64.); SC = {'200 mm': R, 'limpasan +20%': {**R, 'share': 1.2}, 'satu jalur gagal': {**R, 'east': False}, 'petak utara gagal': {**R, 'north': False}, 'jalur selatan gagal': {**R, 'east': False, 'west': False}, '300 mm': dict(mm=300, river=64.), '200 mm / 6 jam': {**R, 'hours': 6}}
B, A = v.BEFORE, v.AFTER; S = lambda z: (1250, 2400, 7420, z); N1 = ((3320, 4440, 715, 1325),); N2 = A['north']; D = lambda n, base=A, **k: {**base, 'name': n, **k}
DESIGNS = [B, D('Padang selatan +300', B, south=S(9000)), D('Padang selatan +600', B, south=S(9300)), D('Jalur dilebarkan ke 61', B, east=61, west=61), D('Satu petak utara, selatan tetap', B, north=N1, north_inlet=61), D('Satu petak utara, selatan kecil', B, north=N1, north_inlet=61, south=S(8100)), D('Dua petak utara, selatan 380', south=S(7800)), D('Dua petak utara, selatan 530', south=S(7950)), D('Dua petak utara, selatan 680 (dipilih)'), D('Dua petak utara, selatan 830', south=S(8250)), D('Pilihan dengan jalur 31', east=31, west=31), D('Pilihan dengan moat kota 31', moat=31, x2=31)]
def one(a): d, s = a; v.use(d); x = v.case(**SC[s], dx=100); t = x['top']; return max(t['MW'], t['ME']), t['T1'], abs(x['error']), x['worst']
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); J = [(d, s) for d in DESIGNS for s in SC]; n = len(SC); rows = []
    with ProcessPoolExecutor(7) as P: out = list(P.map(one, J))
    for i, d in enumerate(DESIGNS): o = out[i*n:(i+1)*n]; dig = sum(v.digging(d).values()); rows.append([d['name'], dig, *[x[0] for x in o], round(63-o[0][0], 2), o[0][1], f'{max(x[2] for x in o):.0e}', f'{max(x[3] for x in o):.0e}']); print(*rows[-1], sep=' | ')
    with open(Path(sys.argv[sys.argv.index('--out')+1])/'SEARCH_RESULTS.csv', 'w', encoding='utf-8-sig', newline='') as f: c = csv.writer(f); c.writerow(['design', 'digging_blocks', *[f'moat: {k}' for k in SC], 'reserve_200mm', 'south_meadow_200mm', 'balance_error', 'worst_step_m3s']); c.writerows(rows)
