#!/usr/bin/env python3
"""ADR-007 reconciliation (PROPOSED): storm on a flat city. Shallow water runs over the ground (50-block cells), enters street drains and canals, and the canal network of gravity_network carries it to the river.
Rain, runoff shares, street drains and roughness are ASSUMPTIONS; 1 block = 1 m. A planning comparison, not a forecast. Usage: flood_ground.py --cache FOLDER (runs what is missing)"""
import json, math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import water_network as w, gravity_network as g
G, ROUGH, DRAIN = 9.81, .05, {'kota': 50, 'luar': 10}                      # street drains in mm/h: 3-wide ditches every 250 blocks in the city, field ditches outside
ZONES = ['Forbidden City', 'Imperial City', 'Inner City', 'Outer City', 'Perluasan']; RUN = [.80, .75, .75, .65, .35]
def seg(px, pz, a, b): vx, vz = b[0]-a[0], b[1]-a[1]; t = np.clip(((px-a[0])*vx+(pz-a[1])*vz)/max(1, vx*vx+vz*vz), 0, 1); return np.hypot(px-a[0]-t*vx, pz-a[1]-t*vz)
def inside(px, pz, P):
    r = np.zeros(px.shape, bool)
    for (x0, z0), (x1, z1) in zip(P, P[1:]+P[:1]): r ^= ((z0 > pz) != (z1 > pz)) & (px < (x1-x0)*(pz-z0)/((z1-z0) or 1e-9)+x0)
    return r
def land(dx=50):
    x = np.arange(dx/2, 5000, dx); z = np.arange(dx/2, 10000, dx); X, Z = np.meshgrid(x, z); u = (X-w.PC[0])*w.CO-(Z-w.PC[1])*w.SI; v = (X-w.PC[0])*w.SI+(Z-w.PC[1])*w.CO; pal = (abs(u) < 600.5) & (abs(v) < 775.5); moat = (abs(u) < 700.5) & (abs(v) < 875.5) & ~((abs(u) < 620.5) & (abs(v) < 795.5)); zone = np.full(X.shape, 4); zone[(X > 400) & (X < 4540) & (Z > 5507) & (Z < 7250)] = 3; zone[(X > 600) & (X < 4450) & (Z > 1400) & (Z < 5483)] = 2; zone[inside(X, Z, w.IC)] = 1; zone[pal] = 0
    water = np.full(X.shape, -1); water[moat & (X < 2410)] = g.IX['MW']; water[moat & (X >= 2410)] = g.IX['ME']
    for k, b in w.BASINS.items():
        if b[1] and k != 'G1': water[(X > b[1][0]) & (X < b[1][1]) & (Z > b[1][2]) & (Z < b[1][3])] = g.IX[k]
    best, node = np.full(X.shape, 1e9), np.zeros(X.shape, int)
    for k, c in w.CH.items():
        if k in ('W01', 'W02'): continue
        for a, b in zip(c['line'], c['line'][1:]): d = np.maximum(0, seg(X, Z, a, b)-c['width']/2); m = d < best; best[m] = d[m]; node[m] = g.IX[g.OWN[k]]
    ring = [(3300, 3750), (4200, 3750), (4200, 4250), (3300, 4250), (3300, 3750)]
    for a, b in zip(ring, ring[1:]): d = seg(X, Z, a, b); m = d < best; best[m] = d[m]; node[m] = g.IX['G1']
    for k, b in w.BASINS.items():
        if b[1] and k not in ('G1', 'R1'): q = b[1]; d = np.hypot(np.maximum(0, np.maximum(q[0]-X, X-q[1])), np.maximum(0, np.maximum(q[2]-Z, Z-q[3]))); m = d < best; best[m] = d[m]; node[m] = g.IX[k]
    d = np.maximum(0, np.maximum(abs(u)-700.5, abs(v)-875.5)); m = (d < best) & ~pal; best[m] = d[m]; node[m] = np.where(X < 2410, g.IX['MW'], g.IX['ME'])[m]; p = seg(X, Z, *w.CH['W10']['line'][0:2])
    for a, b in zip(w.CH['W10']['line'], w.CH['W10']['line'][1:]): p = np.minimum(p, seg(X, Z, a, b))
    best[pal] = p[pal]; node[pal] = g.IX['IG']; riv = np.min([seg(X, Z, a, b) for a, b in zip(w.RIVER, w.RIVER[1:])], axis=0); m = riv < best; best[m] = riv[m]; node[m] = g.NR; river = riv < 15.5
    fx = np.ones((len(z), len(x)-1), bool); fz = np.ones((len(z)-1, len(x)), bool); fx &= pal[:, 1:] == pal[:, :-1]; fz &= pal[1:] == pal[:-1]
    for q in w.WALLS.values():
        if q[1]-q[0] < 30: fx &= ~((x[:-1] < (q[0]+q[1])/2) & (x[1:] >= (q[0]+q[1])/2) & (Z[:, 1:] > q[2]) & (Z[:, 1:] < q[3]))
        else: fz &= ~(((z[:-1] < (q[2]+q[3])/2) & (z[1:] >= (q[2]+q[3])/2))[:, None] & (X[1:] > q[0]) & (X[1:] < q[1]))
    return dict(dx=dx, X=X, Z=Z, zone=zone, water=water, near=best, node=node, river=river, fx=fx, fz=fz)
def storm(mm, hours): T = hours*3600; return lambda t: 0. if t > T else 2*mm/1000/T*(1-abs(t-T/2)/(T/2))
def run(key='C', mm=100, hours=24, river=None, rise=None, shut=False, stuck=False, drains=1., prelower=0., dx=50, tail=18, dt=600, share=1., feed=1., spill=False, choke=1., inner=True, start=None):
    """rise = (top level, hours to the top) for a river that comes up and goes down again.
    prelower: how far the lower tier is let down before the storm, never below 2 cm above the normal river, because it drains by gravity."""
    M = land(dx); net = g.Net(key, river, (('W17', 'W21', 'D05', 'I1b', 'I03') if shut else ())+(() if spill else ('W22',)), stuck, choke); net.flood = inner; r = storm(mm, hours); lv = (net.t0[:-1].copy() if start is None else g.Net(key, start).steady()); low_ = ~np.isin(np.arange(g.NR), [g.IX[k] for k in ('R1', *g.UP)]); lv = np.where(low_, np.minimum(lv, np.maximum(lv-prelower, net.river0+.02)), lv); h = np.zeros(M['X'].shape); ql = np.zeros(M['fx'].shape); qz = np.zeros(M['fz'].shape); wet = (M['water'] >= 0) | M['river']; ld = ~wet; run_ = np.array(RUN)[M['zone']]*share; ar = dx*dx; front = np.where(M['near'] < dx/2, 2*dx, np.where(M['near'] < dx, dx, 0.))*ld; base = np.append(net.t0[:-1], net.river0); reach = np.maximum(0, 63.5-base[M['node']])*530; cap = np.where(M['zone'] < 4, DRAIN['kota'], DRAIN['luar'])/3.6e6*drains*(M['near'] < reach)*ld; ease = 1/(1+np.bincount(M['node'].ravel(), (front > 0).ravel()*ar, g.NR+1)/np.append(g.AREA, 1e12))[M['node']]; lv0 = lv.copy(); top, hrs, htop = lv.copy(), np.zeros(h.shape), h.copy(); tot = dict(rain=0., runoff=0., river=0., ground_river=0.); out = np.zeros(len(g.E)); s0 = (g.AREA*lv).sum(); src = net.base()*np.where(np.arange(g.NR) == g.IX['R1'], feed, 1); fxw = M['fx'] & ld[:, 1:] & ld[:, :-1]; fzw = M['fz'] & ld[1:] & ld[:-1]
    qmax = np.zeros(len(g.E)); inmax = 0.; over63 = over64 = np.zeros(g.NR); hist = []; steps = int((hours+tail)*3600/dt)
    for i in range(steps):
        t = i*dt; R = net.river if rise is None else net.river0+(rise[0]-net.river0)*max(0, 1-abs(t/3600-rise[1])/rise[1]); L_ = np.append(lv, R); give = np.zeros(g.NR+1); t1 = 0.
        while t1 < dt-1e-6:
            s = min(dt-t1, .6*dx/math.sqrt(G*max(.02, h.max()))); rr = r(t+t1+s/2); h[ld] += (rr*s*run_)[ld]
            for q, f, a, b, ax in ((ql, fxw, h[:, :-1], h[:, 1:], 1), (qz, fzw, h[:-1], h[1:], 0)): d = np.maximum(a, b); q[:] = np.where(f & (d > 1e-3), (q-G*d*s*(b-a)/dx)/(1+G*s*ROUGH**2*np.abs(q)/np.maximum(d, 1e-3)**(7/3)), 0); q[:] = np.clip(q, -b*dx/s/5, a*dx/s/5)
            h[:, :-1] -= ql*s/dx; h[:, 1:] += ql*s/dx; h[:-1] -= qz*s/dx; h[1:] += qz*s/dx; lev = L_[M['node']]; low = lev <= 64; e = np.where(low, np.minimum(1.7*front*np.maximum(h, 0)**1.5*s, h*ar), 0.); over = 64+h; back = np.where(~low, 1.7*front*np.sign(over-lev)*np.abs(over-lev)**1.5*s, 0.); lim = .5*np.abs(over-lev)*ar*ease; back = np.clip(back, -lim, np.minimum(lim, h*ar)); e = e+back; dr = np.minimum(cap*np.clip((63.9-lev)/.5, 0, 1)*s*ar, np.maximum(0, h*ar-np.maximum(e, 0))); v = e+dr; h -= v/ar; now = np.bincount(M['node'].ravel(), v.ravel(), g.NR+1); give += now; L_[:-1] += now[:-1]/g.AREA; t1 += s; tot['runoff'] += float((rr*s*run_)[ld].sum())*ar
        rr = r(t+dt/2)*dt; onto = rr*(g.AREA); tot['rain'] += rr*M['X'].size*ar; tot['ground_river'] += give[-1]; lv = net.step(lv, src+(give[:-1]+onto)/dt, dt, R); q = net.flow(lv, R); out += q*dt; qmax = np.maximum(qmax, np.abs(q)); inmax = max(inmax, float((give[:-1]+onto).sum())/dt); tot['river'] += float(q[net.b == g.NR].sum())*dt; tot['pool_rain'] = tot.get('pool_rain', 0)+float(onto.sum()); top = np.maximum(top, lv); htop = np.maximum(htop, h); hrs += (h > .02)*dt/3600; over63 = over63+(lv > 63)*dt/3600; over64 = over64+(lv > 63.9)*dt/3600
        if i % 6 == 0: hist.append((round(t/3600, 1), *[round(float(lv[g.IX[k]]), 3) for k in ('S3', 'L1', 'ME', 'J4', 'J6', 'B1')], round(float(R), 2)))
    gr = float(h[ld].sum())*ar; st = float((g.AREA*lv).sum()-s0); ins = tot['runoff']+tot['pool_rain']+float(src.sum())*steps*dt; loss = float((g.AREA*g.LOSS).sum())*steps*dt; err = ins-loss-tot['river']-tot['ground_river']-gr-st; z = M['zone']; ar_ = {ZONES[k]: [round(float(((z == k) & ld & (htop > d)).sum()/max(1, ((z == k) & ld).sum())*100), 1) for d in (.02, .05, .15)] for k in range(5)}; return dict(top=dict(zip(g.NODES, top.round(2).tolist())), over63=dict(zip(g.NODES, over63.round(1).tolist())), over64=dict(zip(g.NODES, over64.round(1).tolist())), end=dict(zip(g.NODES, lv.round(2).tolist())), zones=ar_, runoff=tot['runoff'], pool_rain=tot['pool_rain'], river=tot['river']+tot['ground_river'], ground=gr, stored=st, error=err/max(1, ins), worst=net.worst, htop=htop, hours=hrs, hist=hist, out={e[0]: round(float(v)/1e6, 3) for e, v in zip(g.E, out)}, peak=max(0, float(htop[ld].max())), qmax={e[0]: round(float(v), 1) for e, v in zip(g.E, qmax)}, inmax=round(inmax, 1), start={k: round(float(v), 3) for k, v in zip(g.NODES, lv0)})
S_ = [('H1', '100 mm dalam 24 jam, pintu terbuka', dict(mm=100, hours=24)), ('H2', '200 mm dalam 24 jam, pintu terbuka', dict(mm=200, hours=24)), ('H3', '100 mm dalam 3 jam, pintu terbuka', dict(mm=100, hours=3)), ('H4', '200 mm dalam 6 jam, pintu terbuka', dict(mm=200, hours=6)), ('T1', '100 mm dalam 24 jam, semua pintu sungai tertutup', dict(mm=100, hours=24, shut=True)), ('T2', '200 mm dalam 24 jam, semua pintu sungai tertutup', dict(mm=200, hours=24, shut=True)), ('S1', '100 mm dalam 24 jam, sungai Y 63', dict(mm=100, hours=24, river=63.)), ('S2', '200 mm dalam 24 jam, sungai Y 63', dict(mm=200, hours=24, river=63.)), ('S3', '100 mm dalam 24 jam, sungai Y 64', dict(mm=100, hours=24, river=64.)), ('S4', '200 mm dalam 24 jam, sungai Y 64', dict(mm=200, hours=24, river=64.)),
 ('S5', '200 mm dalam 24 jam, sungai naik ke Y 64 lalu surut', dict(mm=200, hours=24, rise=(64., 18))), ('G1', '100 mm dalam 24 jam, sungai Y 64, katup macet terbuka', dict(mm=100, hours=24, river=64., stuck=True)), ('G2', '100 mm dalam 24 jam, got jalan tersumbat', dict(mm=100, hours=24, drains=0.)), ('P1', '100 mm, pintu tertutup, pasokan dihentikan, tingkat bawah diturunkan paling banyak 0,3', dict(mm=100, hours=24, shut=True, prelower=.3, feed=0.)), ('P2', '200 mm, pintu tertutup, pasokan dihentikan, tingkat bawah diturunkan paling banyak 0,3', dict(mm=200, hours=24, shut=True, prelower=.3, feed=0.)), ('P3', '100 mm, pintu tertutup, dengan pelimpah darurat ke kolam selatan', dict(mm=100, hours=24, shut=True, spill=True)), ('P4', '100 mm, pintu tertutup, pelimpah darurat, pasokan dihentikan, tingkat bawah diturunkan paling banyak 0,3', dict(mm=100, hours=24, shut=True, prelower=.3, feed=0., spill=True)), ('P5', '200 mm, pintu tertutup, pelimpah darurat, pasokan dihentikan, tingkat bawah diturunkan paling banyak 0,3', dict(mm=200, hours=24, shut=True, prelower=.3, feed=0., spill=True))]
JOBS = [(c, l, 'C', k) for c, l, k in S_]+[(c+'-'+s, l, s, k) for s in 'AD' for c, l, k in S_ if c in ('S1', 'S2', 'T1')]
def job(a):
    r = run(a[2], **a[3])
    if a[4]: np.savez_compressed(Path(a[4])/f'{a[0]}.npz', htop=r['htop'], hours=r['hours'])
    r = {k: v for k, v in r.items() if k not in ('htop', 'hours')}
    if a[4]: json.dump(dict(id=a[0], label=a[1], system=a[2], **r), open(Path(a[4])/f'{a[0]}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float)
    return a[0]
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); F = sys.argv[sys.argv.index('--cache')+1]; Path(F).mkdir(exist_ok=True)
    with ProcessPoolExecutor(5) as P:
        for c in P.map(job, [(*j, F) for j in JOBS if not (Path(F)/f'{j[0]}.json').exists()]): print(c, flush=True)
