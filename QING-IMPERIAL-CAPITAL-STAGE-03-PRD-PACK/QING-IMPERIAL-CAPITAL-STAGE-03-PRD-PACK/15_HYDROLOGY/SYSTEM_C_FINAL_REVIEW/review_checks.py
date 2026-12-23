#!/usr/bin/env python3
"""ADR-007 final review (PROPOSED): normal state, places reached by the water, recovery after the storm, and the water states of the Jingshan walls.
Reads project data and simulation results; changes neither. All flows and soils are ASSUMPTIONS."""
import json, math, sys
from pathlib import Path
import numpy as np
import failures as x
v, g, w, f = x.v, x.g, x.w, x.f; sys.path.insert(0, str(w.S3/'14_NORTH_AXIS'))
import wall_revision as wr
LIMIT = 63; KIND = {'W': 'kanal', 'D': 'drainase', 'I': 'irigasi', 'G': 'taman', 'X': 'pintu', 'O': 'pelimpah'}
def normal():
    """Every body and every link of the final network in normal weather."""
    n = g.Net('C', shut=v.DRY+('X3',)); h = n.steady(); q = n.flow(h, n.river); H = np.append(h, n.river); R = g.NODES+['RIV']; N = {**g.NAME, 'RIV': 'Sungai Timur'}
    bed = lambda k: 60 if k in ('T1', 'T2') else 56 if k in ('B1', 'J4') else 58 if k in g.UP+('IG',) else 57
    bodies = [[k, N[k], round(float(h[i]), 2), bed(k), round(float(g.AREA[i])), ' '.join(e[0] for e in g.E if e[2] == k and e[0] != 'X3'), ' '.join(e[0] for e in g.E if e[1] == k and e[0] != 'X3'), 'kering saat normal' if k in ('T1', 'T2') else 'mengalir'] for i, k in enumerate(g.NODES)]; links = []
    for i, e in enumerate(g.E):
        if e[0] == 'X3': continue                                          # only tested, not part of the design
        dry = e[0] in v.DRY; links.append([e[0], N[e[1]], N[e[2]], int(n.wid[i]), round(n.len[i]), round(float(n.crest[i]), 2) if np.isfinite(n.crest[i]) else '', round(float(H[n.a[i]]), 2), round(float(H[n.b[i]]), 2), round(float(q[i])*1000), 'satu arah' if n.oneway[i] else 'dua arah', 'hanya saat banjir' if dry else 'normal', 'kering' if dry else 'searah' if q[i] > 1e-4 else 'PERIKSA'])
    out = float(sum(q[i] for i in range(len(g.E)) if n.b[i] == g.NR)); return bodies, links, (sum(g.SOURCES.values()), out, float((g.AREA*g.LOSS).sum()))
LAND = {}
def places(npz):
    """Named buildings and gates whose surrounding ground carries more than 2 cm; floors at Y 65 stay dry as long as the ground water is below one block."""
    h = np.load(npz)['htop']; dx = 10000//h.shape[0]; M = LAND.setdefault(dx, None) or LAND.update({dx: f.land(dx)}) or LAND[dx]; out = []
    for k, b in w.fixed().items():
        m = (M['X'] > b[0]-30) & (M['X'] < b[1]+30) & (M['Z'] > b[2]-30) & (M['Z'] < b[3]+30); d = float(h[m].max()) if m.any() else 0.
        if d > .02: out.append((k, round(d*100, 1)))
    return sorted(out, key=lambda p: -p[1])
def recovery(d):
    """Hours after the end of the run until the moat falls under Y 63 and to within 10 cm of normal, and until the meadows stand at the sill of their outlets. The river falls to Y 62 in 24 hours, every gate works again."""
    n = g.Net('D' if d.get('system') == 'D' else 'C', shut=('X3',)); n.flood = True; h = np.array([d['end'][k] for k in g.NODES]); r0 = 64.3 if d['inputs'].get('river') == 64.3 else 64. if d['inputs'].get('river') == 64 else 63. if d['inputs'].get('river') == 63 else 62.; ix = g.IX; moat = lambda h: max(h[ix['MW']], h[ix['ME']]); out = [None, None, None]
    for i in range(6*24*12):
        t = i/6; done = (moat(h) < LIMIT, moat(h) < 62.4, max(h[ix['T1']], h[ix['T2']]) < 62.1); out = [t if o is None and c else o for o, c in zip(out, done)]
        if None not in out: break
        h = n.step(h, n.base(), 600, max(62., r0-(r0-62)*t/24))
    below = sum(float(g.AREA[ix[k]])*(min(62.02, max(h[ix[k]], 60))-60) for k in ('T1', 'T2')); return [round(o, 1) if o is not None else 'lebih dari 12 hari' for o in out]+[round(below/1e6, 2)]
def row(d, F):
    t = d['top']; moat = max(t['MW'], t['ME']); q = d['qmax']; hi = [k for k in g.NODES if t[k] > LIMIT+.005 and k not in ('R1', *g.UP)]; over = [k for k in g.NODES if t[k] >= 63.995 and k not in ('R1',)]; room = sum(float(g.AREA[g.IX[k]])*max(0, LIMIT-t[k]) for k in ('T1', 'T2'))/1e6; way = [b for a, b in (('W26', 'utara'), ('W22', 'timur'), ('W25', 'barat')) if q[a] > .5]; k_ = d['inputs']; cut = 'X2' in k_.get('off', ()) or 'X2' in (k_.get('timed') or {}); rv = d.get('river_model') or {}; spill = rv.get('spill_Mm3', 0); pl = places(Path(F)/f"{d['id']}.npz"); hrs = max(d['over63']['MW'], d['over63']['ME']); z = d['zones']; rec = recovery(d)
    return [d['id'], d['label'], round(moat, 2), round(t['L1'], 2), round(LIMIT-moat, 2), 'TIDAK SAH, sungai meluap' if spill > .005 else 'TIDAK, tanggul reservoir Y 66 terlewati' if t['R1'] > 66 else 'ya' if max(moat, t['L1']) <= 63.005 else 'TIDAK', hrs, 'terbuka' if hrs == 0 else 'tertutup', ' '.join(hi) or '-', ' '.join(over) or '-', *[z[k][0] for k in f.ZONES], round(d['peak']*100, 1), len(pl), '; '.join(f'{a} {b}' for a, b in pl[:4]) or '-', ('lewat X3 yang hanya diuji' if k_.get('x3') else 'terputus sebagian waktu' if k_.get('timed') else 'terputus dari istana') if cut else ', '.join(way) or ('TIDAK ADA, semuanya gagal' if 'W22' in k_.get('off', ()) else 'tidak diperlukan'), round(room, 2), *rec, f"{abs(d['error']):.0e}", rv.get('own_flow', ''), rv.get('peak_flow', ''), rv.get('highest', ''), rv.get('mouths', {}).get('W17', ''), rv.get('spill_Mm3', '')]
HEAD = ['id', 'scenario', 'moat_max', 'lakes_max', 'reserve_to_63', 'limit_63_kept', 'hours_moat_above_63', 'jingshan_outlet', 'bodies_above_63', 'bodies_at_ground_64', 'wet_forbidden_city_pct', 'wet_imperial_city_pct', 'wet_inner_city_pct', 'wet_outer_city_pct', 'wet_expansion_pct', 'deepest_ground_cm', 'named_places_wet', 'worst_places_cm', 'relief_routes_carrying_water', 'meadow_room_left_Mm3', 'hours_to_63', 'hours_to_near_normal', 'hours_meadows_to_outlet', 'water_below_outlet_Mm3', 'balance_error', 'river_own_flow_m3s', 'river_peak_flow_m3s', 'river_highest_y', 'river_y_at_W17', 'river_spill_Mm3']
WALL = [('Drainase bekerja, badai rancangan', 0., 62.69, 'terganggu'), ('Drainase bekerja, hujan 6 jam', 0., 63.19, 'terganggu'), ('Setengah tersumbat, kedua petak utara gagal', .5, 63.27, 'ekstrem'), ('Jenuh penuh, moat Y 63,27', 1., 63.27, 'ekstrem'), ('Jenuh penuh, moat Y 64', 1., 64., 'ekstrem')]
def walls():
    out = []
    for nm, sh, m, c in WALL:
        for k, d in wr.NEW.items():
            for phi in (30, 28): r = wr.check(d, (nm, sh, m, c), phi); out.append([nm, m, c, k, phi, *(round(r[a], 2) for a in ('slide', 'turn', 'bear')), 'memenuhi' if r['outside'] and r['inside'] else 'TIDAK'])
    return out
def load(F): return [json.load(open(p, encoding='utf-8')) for p in sorted(Path(F).glob('*.json'))]
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); b, l, s = normal(); print(len(b), 'badan air', len(l), 'ruas', s, [r for r in l if r[-1] == 'PERIKSA']); print(*walls(), sep='\n')
    if len(sys.argv) > 1: [print(*row(d, sys.argv[1]), sep=' | ') for d in load(sys.argv[1]) if d['id'] in ('M02', 'M09', 'M14', 'M18', 'M22')]
