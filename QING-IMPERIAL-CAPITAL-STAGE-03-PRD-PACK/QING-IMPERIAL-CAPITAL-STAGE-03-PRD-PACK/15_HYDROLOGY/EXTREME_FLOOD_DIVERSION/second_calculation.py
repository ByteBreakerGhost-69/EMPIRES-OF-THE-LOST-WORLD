#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): the works outside the map again with a second, plain calculation: explicit steps of ten seconds, own weir (Villemonte) and channel formulas, no code of the network solver.
The city is replaced by the rating curve of the river at the northern weir (energy method). Only for cases in which the river stays inside its banks. Usage: second_calculation.py [--out FOLDER]"""
import csv, math, sys
from pathlib import Path
import numpy as np
import diversion as x
import outlet_river as o
G = 9.81
def drowned(up, dn, width, crest):
    """Flow over a broad weir; the lower water slows it down after Villemonte."""
    if dn > up: return -drowned(dn, up, width, crest)
    a = up-crest; return 0. if a <= 0 else 1.7*width*a**1.5*max(0., 1-(max(0., dn-crest)/a)**1.5)**.385
def channel(up, dn, width, bed, length, n):
    if dn > up: return -channel(dn, up, width, bed, length, n)
    d = max(0., up-bed); A = width*d; return 0. if d <= 0 else A*(A/(width+2*d))**(2/3)/n*math.sqrt((up-dn)/length)
def solve(alt, scale=1., closed=(), hours=168, dt=10., rain=.2, storm=24.):
    a = x.ALT[alt]; wave = x.e.wave(peak=x.FLOOD, storm=storm); rate = [(q, o.level_exact(q, total=9000+x.APPROACH, step=60.)) for q in range(0, 401, 20)]; north = lambda q: float(np.interp(q, *zip(*rate))); bed = [x.FGROUND[0]+(x.FGROUND[1]-x.FGROUND[0])*i/5 for i in range(6)]; P, H1, H2, Gl = 62., x.HGROUND, x.HGROUND, x.GGROUND; F, K = list(bed), [62.]*6; AF, AK = x.size(x.F_BOX)/6, a['k']*x.KL; top = dict(P=P, H1=H1, H2=H2, F1=F[0], G=Gl, K1=62., into=0.); inn = out = city = 0.; ok = lambda n: 0. if n in closed else scale; qt = 15.; start = None
    for i in range(int(hours*3600/dt)):
        t = (i+.5)*dt/3600; r = 2*rain/(storm*3600)*(1-abs(t-storm/2)/(storm/2)) if t < storm else 0.; qi = wave(t); lo = north(qt); d = P-lo; qt = max(0., min(400., .5*qt+.5*.6*x.THROAT*math.sqrt(2*G*abs(d))*(1 if d > 0 else -1)))
        w1 = drowned(P, H1, a['h_weir']*.7*ok('ZH1'), a['h_crest']) if a['h1'] else 0.; w2 = drowned(P, H2, a['h_weir']*.3*ok('ZH2'), a['h_crest']) if a['h2'] else 0.; wf = max(0., drowned(P, F[0], a['f_weir']*ok('ZF0'), a['f_crest'])); wk = max(0., drowned(P, K[0], a['k_weir']*ok('ZK0'), a['k_crest'])) if a['k'] else 0.; r1 = max(0., drowned(H1, P, 35., 62.02)) if a['h1'] else 0.; to = F[0] if a['f'] else P; r2 = max(0., drowned(H2, to, 35., 62.02)) if a['h2'] else 0.; up2, dn2 = (0., r2) if a['f'] else (r2, 0.)
        qf = [channel(F[j], F[j+1] if j < 5 else Gl, (x.F_BOX[1]-x.F_BOX[0])*scale, bed[j], x.FL, .05) for j in range(6)]; qk = [channel(K[j], K[j+1] if j < 5 else 62., a['k']*scale, x.KBED, x.KL if j < 5 else x.KL/2, .03) for j in range(6)] if a['k'] else [0.]*6; qg = max(0., drowned(Gl, 62., a['g_out']*scale, 62.))
        P += (qi+r*x.size(x.P_BOX)-qt-w1-w2-wf-wk+r1+up2)*dt/x.size(x.P_BOX)
        if a['h1']: H1 += (w1-r1)*dt/a['h1']+r*dt; H2 += (w2-r2)*dt/a['h2']+r*dt
        F = [F[j]+((wf+dn2 if j == 0 else qf[j-1])-qf[j])*dt/AF+r*dt for j in range(6)]; Gl += (qf[5]-qg)*dt/x.size(x.G_BOX)+r*dt
        if a['k']: K = [K[j]+((wk if j == 0 else qk[j-1])-qk[j])*dt/AK+r*dt for j in range(6)]
        inn += qi*dt; city += qt*dt; out += (qk[5]+qg)*dt; top = dict(P=max(top['P'], P), H1=max(top['H1'], H1), H2=max(top['H2'], H2), F1=max(top['F1'], F[0]), G=max(top['G'], Gl), K1=max(top['K1'], K[0]), into=max(top['into'], qt))
    return {**{k: round(q, 2) for k, q in top.items()}, 'wave_Mm3': round(inn/1e6, 1), 'city_Mm3': round(city/1e6, 1), 'left_Mm3': round(out/1e6, 1)}
CASES = [('A01', 'A', {}), ('A03', 'A', dict(scale=.5)), ('B01', 'B', {}), ('C01', 'C', {}), ('D01', 'D', {}), ('D03', 'D', dict(scale=.5)), ('D19', 'D', dict(closed=('ZH1', 'ZH2')))]
def job(c): return c[0], solve(c[1], **c[2])
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    sys.stdout.reconfigure(encoding='utf-8')
    with ProcessPoolExecutor(3) as Z: res = list(Z.map(job, CASES))
    [print(i, q) for i, q in res]
    if '--out' in sys.argv:
        with open(Path(sys.argv[sys.argv.index('--out')+1])/'SECOND_SOLVER.csv', 'w', encoding='utf-8-sig', newline='') as p: k = csv.writer(p); k.writerow(['id', *res[0][1]]); k.writerows([i, *q.values()] for i, q in res)
