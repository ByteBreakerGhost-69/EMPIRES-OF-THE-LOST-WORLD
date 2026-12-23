#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): flood relief added to System C. Loads the unchanged network of the earlier studies and adds, in memory only:
a gate between the main canal and the city moat (X2), a wider emergency overflow in the east (W22), a second one in the west (W25),
an inlet (W23) to a dry flood meadow (T1), a spill from the irrigation canal into it (I04), its outlet (W24), and three fixed overflow sills to the river that need no gate (O1, O2, O3) but let nothing back in. Places no block; 1 block = 1 m; all flows are ASSUMPTIONS."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import water_network as w, gravity_network as g, flood_ground as f
FIELD = dict(box=(1250, 2400, 7420, 8700), floor=60.)                      # dry meadow, floor on the lowest ordinary ground level of the project, 2 above the reference water table
INLET = dict(line=[(1850, 7300), (1850, 7420)], width=101, crest=62.2); WIDE = 41; CREST22 = 62.2; X2W = 21
SILL = {'O1': ('J4', 101, 62.45, (4640, 4503)), 'O2': ('J6', 61, 62.45, (4650, 5560)), 'O3': ('B1', 61, 62.45, (4660, 7620))}      # node, length of sill, level of sill, place
WEST = dict(line=[(540, 5560), (540, 7300)], width=41, crest=62.2)         # second emergency overflow, west side, joins the existing southern collector D06
FARM = dict(line=[(1200, 7900), (1250, 7900)], width=21, crest=62.4)       # the irrigation canal spills into the meadow beside it
NEW = [('X2', 'J4', 'J6', 60, 21), ('W25', 'J5', 'J7', 1740+1310, 41), ('I04', 'J9', 'T1', 60, 21), ('W23', 'J7', 'T1', 120, INLET['width']), ('W24', 'T1', 'RIV', 2350, 21)]+[(k, v[0], 'RIV', 40, v[1]) for k, v in SILL.items()]
RELIEF = ('X2', 'W22', 'W23', 'W24', 'W25', 'I04', 'O1', 'O2', 'O3')         # closed or dry in normal weather
LINK_BED = {'X2': 57, 'W25': 57, 'I04': 57, 'W24': 58, 'O1': 57, 'O2': 57, 'O3': 57}
def apply(box=None, floor=None):
    """Extend the network module of this process. Without the new works switched on the results stay those of System C."""
    if 'T1' in g.NODES: return
    b = box or FIELD['box']; FIELD['box'] = b; FIELD['floor'] = floor or FIELD['floor']; g.NODES.append('T1'); g.NR += 1; g.IX.update({'T1': len(g.NODES)-1}); g.NAME['T1'] = 'Padang tahan banjir'; g.AREA = np.append(g.AREA, float((b[1]-b[0])*(b[3]-b[2]))); g.LOSS = np.append(np.full(g.NR-1, .007/86400), 0.)
    for k, (nm, lv, r) in list(g.SYS.items()): lv['T1'] = FIELD['floor']
    for i, e in enumerate(g.E):
        if e[0] == 'W22': g.E[i] = e[:4]+(WIDE,)+e[5:]
    g.E += [(k, a, b_, ln, wd, 0, 1, 1) for k, a, b_, ln, wd in NEW]; g.EID[:] = [e[0] for e in g.E]; w.BASINS['T1'] = ('Padang tahan banjir', b, 60, 60, w.EXP, 'Kering; terisi hanya saat banjir'); w.CH['W23'] = dict(zip(w.KEYS, ('W23', 'Masukan padang tahan banjir', 'J7', 'T1', INLET['line'], INLET['width'], w.POOL, w.BED, 'buangan terolah', w.EXP))); g.OWN['W23'] = 'J7'; w.CH['W25'] = dict(zip(w.KEYS, ('W25', 'Jalur limpasan darurat barat', 'J5', 'J7', WEST['line'], WEST['width'], w.POOL, w.BED, 'buangan terolah', w.EXP))); g.OWN['W25'] = 'J7'; w.CH['W22'] = dict(zip(w.KEYS, ('W22', 'Jalur limpasan darurat timur', 'J6', 'J8', g.SPILL['line'], WIDE, w.POOL, w.BED, 'buangan terolah', w.EXP))); g.OWN['W22'] = 'J8'; g._P.clear(); old = g.Net.__init__
    def init(s, key, river=None, shut=RELIEF, stuck=False, choke=1.):
        have = {k: w.CH[k] for k in LINK_BED if k in w.CH}; w.CH.update({k: {'bed': v} for k, v in LINK_BED.items()})             # only while the network is built, so the maps never see these short links
        try: old(s, key, river, shut, stuck, choke)
        finally: [w.CH.pop(k) for k in LINK_BED]; w.CH.update(have)
        for i, e in enumerate(g.E):
            if e[0] == 'X2': s.fix[i] = False; s.oneway[i] = False
            if e[0] == 'W22': s.crest[i] = CREST22; s.wid[i] = WIDE
            if e[0] == 'X2': s.wid[i] = X2W
            if e[0] == 'W25': s.crest[i] = WEST['crest']; s.wid[i] = WEST['width']
            if e[0] == 'W23': s.wid[i] = INLET['width']
            if e[0] == 'I04': s.crest[i] = FARM['crest']
            if e[0] == 'W23': s.crest[i] = INLET['crest']
            if e[0] == 'W24': s.crest[i] = 62.02
            if e[0] in SILL: s.crest[i] = SILL[e[0]][2]
        s.open = np.array([(e[0] not in s.shut)*(choke if e[0] in ('W17', 'W21', 'D05', 'I1b', 'I03', 'W24') else 1.) for e in g.E], float)
    g.Net.__init__ = init
RIVER_GATES = ('W17', 'W21', 'D05', 'I1b', 'I03', 'W24')
def case(mm, hours=24, river=None, rise=None, shut=False, field=True, sills=True, link=True, start_field=None, key='C', west=True, east=True, **k):
    """One storm with the relief works switched on or off one by one. shut closes every river gate; the fixed sills have no gate to close."""
    off = (RIVER_GATES if shut else ('W24',))+(() if field else ('W23',))+(() if sills else tuple(SILL))+(() if link else ('X2',))+(() if west else ('W25',))+(() if east else ('W22',)); real = g.Net
    class N(real):
        def __init__(s, kk, r=None, shut_=(), stuck=False, choke=1.): real.__init__(s, kk, r, off, stuck, choke)
    g.Net = N; lv = g.SYS[key][1]; keep = lv['T1']; lv['T1'] = start_field if start_field is not None else FIELD['floor']
    try: return f.run(key, mm, hours, river=river, rise=rise, spill=True, **k)
    finally: g.Net = real; lv['T1'] = keep
apply()
