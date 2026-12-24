#!/usr/bin/env python3
"""System C revision 1 (PROPOSED): proof that water in the flood meadows reaches the river through W28, W27 and W24, and when it does not.
(1) routes with their clearances, (2) steady level along each drain by the energy equation, (3) emptying hour by hour with the volume that passes every section, for several flows of the river itself.
Own formulas, not the network solver. Soils and flows are ASSUMPTIONS, 1 block = 1 m."""
import math, sys
import numpy as np
import revision as r
import outlet_river as o
c, g, w, routes = r.c, r.g, r.w, r.routes; G, MANN = 9.81, .025; ROUTE = {'W24': (r.W24, 21, 58, 'T1', 'Sungai Timur'), 'W27': (r.W27, 21, 58, 'T2', 'Sungai Timur'), 'W28': (r.W28, r.WIDE28, int(r.BED28), 'T3', 'petak timur')}; Z = {'W24': 8310, 'W27': 1000}; STRIP = 5
def geometry():
    O, out = routes.objects(), []
    for k, (l, wide, bed, own, to) in ROUTE.items():
        B, S = (w.strips(dict(line=l, width=q)) for q in (wide, wide+2*STRIP)); mine = {('kolam', 'T1' if own == 'T1' else 'T2'), ('kolam', 'T2b'), ('sungai', 'Sungai Timur')}; hit, tight, near = [], [], (1e9, '')
        for (kind, nm), q in O.items():
            if (kind, nm) in mine: continue
            d = min(w.gap(a, b) for a in B for b in q); hit += [f'{kind} {nm}'] if d == 0 else []; tight += [f'{kind} {nm}'] if d > 0 and min(w.gap(a, b) for a in S for b in q) == 0 else []; near = min(near, (d, f'{kind} {nm}')) if d > 0 else near
        ln = round(w.length(l)); p = ' - '.join(f'({a}, {b})' for a, b in l); q = ' - '.join(f'({a+21500}, {b-5000})' for a, b in l); out.append([k, p, q, ln, wide, bed, 64-bed, r.SILL if k != 'W28' else r.BED28, own, to, ln*wide*(64-bed), ', '.join(hit) or 'tidak ada', ', '.join(tight) or 'tidak ada', round(near[0], 1), near[1]])
    return out
def river(flow): q = np.zeros(c.NS); q[-1] = max(flow, .01); y, _ = c.profile(q); return {k: float(y[c.station(z)]) for k, z in Z.items()}
def line(q, wide, bed, length, down, n=MANN, step=5.):
    """Level at the upper end of a channel for a steady flow q, from the energy equation with velocity head, going upstream in short steps."""
    y = max(down, bed+.05); E = lambda a: a+(q/(wide*(a-bed)))**2/(2*G); S = lambda a: (q*n/(wide*(a-bed)*(wide*(a-bed)/(wide+2*(a-bed)))**(2/3)))**2
    for _ in range(int(length/step)):
        lo, hi = y-.02, y+.5; t = E(y)+step*S(y)/2
        for _ in range(30):
            m = (lo+hi)/2
            if E(m)-step*S(m)/2 > t: hi = m
            else: lo = m
        y = (lo+hi)/2
    return y
def drain(level, k, down):
    """Flow out of a meadow through its sill and its channel to the river: sill flow (with drowning) that the channel can carry to the river level."""
    if level <= max(r.SILL, down): return 0., down
    lo, hi = 0., 60.
    for _ in range(22):
        q = (lo+hi)/2; up = line(q, ROUTE[k][1], ROUTE[k][2], w.length(ROUTE[k][0]), down, step=60.); a = level-r.SILL; b = max(0, up-r.SILL); cap = 0 if up >= level else 1.7*ROUTE[k][1]*a**1.5*max(0, 1-(b/a)**1.5)**.385
        if q > cap: hi = q
        else: lo = q
    return lo, line(lo, ROUTE[k][1], ROUTE[k][2], w.length(ROUTE[k][0]), down, step=60.)
def joint(h3, h2):
    """Flow in W28 on the meadow floor, from west to east; Manning over its whole length."""
    d = (h3+h2)/2-r.BED28; A = r.WIDE28*max(d, .02); K = A*(A/(r.WIDE28+2*max(d, .02)))**(2/3)/MANN/math.sqrt(w.length(r.W28)); x = h3-h2; return math.copysign(K*math.sqrt(abs(x)), x)
def empty(t1, t2, t3, flow, days=12, w28=True, dt=300.):
    """The river has gone back to its own flow. Returns hours and volumes; every m3 is booked at each section."""
    y = river(flow); T = {'T1': t1, 'T2': t2, 'T3': t3}; A = {'T1': r.A(r.v.AFTER['south']), 'T2': r.A(r.EAST), 'T3': r.A(r.WEST)}; V = dict(W24=0., W27=0., W28=0.); start = {k: A[k]*T[k] for k in T}; done = {}; first = {}; hist = []; tab = {k: [(z, drain(z, k, y[k])[0]) for z in np.linspace(r.SILL, 64, 41)] for k in Z}; Q = lambda k, z: float(np.interp(z, *zip(*tab[k])))
    for i in range(int(days*86400/dt)):
        q24, q27, q28 = Q('W24', T['T1']), Q('W27', T['T2']), max(min(joint(T['T3'], T['T2']), abs(T['T3']-T['T2'])*A['T2']*.2/dt), -abs(T['T3']-T['T2'])*A['T2']*.2/dt) if w28 else 0.; first = first or dict(W24=q24, W27=q27); T['T1'] -= q24*dt/A['T1']; T['T2'] += (q28-q27)*dt/A['T2']; T['T3'] -= q28*dt/A['T3']; V['W24'] += q24*dt; V['W27'] += q27*dt; V['W28'] += q28*dt; h = (i+1)*dt/3600; first['W28'] = max(first.get('W28', 0), q28)
        for k in T:
            if k not in done and T[k] <= 62.1: done[k] = round(h, 1)
        if i % 12 == 11: hist.append((round(h), *[round(T[k], 3) for k in T]))
    book = sum(start.values())-sum(A[k]*T[k] for k in T)-V['W24']-V['W27']; return dict(river_W24=round(y['W24'], 2), river_W27=round(y['W27'], 2), first={k: round(q, 1) for k, q in first.items()}, hours_to_62_1=done, end={k: round(T[k], 2) for k in T}, volume_Mm3={k: round(q/1e6, 3) for k, q in V.items()}, left_above_floor_Mm3=round(sum(A[k]*(T[k]-60) for k in T)/1e6, 2), lost_m3=round(book), hist=hist)
def carries(k, level, down):
    """The steady picture of one drain: flow, level at its head, fall and mean speed."""
    q, up = drain(level, k, down); l, wide, bed, *_ = ROUTE[k]; ln = w.length(l); full = c.v.r and wide*(up-bed); return dict(flow=round(q, 1), head=round(up, 3), fall_mm=round((up-down)*1000), slope_mm_per_km=round((up-down)/ln*1e6), speed=round(q/max(full, 1e-9), 3), sill_drop=round(level-up, 3))
def limit(level):
    """Largest own flow of the river at which W27 still lets the northern meadows fall by 5 cm."""
    lo, hi = 0., 400.
    for _ in range(18):
        m = (lo+hi)/2
        if river(m)['W27'] > level-.05: hi = m
        else: lo = m
    return round(lo)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); [print(x) for x in geometry()]
    for q in (0, 75): y = river(q); print('sungai', q, 'W24', carries('W24', 62.65, y['W24']), 'W27', carries('W27', 62.34, y['W27']))
    for q in (0, 30, 75, 100, 150): e = empty(62.65, 62.34, 62.34, q); e.pop('hist'); print(q, e)
    e = empty(62.65, 62.34, 62.34, 0, w28=False); e.pop('hist'); print('tanpa W28', e); print('batas debit sungai agar W27 bekerja', limit(62.34), limit(63.))
