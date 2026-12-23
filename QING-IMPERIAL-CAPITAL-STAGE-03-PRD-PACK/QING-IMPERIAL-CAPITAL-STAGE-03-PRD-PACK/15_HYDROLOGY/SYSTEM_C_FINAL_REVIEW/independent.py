#!/usr/bin/env python3
"""Second, independent solver for the main storms of System C (PROPOSED). It shares NO flow code with the other scripts: only the list of bodies and links (areas, widths, lengths, sills) and the map of which ground drains where.
Explicit steps of 2 seconds, Manning channels and submerged weirs written again, rain running off without delay over the ground. Used to check M02, M09, M20 and the corrected M21. ASSUMPTIONS as in the other studies.
Usage: independent.py [--out FOLDER]"""
import csv, math, sys
from pathlib import Path
import numpy as np
import failures as x
v, g, f = x.v, x.g, x.f
def data():
    n = g.Net('C', shut=()); M = f.land(50); node = M['node']; land = (M['water'] < 0) & ~M['river']; share = np.array([.80, .75, .75, .65, .35])[M['zone']]; run = np.array([(share*(land & (node == i))).sum()*2500. for i in range(g.NR)])
    links = [dict(id=e[0], a=int(n.a[i]), b=int(n.b[i]), width=float(n.wid[i]), length=max(5., float(n.len[i])), sill=float(n.crest[i]) if n.fix[i] else None, bed=float(n.bed[i]), river=int(n.b[i]) == g.NR, flap=bool(n.oneway[i])) for i, e in enumerate(g.E) if e[0] not in ('W24', 'W27', 'X3')]
    return np.array(n.t0[:-1]), g.AREA.copy(), run, links
def split(h, A, run, L):
    """The two northern meadows as two bodies, each behind its own inlet, with 1,500 blocks of city moat between the inlets."""
    J, T = g.IX['J10'], g.IX['T2']; n = len(A); a1, a2 = A[J]*.45, A[J]*.55; A = np.append(A, [a2, 707600.]); A[J], A[T] = a1, 683200.; h = np.append(h, [h[J], 60.]); run = np.append(run, [run[J]*.55, run[T]*.5]); run[J] *= .45; run[T] *= .5; new = []
    for l in L:
        l = dict(l); l['b'] = n+2 if l['river'] else l['b']
        if l['id'] == 'W19': l['b'], l['length'] = n, 2208.
        if l['id'] in ('W26', 'I05'): new.append({**l, 'id': l['id']+'b', 'a': n if l['id'] == 'W26' else l['a'], 'b': n+1, 'width': l['width']/2}); l['width'] /= 2
        new.append(l)
    return h, A, run, new+[dict(id='J10b', a=n, b=J, width=21., length=1500., sill=None, bed=57., river=False, flap=False)]
def solve(mm=200, hours=24, river=64., stuck=None, backup=None, tail=18, dt=2., feed=(2., .1, .1), two=False):
    """stuck = {gate: share of its opening that hangs}; backup = hours until the second gate is down."""
    h, A, run, L = data(); T1, T2 = g.IX['T1'], g.IX['T2']; h[[T1, T2]] = 60.; h, A, run, L = split(h, A, run, L) if two else (h, A, run, L); a, b = (np.array([l[k] for l in L]) for k in 'ab'); W, Le, bed = (np.array([l[k] for l in L]) for k in ('width', 'length', 'bed')); weir = np.array([l['sill'] is not None for l in L]); sill = np.array([l['sill'] or 0. for l in L]); flap = np.array([l['flap'] for l in L]); hang = np.array([(stuck or {}).get(l['id'], 0.) for l in L]); rate = np.zeros(len(A)); rate[[g.IX[k] for k in ('R1', 'J7', 'J8')]] = feed; T = hours*3600.; top = h.copy(); over = 0.; back = 0.; g0 = h.copy(); vol = 0.; out = 0.; loss = .007/86400*(h > 60.5)
    for i in range(int((hours+tail)*3600/dt)):
        t = (i+.5)*dt; r = 2*mm/1000/T*(1-abs(t-T/2)/(T/2)) if t < T else 0.; H = np.append(h, river); ha, hb = H[a], H[b]; d = ha-hb; up, lo = np.maximum(ha, hb), np.minimum(ha, hb); depth = np.maximum((ha+hb)/2-bed, .3); area = W*depth; conv = area*(area/(W+2*depth))**(2/3)/.025/np.sqrt(Le); gate = .8*area*math.sqrt(2*9.81); q = np.sqrt(np.abs(d)+1e-4)**-1*d/np.sqrt(conv**-2+gate**-2); e = np.maximum(0, up-sill); s = np.clip((lo-sill)/np.maximum(e, 1e-9), 0, 1); qw = 1.7*W*e**1.5*(1-s**1.5)**.385*np.sign(d); q = np.where(weir, np.sign(d)*np.minimum(np.abs(q), np.abs(qw)), q); rev = q < 0; q = np.where(flap & rev, q*hang*((backup is None) or t < backup*3600), q)
        q = np.clip(q, -.25*np.abs(d)*np.append(A, 1e12)[b]/dt, .25*np.abs(d)*A[a]/dt)                        # no body gives away more than a quarter of the difference in one step
        net = rate+r*(run+A)-loss*A-np.bincount(a, q, len(A)+1)[:-1]+np.bincount(b, q, len(A)+1)[:-1]; h = h+net*dt/A; m = b == len(A); back -= float(np.minimum(q[m], 0).sum())*dt; out += float(q[m].sum())*dt; vol += float((rate+r*(run+A)-loss*A).sum())*dt; top = np.maximum(top, h); over += dt/3600*(max(h[g.IX['MW']], h[g.IX['ME']]) > 63)
    err = (vol-out-float((A*(h-g0)).sum()))/max(vol, 1); return dict(moat=round(float(max(top[g.IX['MW']], top[g.IX['ME']])), 2), north=round(float(top[T2]), 2), south=round(float(top[T1]), 2), from_river=round(back/1e6, 2), hours=round(over, 1), error=err)
CASES = [('M02', '200 mm, sungai Y 64', {}), ('M09', '200 mm dalam 6 jam, sungai Y 64', dict(hours=6)), ('M19', 'Satu bukaan W17 macet, cadangan 2 jam', dict(stuck={'W17': .2}, backup=2.)), ('M21', 'W17 macet penuh, cadangan 2 jam', dict(stuck={'W17': 1.}, backup=2.)), ('M21 tanpa cadangan', 'W17 macet penuh, tanpa cadangan', dict(stuck={'W17': 1.})), ('M02 dua petak', '200 mm, sungai Y 64, kedua petak utara dihitung terpisah', dict(two=True)), ('M09 dua petak', '200 mm dalam 6 jam, kedua petak utara dihitung terpisah', dict(hours=6, two=True))]
def job(a): i, l, k = a; return i, l, solve(**k)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding='utf-8')
    with ProcessPoolExecutor(3) as P: res = list(P.map(job, CASES))
    [print(i, l, r) for i, l, r in res]
    if '--out' in sys.argv:
        with open(Path(sys.argv[sys.argv.index('--out')+1])/'INDEPENDENT_CHECK.csv', 'w', encoding='utf-8-sig', newline='') as o: c = csv.writer(o); c.writerow(['id', 'scenario', 'moat_max', 'north_meadow', 'south_meadow', 'from_river_Mm3', 'hours_moat_above_63', 'balance_error']); c.writerows([i, l, r['moat'], r['north'], r['south'], r['from_river'], r['hours'], f"{abs(r['error']):.0e}"] for i, l, r in res)
