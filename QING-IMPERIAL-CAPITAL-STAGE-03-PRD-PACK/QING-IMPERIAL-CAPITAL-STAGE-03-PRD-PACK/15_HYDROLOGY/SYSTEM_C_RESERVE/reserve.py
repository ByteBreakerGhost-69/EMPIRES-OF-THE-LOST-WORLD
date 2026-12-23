#!/usr/bin/env python3
"""ADR-007 study (PROPOSED), System C with an enlarged flood reserve. Builds on SYSTEM_C_FLOOD_RELIEF in memory only and leaves its results as they are.
Changes: the west route moves off the canonical ring road, a second dry meadow lies in the north beside the city moat and the irrigation canal,
the reservoir gets a fixed overflow, and each river mouth is split into bays with a backup gate. Places no block; 1 block = 1 m; flows are ASSUMPTIONS."""
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'SYSTEM_C_FLOOD_RELIEF'))
import relief as r
g, w, f = r.g, r.w, r.f; ROOT = w.ROOT
BEFORE = dict(name='sebelum', south=(1250, 2400, 7420, 8700), north=None, east=41, west=41, inlet=101, collector=21, north_inlet=0, crest=62.2, moat=21, x2=21)
AFTER = dict(name='sesudah', south=(1250, 2400, 7420, 8100), north=((3320, 4440, 715, 1325), (1900, 3060, 715, 1325)), east=21, west=21, inlet=61, collector=21, north_inlet=101, crest=62.2, moat=21, x2=21)      # chosen by the search in optimise.py
DESIGN = dict(BEFORE)
EASTL, WESTL = [(4508, 5560), (4513, 5560), (4513, 7300), (4395, 7300)], [(540, 5560), (480, 5560), (480, 7300)]
N_IN = ([(4000, 1352), (4000, 1325)], [(2500, 1352), (2500, 1325)]); I05 = dict(line=([(3600, 700), (3600, 715)], [(2300, 700), (2300, 715)]), width=21, crest=62.4); O4 = dict(width=9, crest=64.5)
MORE = [('W19b', 'J10', 'J6', 4208, 21, 0), ('W26', 'J10', 'T2', 40, 101, 1), ('I05', 'JN', 'T2', 40, 21, 1), ('W27', 'T2', 'RIV', 700, 21, 1), ('O4', 'R1', 'JN', 740, 9, 1)]
DRY = r.RELIEF+('W26', 'I05', 'W27', 'O4'); RIVER = r.RIVER_GATES+('W27',); LINK = {'W19b': 57, 'W26': 57, 'I05': 57, 'W27': 58, 'O4': 57}
def build():
    if 'T2' in g.NODES: return
    a = g.AREA; north = (248+3968)*21.; g.NODES += ['J10', 'T2']; g.NR += 2; g.IX.update({k: i for i, k in enumerate(g.NODES)}); g.NAME.update(J10='Moat kota utara', T2='Padang tahan banjir utara', T1='Padang tahan banjir selatan', J6='Moat kota timur'); a = np.append(a, [north, 1.]); a[g.IX['J6']] -= north; g.AREA = a; g.LOSS = np.append(g.LOSS, [.007/86400, 0.])
    for k, (nm, lv, rv) in g.SYS.items(): lv['J10'] = lv['J6']; lv['T2'] = 60.
    for i, e in enumerate(g.E):
        if e[0] == 'W19': g.E[i] = (e[0], e[1], 'J10', 4216)+e[4:]
    g.E += [(k, u, v, ln, wd, 0, fx, 1 if k != 'O4' else 0) for k, u, v, ln, wd, fx in MORE]; g.EID[:] = [e[0] for e in g.E]; g.OWN['W19'] = 'J10'; g._P.clear(); old = g.Net.__init__
    def init(s, key, river=None, shut=DRY, stuck=False, choke=1.):
        have = {k: w.CH[k] for k in LINK if k in w.CH}; w.CH.update({k: {'bed': v} for k, v in LINK.items()})
        try: old(s, key, river, shut, stuck, choke)
        finally: [w.CH.pop(k) for k in LINK]; w.CH.update(have)
        d = DESIGN
        for i, e in enumerate(g.E):
            k = e[0]
            if k == 'W19b': s.oneway[i] = False
            if k == 'X2': s.wid[i] = d['x2']
            if k in ('W19', 'W19b'): s.wid[i] = d['moat']
            if k == 'W22': s.wid[i], s.crest[i] = d['east'], d['crest']
            if k == 'W25': s.wid[i], s.crest[i] = d['west'], d['crest']; s.len[i] = 60+1740+1370
            if k == 'W23': s.wid[i], s.crest[i] = d['inlet'], d['crest']
            if k in ('D03', 'D04'): s.wid[i] = d['collector'] if k == 'D03' else 21
            if k == 'W26': s.wid[i], s.crest[i] = max(1, d['north_inlet']), d['crest']
            if k == 'I05': s.crest[i] = I05['crest']
            if k == 'W27': s.crest[i] = 62.02
            if k == 'O4': s.crest[i] = O4['crest']
        s.share = np.ones(len(g.E)); s.hang = np.zeros(len(g.E), bool); s.until, s.clock, s.next = None, 0., 0.
        if isinstance(stuck, dict):                                         # {'gate': (share of the opening that jams, hours until the backup gate is down)}
            for i, e in enumerate(g.E):
                s.oneway[i] = bool(s.riv[i]) and e[0] not in ('X2', 'W19b')
                if e[0] in stuck: s.oneway[i] = False; s.hang[i] = True; s.share[i], s.until = stuck[e[0]]
    flow = g.Net.flow; step = g.Net.step
    def flow2(s, h, river):
        q = flow(s, h, river)
        if s.until is not None: q = np.where(s.hang & (q < 0), q*s.share*(s.clock < s.until*3600), q)      # also when the whole opening hangs (share 1)
        return q
    def step2(s, h0, inflow, dt, river, deep=0):
        if deep == 0: s.clock = s.next; s.next += dt                        # the clock stands still until the flows of this step are booked
        return step(s, h0, inflow, dt, river, deep)
    g.Net.__init__, g.Net.flow, g.Net.step = init, flow2, step2
def use(d):
    """Switch the whole module to one design."""
    DESIGN.clear(); DESIGN.update(d); A = lambda b: float((b[1]-b[0])*(b[3]-b[2])); g.AREA[g.IX['T1']] = A(d['south']); g.AREA[g.IX['T2']] = sum(A(b) for b in d['north'] or ()) or 1.; w.BASINS['T1'] = ('Padang tahan banjir selatan', d['south'], 60, 60, w.EXP, 'Kering; terisi hanya saat banjir')
    [w.BASINS.pop(k, None) for k in ('T2', 'T2b')]
    for k, b in zip(('T2', 'T2b'), d['north'] or ()): w.BASINS[k] = ('Padang tahan banjir utara', b, 60, 60, w.EXP, 'Kering; terisi hanya saat banjir'); g.IX[k] = g.IX['T2']
    w.CH['W25'] = {**w.CH['W25'], 'line': WESTL, 'width': d['west']}; w.CH['W22'] = {**w.CH['W22'], 'line': EASTL, 'width': d['east']}; w.CH['W23'] = {**w.CH['W23'], 'width': d['inlet']}; g._P.clear()
def case(mm, hours=24, river=None, rise=None, shut=False, east=True, west=True, north=True, south=True, sills=True, wet=None, petak=None, jam=(), **k):
    """One storm. wet = level of water already standing in the meadows; petak = 0 or 1 when only that northern meadow works; jam = other gates that stay shut."""
    if petak is not None:
        keep = dict(DESIGN); use({**keep, 'north': (keep['north'][petak],), 'north_inlet': 51})
        try: return case(mm, hours, river, rise, shut, east, west, north, south, sills, wet, None, jam, **k)
        finally: use(keep)
    d = DESIGN; off = (RIVER if shut else ('W24', 'W27'))+(() if east else ('W22',))+(() if west else ('W25',))+(() if sills else tuple(r.SILL))+(() if south else ('W23',))+tuple(jam)+(() if north and d['north'] else ('W26', 'I05')); real = g.Net; lv = g.SYS['C'][1]
    class N(real):
        def __init__(s, kk, rv=None, shut_=(), stuck=False, choke=1.): real.__init__(s, kk, rv, off, stuck, choke)
    g.Net = N; lv['T1'] = lv['T2'] = wet or 60.
    try: return f.run('C', mm, hours, river=river, rise=rise, spill=True, **k)
    finally: g.Net = real; lv['T1'] = lv['T2'] = 60.
def digging(d):
    """Earth to dig in blocks: ground Y 64 down to the floor, one block of lining not counted. The existing collectors are 21 wide."""
    A = lambda b: (b[1]-b[0])*(b[3]-b[2]) if b else 0; L = w.length; wet = lambda ln, wd, bed: ln*wd*(64-bed); v = {'Padang selatan': A(d['south'])*4, 'Padang utara': sum(A(b) for b in d['north'] or ())*4, 'Jalur timur W22': wet(L(EASTL), d['east'], 57), 'Jalur barat W25': wet(L(WESTL), d['west'], 57)+wet(1370, max(0, d['west']-21), 57), 'Pengumpul D03 dilebarkan': wet(2545, d['collector']-21, 57), 'Masukan padang selatan W23': wet(120, d['inlet'], 57), 'Masukan padang utara W26': wet(27, d['north_inlet'], 57), 'Moat kota dilebarkan': wet(8424, d['moat']-21, 57)}; return {k: round(x) for k, x in v.items()}
build(); use(AFTER)
