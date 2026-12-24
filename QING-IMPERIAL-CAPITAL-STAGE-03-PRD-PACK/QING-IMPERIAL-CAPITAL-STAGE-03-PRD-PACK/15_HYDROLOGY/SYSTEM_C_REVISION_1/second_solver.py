#!/usr/bin/env python3
"""System C revision 1 (PROPOSED): the main cases again with the independent solver of SYSTEM_C_FINAL_REVIEW (its own flow formulas, steps of two seconds). Usage: second_solver.py [--out FOLDER]"""
import csv, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import revision as r
import independent as ind
first = ind.data
def data():
    h, A, run, L = first(); [l.update(width=42.) for l in L if l['id'] == 'X2']; return h, A, run, [l for l in L if l['id'] not in r.SILLS]
CASES = [('N01', {}), ('N06', dict(hours=6)), ('N40', dict(stuck={'W17': .2}, backup=2.)), ('N42', dict(stuck={'W17': 1.}, backup=2.)), ('N44', dict(stuck={'W21': .2}))]
def job(a): ind.data = data; return a[0], ind.solve(**a[1])
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); name = {s[0]: s[1] for s in r.S}
    with ProcessPoolExecutor(3) as P: res = list(P.map(job, CASES))
    [print(i, name[i], x) for i, x in res]
    if '--out' in sys.argv:
        with open(Path(sys.argv[sys.argv.index('--out')+1])/'SECOND_SOLVER.csv', 'w', encoding='utf-8-sig', newline='') as o: c = csv.writer(o); c.writerow(['id', 'scenario', 'moat_max', 'east_meadow', 'south_meadow', 'from_river_Mm3', 'hours_moat_above_63', 'balance_error']); c.writerows([i, name[i], x['moat'], x['north'], x['south'], x['from_river'], x['hours'], f"{abs(x['error']):.0e}"] for i, x in res)
