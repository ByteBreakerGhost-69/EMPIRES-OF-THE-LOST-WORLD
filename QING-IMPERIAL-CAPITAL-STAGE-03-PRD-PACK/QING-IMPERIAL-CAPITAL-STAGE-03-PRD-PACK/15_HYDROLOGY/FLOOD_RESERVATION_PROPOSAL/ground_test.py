#!/usr/bin/env python3
"""How high may the reserved land lie? Concept D again with all ground outside the map raised step by step, with the diversion working and with the upstream diversion closed. Usage: ground_test.py --out FOLDER [--jobs N]"""
import csv, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'EXTREME_FLOOD_DIVERSION'))
import diversion as x, diversion_tables as tb
RUNS = [(c, u) for c in ('bekerja', 'hulu gagal') for u in (0., .5, 1., 1.5, 2.)]
def job(r): d = x.storm('D', up=r[1], closed=x.UP if r[0] != 'bekerja' else ()); a = tb.facts(d); return [r[0], r[1], tb.verdict(d), a['moat'], a['over'], a['river'], a['spill'], a['outer'], round(d['peak']*100), f"{abs(d['error']):.0e}"]
if __name__ == '__main__':
    P = Path(sys.argv[sys.argv.index('--out')+1]); n = int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    with ProcessPoolExecutor(n) as Z: rows = list(Z.map(job, RUNS))
    with open(P/'GROUND_SENSITIVITY.csv', 'w', encoding='utf-8-sig', newline='') as p: q = csv.writer(p); q.writerow(['diversion', 'ground_above_assumption', 'verdict', 'moat_max', 'hours_moat_above_63', 'river_max', 'hours_river_above_64', 'outer_level_max', 'deepest_city_cm', 'balance_error']); q.writerows(rows)
    print(*rows, sep='\n')
