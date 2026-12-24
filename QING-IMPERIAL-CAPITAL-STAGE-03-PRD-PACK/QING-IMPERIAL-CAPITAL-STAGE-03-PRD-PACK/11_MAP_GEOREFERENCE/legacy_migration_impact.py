#!/usr/bin/env python3
"""ADR-016 / ADR-017 study: conflicts and space for the old Forbidden City and old outer wall under each option.
Reads canonical data, never writes it. Usage: legacy_migration_impact.py [--snapshot FILE]"""
import json, math, sys
from pathlib import Path
import capital_concept_s2 as s
c, m, e = s.c, s.m, s.e; REG = json.loads((e.ROOT/'blueprints/json/structure_registry.json').read_text(encoding='utf-8'))['structures']
FC = 'parcel old_forbidden_city'; WALL = [f'old outer wall {k}' for k in 'NSWE']
NEW = {**s.WALLS, **s.GATES, **s.PLAZA, **s.RITUAL, **{k: b for k, b in c.ZONES.items()}, 'palace and moat': e.ring(m.CAND['C']['a'], c.BAND), 'Wumen': m.rect(c.C, *m.WUMEN)}
CHILD = ['qing:palace/meridian_gate', 'qing:palace/hall_supreme_harmony', 'qing:palace/hall_central_harmony', 'qing:palace/hall_preserving_harmony', 'qing:palace/palace_heavenly_purity', 'qing:palace/imperial_bell_tower']
def clashes(legacy): return [(k, n) for k, b in NEW.items() for n, p in legacy.items() if c.sat(s.box(b), p)]
def area(b): p = s.box(b); return abs(sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p))))/2
L = s.legacy()
def conflicts():
    for name, gone in (('today, both kept', []), ('palace archived', [FC]), ('wall archived', WALL), ('both archived', [FC]+WALL)):
        r = clashes({k: v for k, v in L.items() if k not in gone}); print(f'{name}: {len(r)} clashes'); [print(f'    {a} x {b}') for a, b in r]
def free_site(w, d, blocks, step=25):
    """Rigid site inside the 100-block margin that keeps 32 blocks from everything in blocks."""
    best = []
    for x in range(100+w//2, 4900-w//2, step):
        for z in range(100+d//2, 9900-d//2, step):
            b = (x-w//2-s.G, x+w//2+1+s.G, z-d//2-s.G, z+d//2+1+s.G)
            if not any(c.sat(s.box(b), p) for p in blocks): best.append((x, z))
    return best
def space():
    fixed = [s.box(b) for b in NEW.values()]+[c.IMPERIAL_HULL]+[p for k, p in L.items() if k != FC and k not in WALL]
    for i, ps in s.routes():
        if 'river' in i: fixed += ps
    axis = s.strip(s.OB, 9900, 41); sites = free_site(1201, 901, fixed+[axis]); print(f'\nold palace 1201 x 901, unchanged: {len(sites)} free sites; by zone:', {n: sum(b[0] <= x < b[1] and b[2] <= z < b[3] for x, z in sites) for n, b, _ in s.ZONES})
    if sites:
        t = min(sites, key=lambda p: math.dist(p, (1200, 8575))); print('  example', t, 'world', (t[0]+e.OX, t[1]+e.OZ), 'shift', (t[0]-2500, t[1]-5000))
    # the wall is a ring: it may enclose things but its four runs may not cross them
    ok = 0
    for x in range(100+2001, 4900-2000, 25):
        for z in range(100+1601, 9900-1600, 25):
            x0, x1, z0, z1 = x-2000, x+2001, z-1600, z+1601; runs = [(x0, x1, z0, z0+11), (x0, x1, z1-11, z1), (x0, x0+11, z0, z1), (x1-11, x1, z0, z1)]
            ok += not any(c.sat(s.box(r), p) for r in runs for p in fixed)
    print(f'old wall ring 4001 x 3201, unchanged: {ok} sites inside the capital where no run crosses a planned element, old parcel or river')
    used = {k: e.clip(s.box(b), m.LEG['legacy_forbidden_city']) for k, b in {**s.GATES, **s.PLAZA}.items()}; tot = sum(used.values()); print('new axis elements on the old palace parcel:', {k: round(v) for k, v in used.items() if v}, f'= {tot:.0f} of 1,082,101 blocks2 ({100*tot/1082101:.0f}%)')
    ring = 2*4001*11+2*(3201-22)*11; print(f'old wall: centre-line length {2*(4001-11)+2*(3201-11)}, footprint {ring} blocks2; planned Inner City wall inner length {2*(3850+4083)}, Outer City {2*1767+4140}')
    for k in ('Inner City wall N', 'Inner City wall W', 'Inner City wall E', 'Inner City wall S'): b = s.WALLS[k]; print(f'  {k}: {max(b[1]-b[0], b[3]-b[2])} long, working thickness {min(b[1]-b[0], b[3]-b[2])}')
def neighbours():
    print('\ngap from the old palace parcel to its neighbours:'); [print(f'  {k}: {c.dist(L[FC], p):.0f}') for k, p in sorted(L.items(), key=lambda kp: c.dist(L[FC], kp[1])) if k != FC and not k.startswith('old outer')]
    print('old roads touching the old palace parcel:', [i for i, ps in s.routes() if any(c.sat(p, L[FC]) for p in ps)])
    print('old roads crossing the old wall:', [i for i, ps in s.routes() if any(c.sat(p, L[w]) for p in ps for w in WALL)])
c.IMPERIAL_HULL = [(1325, 1880), (3271, 1880), (3271, 4448), (1325, 4448)]
if __name__ == '__main__':
    conflicts(); space(); neighbours()
    if '--snapshot' in sys.argv:
        ids = ['qing:capital/outer_wall', 'qing:palace/forbidden_city_compound']+CHILD; W = json.loads((e.ROOT/'WORLD_LAYOUT_MASTER.json').read_text(encoding='utf-8'))
        d = {'note': 'Exact copy of canonical records for preservation. Not a new source of truth.', 'source_commit': '4c226970c79e0426f5ab5c879113994636007301', 'registry': [r for i in ids for r in REG if r['id'] == i], 'world_layout_fixed_sites': {k: W['fixed_sites'][k] for k in ('qing_outer_wall', 'forbidden_city')}, 'capital_core': W['regions']['qing_empire']['capital_core']}
        Path(sys.argv[sys.argv.index('--snapshot')+1]).write_text(json.dumps(d, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n'); print('snapshot records', len(d['registry']))
