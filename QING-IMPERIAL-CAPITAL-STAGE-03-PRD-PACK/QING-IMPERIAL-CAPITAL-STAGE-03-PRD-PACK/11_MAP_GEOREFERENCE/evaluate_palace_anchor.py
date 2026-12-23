#!/usr/bin/env python3
"""Compares candidate anchors for the 1,200 x 1,550 Forbidden City against map proportions and legacy sites.
Read-only: prints a table, never writes canonical data. Usage: evaluate_palace_anchor.py [--theta 2.5]"""
import csv, json, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parents[2]
THETA = float(sys.argv[sys.argv.index('--theta') + 1]) if '--theta' in sys.argv else 2.5
C, S = math.cos(math.radians(THETA)), math.sin(math.radians(THETA)); W, L, MOAT = 1200, 1550, 85
OX, OZ = 21500, -5000                                             # proposed local-to-world translation
INNER = dict(x0=600, x1=4400, z0=1750, z1=4700)                   # proposed Inner City zone
CP = {r['name_zh']: (float(r['east_m']), float(r['north_m'])) for r in csv.DictReader((H / 'CONTROL_POINTS.csv').open(encoding='utf-8-sig'))}
POS = [r for r in csv.DictReader((H / 'PALACE_MODERN_POSITIONS.csv').open(encoding='utf-8-sig')) if r['u_fraction_from_west']]

def place(a, u, v): return a[0] + (u - W/2)*C + (v - L/2)*S, a[1] - (u - W/2)*S + (v - L/2)*C
def ring(a, o=0): return [place(a, *p) for p in ((-o, -o), (W+o, -o), (W+o, L+o), (-o, L+o))]
def box(p): x, z = zip(*p); return min(x), max(x), min(z), max(z)
def clip(poly, b):
    for ax, lim, sg in ((0, b[0], 1), (0, b[1], -1), (1, b[2], 1), (1, b[3], -1)):
        out = []
        for p, q in zip(poly, poly[-1:] + poly[:-1]):
            i, j = (p[ax]-lim)*sg >= 0, (q[ax]-lim)*sg >= 0
            if i != j: k = (lim-q[ax])/(p[ax]-q[ax]); out.append((q[0]+k*(p[0]-q[0]), q[1]+k*(p[1]-q[1])))
            if i: out.append(p)
        poly = out
        if not poly: return 0.0
    return abs(sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(poly, poly[1:]+poly[:1])))/2
def legacy():
    d = {}
    for s in json.loads((ROOT/'blueprints/json/structure_registry.json').read_text(encoding='utf-8'))['structures']:
        if s['id'] in ('qing:vault/imperial_treasure_vault', 'qing:museum/great_imperial_history_hall'): d[s['id'].split('/')[-1]] = s['bounding_box_world']
    for s in json.loads((ROOT/'SITE_PLACEMENT_MASTER.json').read_text(encoding='utf-8'))['fixed_placements']:
        if s['region'] == 'qing': d['district_'+s['placement_id'].split('/')[-1]] = s['bounds']
    return {k: (b['x_min']-OX, b['x_max_exclusive']-OX, b['z_min']-OZ, b['z_max_exclusive']-OZ) for k, b in d.items()}

# Real free space between palace walls and Inner City walls (metres); three of the four use gate proxies of about 150 m.
real = dict(N=CP['德胜门'][1]-470.5, S=-491.5-CP['正阳门'][1], W=-376-CP['西直门'][0], E=CP['东直门'][0]-374.5)
b0 = box(ring((0, 0))); fx = (INNER['x1']-INNER['x0'])-(b0[1]-b0[0]); fz = (INNER['z1']-INNER['z0'])-(b0[3]-b0[2])
share_n, share_w = real['N']/(real['N']+real['S']), real['W']/(real['W']+real['E'])
rule = (round(INNER['x0']+fx*share_w-b0[0]), round(INNER['z0']+fz*share_n-b0[2]))
if __name__ == '__main__':
    print('theta', THETA, 'real free metres', {k: round(v) for k, v in real.items()}, f'share north {share_n:.3f} west {share_w:.3f}; proportional anchor {rule}')
    LEG = legacy()
    for name, a in (('A pack', (2600, 3275)), ('B proportional', rule), ('C north shift (rejected)', (2600, 3108))):
        p, m = box(ring(a)), box(ring(a, MOAT)); n, s = p[2]-INNER['z0'], INNER['z1']-p[3]
        print(f'\n{name} local {a} world {(a[0]+OX, a[1]+OZ)}\n  palace x {p[0]:.0f}..{p[1]:.0f} z {p[2]:.0f}..{p[3]:.0f}; with moat z {m[2]:.0f}..{m[3]:.0f}\n  free north {n:.0f} south {s:.0f} (share north {n/(n+s):.2f})')
        print('  Wumen', tuple(round(x) for x in place(a, 600, L)), 'Shenwumen', tuple(round(x) for x in place(a, 600, 0)))
        for k, b in LEG.items():
            i, j = clip(ring(a), b), clip(ring(a, MOAT), b)
            if j > 0: print(f'  {k}: inside walls {i:.0f}, moat band {j-i:.0f} of {(b[1]-b[0])*(b[3]-b[2])} blocks2')
        v = LEG['imperial_treasure_vault']; hit = []
        for r in POS:
            u0, v0 = float(r['u_fraction_from_west'])*W, float(r['v_fraction_from_north'])*L; w, l = (float(x)*1.6/2 for x in r['modern_size_m_ew_x_ns'].split('x'))
            if clip([place(a, u0+i*w, v0+j*l) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], v) > 0: hit.append(r['name_en'])
        print('  buildings above vault:', hit or 'none')
