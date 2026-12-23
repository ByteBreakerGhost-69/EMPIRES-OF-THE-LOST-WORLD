#!/usr/bin/env python3
"""Fits the control points in CONTROL_POINTS.csv: central-axis bearing, and similarity/affine transforms of two period maps.
Prints results. Writes MAP_GEOREFERENCE_RESIDUALS.csv only with --write. Needs numpy."""
import csv, math, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
ROWS = list(csv.DictReader((H / 'CONTROL_POINTS.csv').open(encoding='utf-8-sig', newline='')))
EN = lambda r: (float(r['east_m']), float(r['north_m']))
rms = lambda e: float(np.sqrt((e ** 2).sum(1).mean()))

def axis(rows):
    p = np.array([EN(r) for r in rows]); k, c = np.polyfit(p[:, 1], p[:, 0], 1)
    return -math.degrees(math.atan(k)), np.abs(p[:, 0] - k * p[:, 1] - c).max()

def affine(rows, m):
    X = np.array([[float(r[m + '_px_x']), float(r[m + '_px_y']), 1] for r in rows]); Y = np.array([EN(r) for r in rows])
    M = np.linalg.lstsq(X, Y, rcond=None)[0]; return M, X @ M - Y

def similarity(rows, m):
    a, b = [], []
    for r in rows:
        x, y = float(r[m + '_px_x']), float(r[m + '_px_y']); a += [[x, y, 1, 0], [-y, x, 0, 1]]; b += EN(r)
    a, b = np.array(a), np.array(b); q = np.linalg.lstsq(a, b, rcond=None)[0]
    return math.hypot(q[0], q[1]), math.degrees(math.atan2(q[1], q[0])), (a @ q - b).reshape(-1, 2)

def main():
    for name, key in (('palace axis', 'palace'), ('full central axis', 'axis')):
        s = [r for r in ROWS if key in r['axis_group'].split('+')]; d, w = axis(s); print(f'{name}: {len(s)} points, {d:.2f} deg west of north, largest offset {w:.1f} m')
    out = []
    for m in ('map_a', 'map_b'):
        s = [r for r in ROWS if r[m + '_px_x']]; sc, rot, e = similarity(s, m); M, f = affine(s, m); d = []
        for r in s:
            N, _ = affine([q for q in s if q is not r], m); d.append(np.array([float(r[m + '_px_x']), float(r[m + '_px_y']), 1]) @ N - EN(r))
        print(f'{m}: {len(s)} points; similarity RMS {rms(e):.0f} m ({sc:.3f} m/px, rotation {rot:.2f}); affine RMS {rms(f):.0f} m; leave-one-out {rms(np.array(d)):.0f} m')
        for r, a, b, l in zip(s, e, f, d): out.append([m, r['id'], r['name_zh'], *(round(float(v)) for v in (*a, *b)), round(float(np.linalg.norm(l)))])
        if m == 'map_a':
            T = lambda x, y: np.array([x, y, 1]) @ M; q = lambda a, b: float(np.linalg.norm(T(*a) - T(*b)))
            print(f'  Imperial City read from map_a: about {q((2206, 4000), (4870, 4000)):.0f} m east-west, {q((3900, 2077), (3900, 5414)):.0f} m north-south')
    if '--write' in sys.argv:
        with (H / 'MAP_GEOREFERENCE_RESIDUALS.csv').open('w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f); w.writerow(['map', 'control_point_id', 'name_zh', 'similarity_east_m', 'similarity_north_m', 'affine_east_m', 'affine_north_m', 'leave_one_out_m']); w.writerows(out)
if __name__ == '__main__': main()
