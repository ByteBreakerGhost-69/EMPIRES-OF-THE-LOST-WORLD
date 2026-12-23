#!/usr/bin/env python3
"""ADR-007 reconciliation (PROPOSED): solves flow from level differences. Directions and discharges are results here, not inputs.
Channels use Manning, weirs the broad-crested formula with submergence, river gates open one way only. 1 block = 1 m. Inflow, losses and roughness are ASSUMPTIONS. Usage: gravity_network.py [--out FOLDER]"""
import csv, math, sys
from pathlib import Path
import numpy as np
import water_network as w
EPS = 1e-4                                                                # level differences below 0.1 mm are treated as linear, which keeps the solver stable
G, MANN, LOSS, FEED = 9.81, .025, .007/86400, 2.0                          # evaporation 5 mm + seepage 2 mm a day; assumed inflow m3/s
NODES = ['R1', 'J1', 'S1', 'S2', 'S3', 'L1', 'L2', 'L3', 'MW', 'IG', 'ME', 'J2', 'J3', 'JY', 'J4', 'G1', 'J5', 'J6', 'J7', 'J8', 'B1', 'J9', 'JN']; IX = {k: i for i, k in enumerate(NODES)}; NR = len(NODES)
NAME = {'R1': 'Reservoir Barat Laut', 'J1': 'Pintu air barat laut', 'S1': 'Jishuitan', 'S2': 'Houhai', 'S3': 'Qianhai', 'L1': 'Beihai', 'L2': 'Zhonghai', 'L3': 'Nanhai', 'MW': 'Moat istana, sisi barat', 'IG': 'Air Emas Dalam', 'ME': 'Moat istana, sisi timur', 'J2': 'Air Emas Luar, hulu', 'J3': 'Air Emas Luar, hilir', 'JY': 'Yuhe, hulu', 'J4': 'Yuhe hilir dan kanal buangan utama', 'G1': 'Lingkar Taman Timur', 'J5': 'Moat kota barat dan selatan', 'J6': 'Moat kota utara dan timur', 'J7': 'Drainase selatan, barat', 'J8': 'Drainase selatan, timur', 'B1': 'Kolam pengendap selatan', 'J9': 'Irigasi selatan', 'JN': 'Irigasi utara'}
# edge: id, from, to, length, width, planned flow, fixed weir (stays in a flood), river gate
L = lambda *k: sum(w.length(w.CH[i]['line']) for i in k); W = lambda k: w.CH[k]['width']
E = [('W02', 'R1', 'J1', L('W02'), 13, 1.4, 1, 0), ('W03', 'J1', 'S1', L('W03'), 13, 0, 0, 0), ('W04', 'S1', 'S2', L('W04'), 13, 0, 0, 0), ('W05', 'S2', 'S3', L('W05'), 13, 0, 0, 0), ('W06', 'S3', 'L1', L('W06'), 13, .55, 1, 0), ('W07', 'L1', 'L2', L('W07'), 13, 0, 0, 0), ('W08', 'L2', 'L3', L('W08'), 9, 0, 0, 0), ('W09', 'L1', 'MW', L('W09'), 13, .25, 0, 0),
 ('W10', 'MW', 'IG', L('W10')/2, 9, .08, 0, 0), ('W10b', 'IG', 'ME', L('W10')/2, 9, 0, 0, 0), ('X1', 'MW', 'ME', 30, 13, .05, 0, 0), ('W11', 'MW', 'J2', L('W11'), 9, .08, 0, 0), ('W12', 'ME', 'J3', L('W12'), 13, .1, 0, 0), ('W13', 'L3', 'J2', L('W13'), 13, .25, 0, 0), ('W14', 'J2', 'J3', L('W14'), 21, 0, 0, 0), ('W15', 'S3', 'JY', 3059+390, 13, .3, 1, 0), ('W15b', 'JY', 'J4', L('W15')-3449, 13, .2, 0, 0), ('W16', 'J3', 'J4', L('W16'), 21, 0, 0, 0), ('W17', 'J4', 'RIV', L('W17'), 29, .7, 0, 1),
 ('G01', 'JY', 'G1', L('G01')+500, 9, 0, 0, 0), ('G02', 'G1', 'J4', L('G02')+400, 9, .07, 0, 0), ('W18', 'J1', 'J5', L('W18'), 21, .2, 1, 0), ('W19', 'J1', 'J6', L('W19'), 21, .25, 1, 0), ('W20', 'J5', 'J6', L('W20'), 21, 0, 0, 0), ('W21', 'J6', 'RIV', L('W21'), 29, .35, 0, 1), ('D03', 'J7', 'J8', L('D03'), 21, 0, 0, 0), ('D04', 'J8', 'B1', L('D04'), 21, 0, 0, 0), ('D05', 'B1', 'RIV', L('D05'), 29, .2, 0, 1),
 ('I01', 'R1', 'JN', 740, 9, .2, 1, 0), ('I1b', 'JN', 'RIV', L('I01')-740, 9, .18, 0, 1), ('I02', 'R1', 'J9', L('I02'), 9, .35, 1, 0), ('I03', 'J9', 'RIV', L('I03'), 9, .3, 0, 1), ('W22', 'J6', 'J8', 1853, 21, 0, 1, 1)]
SPILL = {'line': [(4508, 5560), (4508, 7300), (4395, 7300)], 'width': 21, 'crest': 62.6, 'bed': 57}      # proposed emergency overflow from the city moat to the south basin, only used in a flood
EID = [e[0] for e in E]; SOURCES = {'R1': FEED, 'J7': .1, 'J8': .1}         # clean inflow, and assumed dirty water of the Outer City
def storage():
    a, c = w.areas(); s = {k: 0. for k in NODES}; [s.__setitem__(k, a[k]) for k in ('R1', 'S1', 'S2', 'S3', 'L1', 'L2', 'L3', 'G1', 'B1')]; s['MW'] = s['ME'] = a['MO']/2; own = {'W02': 'J1', 'W03': 'J1', 'W04': 'S1', 'W05': 'S2', 'W06': 'L1', 'W07': 'L2', 'W08': 'L3', 'W09': 'MW', 'W10': 'IG', 'W11': 'J2', 'W12': 'J3', 'W13': 'J2', 'W14': 'J3', 'W15': 'JY', 'W16': 'J4', 'W17': 'J4', 'W18': 'J5', 'W19': 'J6', 'W20': 'J5', 'W21': 'J6', 'D01': 'J7', 'D06': 'J7', 'D02': 'J8', 'D03': 'J8', 'D04': 'J8', 'D05': 'B1', 'I01': 'JN', 'I02': 'J9', 'I03': 'J9', 'G01': 'G1', 'G02': 'G1'}
    for k, n_ in own.items(): s[n_] += c[k]
    s['JN'] = max(s['JN'], 9*L('I01')); return np.array([s[k] for k in NODES]), own
AREA, OWN = storage()
UP, LAKE = ('J1', 'S1', 'S2', 'S3'), ('L1', 'L2', 'L3')
def levels(r1, up, lake, mw, me, gold, city, dirty, irr, yuhe): t = dict.fromkeys(NODES, gold); t.update(JY=yuhe, G1=yuhe, IG=me, R1=r1, MW=mw, ME=me, J5=city, J6=city, J7=dirty, J8=dirty, B1=dirty, J9=irr, JN=irr); [t.__setitem__(k, up) for k in UP]; [t.__setitem__(k, lake) for k in LAKE]; return t
# four systems: normal operating level of every body, and the river
SYS = {'A': ('Satu muka air Y 62', levels(63, 62, 62, 62, 62, 62, 62, 62, 62, 62), 62.), 'B': ('Dua tingkat, 63 dan 62', levels(64, 63, 62, 62, 62, 62, 62, 62, 62, 62), 62.), 'C': ('Dua tingkat dengan ambang bertahap', levels(64, 63, 62.5, 62.3, 62.2, 62.1, 62.1, 62.1, 62.1, 62.2), 62.), 'D': ('Tingkat penuh, sungai diturunkan ke Y 61', levels(64, 63, 62, 61.9, 61.75, 61.5, 61.5, 61.25, 61.2, 61.75), 61.)}
class Net:
    def __init__(s, key, river=None, shut=('W22',), stuck=False, choke=1.):
        """stuck: True for every one-way gate, or the names of the gates that hang open. choke: share of the river gates that is still free."""
        s.key, (s.label, s.t, s.river0) = key, SYS[key]; s.river = s.river0 if river is None else river; s.shut, s.stuck, s.flood = set(shut), stuck, False; s.a = np.array([IX[e[1]] for e in E]); s.b = np.array([IX.get(e[2], NR) for e in E]); s.len, s.wid, s.q0 = (np.array([e[i] for e in E], float) for i in (3, 4, 5)); s.fix = np.array([e[6] for e in E], bool); s.riv = np.array([e[7] for e in E], bool); s.t0 = np.array([s.t[k] for k in NODES]+[s.river0]); s.crest = np.full(len(E), -np.inf); s.bed = np.array([57 if e[0] == 'W22' else w.CH[{'X1': 'W09', 'I1b': 'I01', 'W15b': 'W15', 'W10b': 'W10'}.get(e[0], e[0])]['bed'] for e in E], float)+np.array([(-1 if e[1] in UP and e[2] in UP and key == 'A' else -1 if key == 'D' and e[1] in ('J2', 'J3', 'J4', 'J5', 'J6', 'J7', 'J8', 'B1', 'JN', 'J9') else 0) for e in E])
        for i, e in enumerate(E):
            if e[5] and s.t0[s.a[i]] > s.t0[s.b[i]]+1e-6: s.crest[i] = s.t0[s.a[i]]-(e[5]/(1.7*e[4]))**(2/3)
        s.crest[EID.index('W22')] = SPILL['crest']; s.open = np.array([(e[0] not in s.shut)*(choke if e[7] and e[0] != 'W22' else 1.) for e in E], float); s.oneway = s.riv & ~np.array([stuck is True or (bool(stuck) and e[0] in stuck) for e in E])
    def flow(s, h, river):
        H = np.append(h, river); ha, hb = H[s.a], H[s.b]; d = ha-hb; crest = np.where(np.isfinite(s.crest), s.crest, 1e6); dep = np.maximum((ha+hb)/2-s.bed, .3); ar = s.wid*dep; kc = ar*(ar/(s.wid+2*dep))**(2/3)/MANN/np.sqrt(np.maximum(s.len, 5)); kg = .8*ar*math.sqrt(2*G); K = 1/np.sqrt(1/kc**2+1/kg**2); q = K*d/np.sqrt(np.abs(d)+EPS); use = np.isfinite(s.crest) & (s.fix | (not s.flood)); up = np.maximum(ha, hb)-crest; dn = np.minimum(ha, hb)-crest; r = np.clip(np.maximum(dn, 0)/np.maximum(up, 1e-9), 0, 1); qw = np.where(up > 0, 1.7*s.wid*np.maximum(up, 0)**1.5*np.maximum(1-r**1.5, 1e-9)**.385, 0)*np.sign(d); q = np.where(use, np.sign(d)*np.minimum(np.abs(qw), np.abs(q)), q)
        q = np.where(s.oneway & (q < 0), 0, q)                              # one-way gate
        return q*s.open
    def step(s, h0, inflow, dt, river, deep=0):
        """One implicit step. Newton with a line search; res is the worst water balance error of any body in m3/s."""
        h, n, m = h0.copy(), NR, s.b < NR
        def left(h): q = s.flow(h, river); f = AREA*(h-h0)/dt-inflow+AREA*LOSS; np.add.at(f, s.a, q); np.add.at(f, s.b[m], -q[m]); return q, f
        q, f = left(h)
        for it in range(60):
            if np.abs(f).max() < 1e-6: break
            J = np.diag(AREA/dt); H = np.append(h, river)
            for side, ix in ((0, s.a), (1, s.b)): dq = (s._edge(H, side, 1e-8)-q)/1e-8; ok = ix < n; np.add.at(J, (s.a[ok], ix[ok]), dq[ok]); k = ok & m; np.add.at(J, (s.b[k], ix[k]), -dq[k])
            dh = np.linalg.solve(J, -f); a, now = 1., (f*f).sum()
            while True:
                q2, f2 = left(h+a*dh)
                if (f2*f2).sum() < now or a < 1e-4: break
                a /= 2
            h, q, f = h+a*dh, q2, f2
        s.res = float(np.abs(f).max())
        if s.res > 1e-4 and deep < 4: return s.step(s.step(h0, inflow, dt/2, river, deep+1), inflow, dt/2, river, deep+1)      # no convergence: halve the step
        s.worst = max(getattr(s, 'worst', 0.), s.res); return h
    def _edge(s, H, side, e):
        A, B = H[s.a].copy(), H[s.b].copy(); (A if side == 0 else B).__iadd__(e); a, b = s.a, s.b; big = np.concatenate([A, B]); s.a, s.b = np.arange(len(E)), np.arange(len(E))+len(E)
        try: return s.flow(big[:-1], big[-1])
        finally: s.a, s.b = a, b
    def base(s): f = np.zeros(NR); [f.__setitem__(IX[k], v) for k, v in SOURCES.items()]; return f
    def steady(s, scale=1.):
        h = s.t0[:-1].copy()
        for dt in [600]*8+[3600]*10+[86400]*20+[864000]*60: h = s.step(h, s.base()*scale, dt, s.river)
        return h
_P = {}
def proof(key, scale=1.):
    if (key, scale) not in _P: _P[key, scale] = _proof(key, scale)
    return _P[key, scale]
def _proof(key, scale=1.):
    n = Net(key); h = n.steady(scale); q = n.flow(h, n.river); H = np.append(h, n.river); rows = []
    for i, e in enumerate(E):
        ar = n.wid[i]*max(.3, (H[n.a[i]]+H[n.b[i]])/2-n.bed[i]); v = abs(q[i])/ar*1000; rows.append([e[0], e[1], e[2], round(H[n.a[i]], 4), round(H[n.b[i]], 4), round((H[n.a[i]]-H[n.b[i]])*1000, 2), round(q[i], 4), round(v, 2), 'cadangan banjir' if e[0] == 'W22' else 'sesuai' if q[i] > 1e-4 else 'BERBALIK' if q[i] < -1e-4 else 'DIAM'])
    out = sum(q[i] for i in range(len(E)) if n.b[i] == NR); ins = sum(SOURCES.values())*scale; return n, h, rows, ins, out, float((AREA*LOSS).sum())
def summary():
    r = []
    for k in SYS:
        n, h, rows, ins, out, ls = proof(k); r.append([k, SYS[k][0], sum(x[8] == 'sesuai' for x in rows), sum(x[8] == 'BERBALIK' for x in rows), sum(x[8] == 'DIAM' for x in rows), round(out, 3), round(ls, 3), round((ins-out-ls)*1000, 3), round(h[IX['MW']]-n.river, 3), round(h[IX['J4']]-n.river, 4), round(abs(next(x for x in rows if x[0] == 'W10')[6])*1000, 1)])
    return r
def rising():
    """River rise that stops gravity outflow of the main outfall, and flow left at a rise of 5 and 25 cm."""
    r = []
    for k in SYS:
        n = Net(k); h = n.steady(); m = h[IX['MW']]-n.river0, h[IX['J4']]-n.river0; r.append([k, *[round(x, 3) for x in m]])
    return r
def rating():
    """Capacity of each river outfall with the gate fully open: m3/s for a level in the city against the river."""
    r = []
    for k in ('W17', 'W21', 'D05'):
        n = Net('C'); i = EID.index(k); n.flood = True
        for d in (.05, .1, .25, .5, 1.): h = n.t0[:-1].copy(); h[n.a[i]] = 62+d; r.append([k, 62+d, 62., round(float(n.flow(h, 62.)[i]), 1)])
    return r
def turnover(key):
    n, h, rows, *_ = proof(key); r = []
    for k in NODES:
        thru = sum(abs(x[6]) for x in rows if (x[2] == k and x[6] > 0) or (x[1] == k and x[6] < 0))+SOURCES.get(k, 0); bed = 56 if k == 'B1' else 58 if k in UP else 57; r.append([k, NAME[k], round(AREA[IX[k]]), round(AREA[IX[k]]*(h[IX[k]]-bed)), round(thru, 3), round(AREA[IX[k]]*(h[IX[k]]-bed)/max(thru, 1e-9)/86400) if thru > 1e-4 else 'tidak terhingga'])
    return r
# ---------------------------------------------------------------- the river
def backwater(q, down, rough=.03, width=31, bed=56., total=9014, step=50, slope=0.):
    """Level along the river, computed upstream from a fixed level at the south end (standard step by slope)."""
    y, z, out = down, bed, [(0, down)]
    for i in range(int(total/step)):
        d = y-z; A = width*d; R = A/(width+2*d); sf = (q*rough/(A*R**(2/3)))**2; fr = q*q*width/(G*A**3); z += slope*step; y += (sf-0*fr)/(1-min(fr, .9))*step if slope == 0 else sf*step; out.append(((i+1)*step, y))
    return out
def main():
    print('storage area', dict(zip(NODES, AREA.round()))); print('system | as designed | reversed | still | out m3/s | losses | balance error l/s | moat above river | main canal above river | inner Golden Water l/s'); [print('  ', r) for r in summary()]
    for k in SYS: print(k, 'not as designed:', [(x[0], x[6], x[8]) for x in proof(k)[2] if x[8] != 'sesuai'])
    print('C in detail'); [print('  ', r) for r in proof('C')[2]]; print('turnover C'); [print('  ', r) for r in turnover('C')]; print('rating', rating()); print('river upstream level for flow, south end at 62:', [(q, round(backwater(q, 62.)[-1][1], 3)) for q in (10, 25, 50, 100, 150, 200, 300)])
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
