#!/usr/bin/env python3
"""Checks every new flood work against buildings, canonical roads and waterways, the archived palace and wall, city walls, the channels of System C and the road corridors of the two northern gates. Reads only."""
import json, sys
import reserve as v
w, g, r = v.w, v.g, v.r; I = v.w.INFRA; loc = w.loc; OLD_WALL = (500, 4501, 3400, 6601)
GATES = {'Deshengmen, perkiraan': 1767, 'Andingmen, perkiraan': 3190}; UNSURE = 110                                            # accuracy of the gate positions in CAPITAL_OPEN_CONFLICTS_REPORT.md
def works(d=v.AFTER):
    b = {'Padang selatan': [d['south']], 'Jalur timur W22': w.strips(dict(line=v.EASTL, width=d['east'])), 'Jalur barat W25': w.strips(dict(line=v.WESTL, width=d['west'])), 'Masukan padang selatan W23': w.strips(dict(line=r.INLET['line'], width=d['inlet'])), 'Limpasan irigasi selatan I04': w.strips(r.FARM)}
    for i, n in enumerate(d['north'] or ()): b[f'Padang utara {i+1}'] = [n]; b[f'Masukan padang utara {i+1}, W26'] = [(v.N_IN[i][0][0]-25.5, v.N_IN[i][0][0]+25.5, 1325, 1341)]; b[f'Limpasan irigasi utara {i+1}, I05'] = w.strips(dict(line=v.I05['line'][i], width=21))
    for k, (_, n, _, (x, z)) in r.SILL.items(): b[f'Pelimpah sungai {k}'] = [(x-10, x+10, z-n/2, z+n/2)]
    return b
def roads(): return {x['id']: [(min(a[0], b[0])-x['clear_width']/2, max(a[0], b[0])+x['clear_width']/2, min(a[1], b[1])-x['clear_width']/2, max(a[1], b[1])+x['clear_width']/2) for a, b in zip(p, p[1:])] for x in I['roads_and_trails'] for p in [[loc(q) for q in x['polyline']]]}
def old_wall(t=13): a, b, c, e = OLD_WALL; return [(a, a+t, c, e), (b-t, b, c, e), (a, b, c, c+t), (a, b, e-t, e)]
JOIN = {'Jalur timur W22': ('W19', 'W20', 'W21', 'W22', 'D02', 'D03', 'D04'), 'Jalur barat W25': ('W18', 'W20', 'W25', 'D06', 'D01', 'D03'), 'Masukan padang selatan W23': ('W23', 'D01', 'D03', 'D06'), 'Limpasan irigasi selatan I04': ('I02',), 'Padang selatan': ('W23',), 'Pelimpah sungai O1': ('W17',), 'Pelimpah sungai O2': ('W21',), 'Pelimpah sungai O3': ('D05',)}
def check(d=v.AFTER):
    F, R, out = w.fixed(), roads(), []
    for nm, B in works(d).items():
        near = lambda Q: min(w.gap(a, q) for a in B for q in Q); hit = [m for m, q in F.items() if near([q]) == 0]; rd = [m for m, q in R.items() if near(q) == 0]; wall = [m for m, q in w.WALLS.items() if near([q]) == 0]; ch = [k for k, c in w.CH.items() if near(w.strips(c)) == 0 and k not in JOIN.get(nm, ()) and not (nm.startswith('Masukan padang utara') and k == 'W19') and not (nm.startswith('Limpasan irigasi utara') and k == 'I01')]; corr = [k for k, x in GATES.items() if 'utara' in nm and any(a[0] < x+UNSURE+10 and a[1] > x-UNSURE-10 for a in B)]; f1 = min((near([q]), m) for m, q in F.items()); r1 = min((near(q), m) for m, q in R.items()); out.append([nm, hit, rd, wall, ch, 'sudut moat' if near(old_wall()) == 0 and all(a[3]-a[2] < 60 or min(w.gap(a, q) for q in old_wall()) > 0 for a in B) else near(old_wall()) == 0, corr, round(f1[0], 1), f1[1], round(r1[0], 1), r1[1]])
    return out
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); [print(*x, sep=' | ') for x in check()]; print('dig after', v.digging(v.AFTER), sum(v.digging(v.AFTER).values())); print('dig before', v.digging(v.BEFORE), sum(v.digging(v.BEFORE).values()))
