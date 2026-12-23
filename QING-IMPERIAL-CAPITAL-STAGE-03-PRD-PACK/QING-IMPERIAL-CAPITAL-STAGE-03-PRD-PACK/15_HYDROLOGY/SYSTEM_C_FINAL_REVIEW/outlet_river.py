#!/usr/bin/env python3
"""ADR-007 final review (PROPOSED): (1) the drains of Jingshan and Shouhuang hour by hour while the moat rises over their outlet at Y 63, (2) the capacity of the Eastern River with a second method.
Uses the moat levels of finished simulations. Soils, rain and roughness are ASSUMPTIONS, 1 block = 1 m."""
import json, math, sys
from pathlib import Path
import numpy as np
import failures as x
sys.path.insert(0, str(x.w.S3/'15_HYDROLOGY')); import jingshan_hydrology as j
G = 9.81; HILL, YARD = len(j.a2.B), (j.fa.OUTER[1]-j.fa.OUTER[0])*(j.fa.OUTER[3]-j.fa.OUTER[2]); OP, COV, *_ = j.a2.drains(); FOOT = len(set(OP) | set(COV)); COVERED = round(sum(x.w.length(l)*2 for l in j.yard_drain()))
def weir(up, down, width, sill=63.):
    a, b = up-sill, max(0, down-sill); return 0. if a <= 0 or up <= down else 1.7*width*a**1.5*max(0, 1-(b/a)**1.5)**.385
def outlet(d, cover=.6, extra=0., flap=True, dt=60, level=None, sides=2):
    """Levels in the foot channel of the hill (bed Y 63, bank Y 64) and in the covered drains of the courts. extra = added storage for the hill in m3. level = other receiving water than the moat."""
    H = d['hist']; T = [h[0] for h in H]; M = [h[3] for h in H] if level is None else level; mm, hrs = d['inputs']['mm'], d['inputs'].get('hours', 24); rain = x.f.storm(mm, hrs); share = d['inputs'].get('share', 1.); c, y, top, ytop, shut, over, pond, low = 63., 63., 63., 63., 0., 0., 0., 0.
    for i in range(int((hrs+18)*3600/dt)):
        t = i*dt; m = float(np.interp(t/3600, T, M)); r = rain(t); shut += dt/3600*(m > 63); q = weir(c, m, 3*sides)-(0 if flap else weir(m, c, 3*sides)); c = c+(cover*share*r*HILL-q)*dt/(FOOT+extra); over += max(0, c-64)*FOOT; c = min(c, 64.)
        yq = weir(y, m, 2*sides) if y < 64 else weir(64, m, 2*sides); vol = .9*share*r*YARD*dt-yq*dt
        if pond > 0 or y >= 64: pond = max(0, pond+vol); y = 64. if pond > 0 else y+vol/COVERED
        else: y += vol/COVERED; pond = max(0, y-64)*COVERED; y = min(y, 64.)
        y = max(63., y); c = max(63., c); top, ytop, low = max(top, c), max(ytop, y), max(low, pond)
    return dict(moat=round(max(M), 2), shut_h=round(shut, 1), foot=round(top, 2), foot_spill_m3=round(over), yard_drain=round(ytop, 2), yard_pond_cm=round(low/YARD*100, 1), hill_m3=round(cover*share*mm/1000*HILL), yard_m3=round(.9*share*mm/1000*YARD))
def level_exact(Q, south=62., bed=56., n=.03, width=31., total=9000, step=10.):
    """Steady backwater from the energy equation with velocity head, solved by bisection, step 10: a second method beside the Manning steps of the model."""
    E = lambda y: y+(Q/(width*(y-bed)))**2/(2*G); S = lambda y: (Q*n/(width*(y-bed)*(width*(y-bed)/(width+2*(y-bed)))**(2/3)))**2; y = south
    for _ in range(int(total/step)):
        lo, hi = y-.05, y+2; f = lambda z: E(z)-E(y)-step*(S(z)+S(y))/2
        for _ in range(40):
            m = (lo+hi)/2
            if f(m) > 0: hi = m
            else: lo = m
        y = (lo+hi)/2
    return y
def full(bank=64., **k):
    lo, hi = 20., 1200.
    for _ in range(14):
        m = (lo+hi)/2
        if level_exact(m, step=50., **k) > bank: hi = m
        else: lo = m
    return round((lo+hi)/2)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); A = Path(sys.argv[1]); L = lambda f, i: json.load(open(A/f/f'{i}.json', encoding='utf-8')); print('bukit', HILL, 'saluran kaki', FOOT, 'halaman', YARD, 'saluran tertutup', COVERED)
    for f, i in (('fixed', 'M02'), ('fixed', 'M08'), ('fixed', 'M09'), ('fixed', 'M14'), ('fixed', 'M21'), ('fail', 'F01'), ('fail', 'F12'), ('fail', 'F19'), ('fail', 'F20'), ('fail', 'F30'), ('fixed', 'M20')): print(i, L(f, i)['label'][:60], outlet(L(f, i)))
    print('M09 tanpa pintu satu arah', outlet(L('fixed', 'M09'), flap=False)); print('sungai 310:', round(level_exact(310), 3), 'penuh', full()); print({f'n {n}': full(n=n) for n in (.025, .03, .035, .04)}, {f'hilir {s}': full(south=s) for s in (62., 62.5, 63.)}, 'ruas selatan W17 saja', full(total=5000), 'D', full(bed=55., south=61.))
