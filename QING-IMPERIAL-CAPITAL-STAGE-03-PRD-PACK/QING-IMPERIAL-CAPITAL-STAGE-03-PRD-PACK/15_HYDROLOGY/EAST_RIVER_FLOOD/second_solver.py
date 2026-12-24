#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): the main river cases with a second solver. It shares no flow code with the network model: explicit steps of two seconds, its own Manning channels, weirs and gates for the city,
and an unsteady river of 36 cells of 250 blocks with the momentum of the water (local inertia). Taken over from the model are only sizes, links, the map of which ground drains where, and the shape of the flood wave.
Usage: second_solver.py [--out FOLDER]"""
import csv, math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import east_river as e
r, g = e.r, e.g; CELL, M = 250., 36; GRAV = 9.81; cell = lambda z: min(M-1, max(0, int((z-500)/CELL)))
def city():
    """Bodies and links of revision 1 without the river; mouths carry the number of their river cell."""
    n = g.Net('C', shut=()); L = e.f.land(50); node = L['node']; dry = (L['water'] < 0) & ~L['river']; share = np.array(e.f.RUN)[L['zone']]; keep = g.IX['Q01']; run = np.array([(share*(dry & (node == i))).sum()*2500. for i in range(keep)]); near = np.zeros(M)
    for i in range(e.N): s = (share*(dry & (node == keep+i))).sum()*2500.; near[2*i] += s/2; near[2*i+1] += s/2
    links = []
    for i, k in enumerate(g.E):
        if k[0] in r.SILLS+('X3', 'W24', 'W27') or k[0][0] in 'YB': continue
        links.append(dict(id=k[0], a=int(n.a[i]), b=-1 if k[2] in e.Q else int(n.b[i]), cell=cell(e.c.Z[k[0]]) if k[2] in e.Q else 0, width=42. if k[0] == 'X2' else float(n.wid[i]), length=max(5., float(n.len[i])), sill=float(n.crest[i]) if n.fix[i] else None, bed=float(n.bed[i]), flap=bool(n.oneway[i])))
    return n.t0[:keep].copy(), g.AREA[:keep].copy(), run, near, links
def solve(mm=200, hours=24, wet=None, bankfull=306, south=62., tail=18, stuck=None, dt=2., **shape):
    h, A, run, near, L = city(); T = [g.IX[k] for k in ('T1', 'T2', 'T3')]; h[T] = wet or 60.; a, b, at = (np.array([l[k] for l in L]) for k in ('a', 'b', 'cell')); W, Le, bed = (np.array([l[k] for l in L]) for k in ('width', 'length', 'bed')); fix = np.array([l['sill'] is not None for l in L]); sill = np.array([l['sill'] or 0. for l in L]); flap = np.array([l['flap'] for l in L]); hang = np.array([(stuck or {}).get(l['id'], 0.) for l in L]); river = b < 0; bi = np.where(river, 0, b); feed = np.zeros(len(A)); feed[[g.IX[k] for k in ('R1', 'J7', 'J8')]] = 2., .1, .1
    y = np.full(M, 62.); q = np.zeros(M+1); area = e.WIDTH*CELL; n = e.ROUGH[bankfull]; flow = e.wave(storm=hours, **shape); H = hours*3600.; top, ytop = h.copy(), y.copy(); start = float((A*h).sum()+area*y.sum()); book = dict(inn=0., south=0., east=0., west=0.); loss = .007/86400*(np.arange(len(A)) < g.IX['T1']); mo = [g.IX['MW'], g.IX['ME']]; over = 0.
    for i in range(int((hours+tail)*3600/dt)):
        t = (i+.5)*dt; rain = 2*mm/1000/H*(1-abs(t-H/2)/(H/2)) if t < H else 0.; ha, hb = h[a], np.where(river, y[at], h[bi]); d = ha-hb; hi, lo = np.maximum(ha, hb), np.minimum(ha, hb); dep = np.maximum((ha+hb)/2-bed, .3); ar = W*dep; K = 1/np.sqrt((.025*np.sqrt(Le)/(ar*(ar/(W+2*dep))**(2/3)))**2+1/(.8*ar)**2/(2*GRAV)); x = K*d/np.sqrt(np.abs(d)+1e-4); head = np.maximum(0, hi-sill); s = np.clip((lo-sill)/np.maximum(head, 1e-9), 0, 1); over_sill = 1.7*W*head**1.5*(1-s**1.5)**.385; x = np.where(fix, np.sign(d)*np.minimum(np.abs(x), over_sill), x); x = np.where(flap & (x < 0), x*hang, x); cb = np.where(river, area, A[bi]); x = np.clip(x, -.25*np.abs(d)*cb/dt, .25*np.abs(d)*np.minimum(A[a], np.where(river, area*4, A[a]))/dt)
        z = np.append(y, south); f = np.maximum((y+z[1:])/2-e.BED, .2); slope = (z[1:]-y)/np.append(np.full(M-1, CELL), CELL/2); R = e.WIDTH*f/(e.WIDTH+2*f); q[1:] = (q[1:]-GRAV*e.WIDTH*f*dt*slope)/(1+GRAV*dt*n*n*np.abs(q[1:])/(e.WIDTH*f*R**(4/3))); qi = flow(t/3600); q[0] = qi; side = 1.7*CELL*np.maximum(0, y-e.BANK)**1.5; side = np.minimum(side, np.maximum(0, y-e.BANK)*area/dt/4); into = np.bincount(at[river], x[river], M); y = y+(q[:-1]-q[1:]+into+rain*(near+area)-2*side)*dt/area
        net = feed+rain*(run+A)-loss*A-np.bincount(a, x, len(A))+np.bincount(bi[~river], x[~river], len(A)); h = h+net*dt/A; book['inn'] += (qi+feed.sum()+rain*(run.sum()+A.sum()+near.sum()+area*M)-float((loss*A).sum()))*dt; book['south'] += q[-1]*dt; book['east'] += side.sum()*dt; book['west'] += side.sum()*dt; top = np.maximum(top, h); ytop = np.maximum(ytop, y); over += dt/3600*(max(h[mo]) > 63)
    left = book['inn']-book['south']-book['east']-book['west']-(float((A*h).sum()+area*y.sum())-start); return dict(moat=round(float(max(top[mo])), 2), south_meadow=round(float(top[T[0]]), 2), east_meadow=round(float(top[T[1]]), 2), river=round(float(ytop.max()), 2), at_W17=round(float(ytop[cell(4503)]), 2), spill_Mm3=round((book['east']+book['west'])/1e6, 3), hours=round(float(over), 1), error=left/book['inn'])
CASES = [('P01', {}), ('P02', dict(hours=6)), ('P03', dict(wet=62.)), ('P11', dict(bankfull=231)), ('P52', dict(hours=6, lag=0.)), ('P60', dict(constant=True)), ('P61', dict(hours=6, constant=True)), ('P71', dict(stuck={'W21': .2}))]
def job(a): return a[0], solve(**a[1])
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); name = {s[0]: s[1] for s in e.S}
    with ProcessPoolExecutor(3) as P: res = list(P.map(job, CASES))
    [print(i, name[i], x) for i, x in res]
    if '--out' in sys.argv:
        with open(Path(sys.argv[sys.argv.index('--out')+1])/'SECOND_SOLVER.csv', 'w', encoding='utf-8-sig', newline='') as o: k = csv.writer(o); k.writerow(['id', 'scenario', 'moat_max', 'south_meadow', 'east_meadow', 'river_highest', 'river_at_W17', 'spill_Mm3', 'hours_moat_above_63', 'balance_error']); k.writerows([i, name[i], x['moat'], x['south_meadow'], x['east_meadow'], x['river'], x['at_W17'], x['spill_Mm3'], x['hours'], f"{abs(x['error']):.0e}"] for i, x in res)
