#!/usr/bin/env python3
"""Systems C and D of the ADR-007 study (PROPOSED): storage, earthwork, upkeep, canonical data, bridges, walls and underground rooms side by side. Reads project data, writes nothing outside --out.
1 block = 1 m; soil, leakage and flow values are ASSUMPTIONS. Usage: impacts.py"""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import water_network as w, gravity_network as g, reconciliation as rc, wall_reaudit as wa, jingshan_hydrology as j
BED = {k: (57 if k in ('R1',) else 58 if k in g.UP else 58 if k == 'IG' else 56 if k in ('J4', 'B1') else 57) for k in g.NODES}
LOWER = ('J2', 'J3', 'J4', 'J5', 'J6', 'J7', 'J8', 'B1', 'JN', 'J9')       # beds that System D digs one block deeper
def level(s): h = g.proof(s)[1]; return {k: float(h[i]) for k, i in g.IX.items()}
GROUP = [('Reservoir Barat Laut', ('R1',), 66), ('Shichahai', ('J1', 'S1', 'S2', 'S3'), 64), ('Danau kekaisaran', g.LAKE, 64), ('Moat istana', ('MW', 'ME'), 64), ('Air Emas Dalam dan Luar', ('IG', 'J2', 'J3'), 64), ('Yuhe, Taman Timur, kanal buangan', ('JY', 'G1', 'J4'), 64), ('Moat kota', ('J5', 'J6'), 64), ('Drainase kotor dan kolam selatan', ('J7', 'J8', 'B1'), 64), ('Irigasi', ('J9', 'JN'), 64)]
def storage():
    """Thousand m3: area, water kept at the normal level, and room up to Y 63 and to the bank."""
    lv = {s: level(s) for s in 'CD'}; r = []
    for nm, ks, bank in GROUP:
        a = [(g.AREA[g.IX[k]], k) for k in ks]; row = [nm, round(sum(x for x, _ in a)/1000)]
        for s in 'CD': row += [round(sum(x*(lv[s][k]-BED[k]+(s == 'D' and k in LOWER)) for x, k in a)/1000), round(sum(x*max(0, 63-lv[s][k]) for x, k in a)/1000), round(sum(x*(bank-lv[s][k]) for x, k in a)/1000)]
        r.append(row)
    r.append(['Jumlah', *[sum(x[i] for x in r) for i in range(1, 8)]]); return r
def earthwork():
    """What System D needs on top of System C, in blocks. Banks are counted on both sides, one block of lining."""
    lines = {k: w.length(c['line']) for k, c in w.CH.items()}; extra = sum(g.AREA[g.IX[k]] for k in LOWER); ln = sum(lines[k] for k, n in g.OWN.items() if n in LOWER); river = sum(math.dist(a, b) for a, b in zip(w.RIVER, w.RIVER[1:]));
    return [('Kanal, moat kota, dan kolam selatan digali 1 blok lebih dalam', round(extra)), ('Dinding saluran lebih tinggi 1 blok, dua sisi', round(2*ln+2*(900+850))), ('Sungai Timur digali 1 blok, lebar 31', round(river*31)), ('Dinding atau tepi sungai lebih tinggi 1 blok', round(2*river))]
def drops():
    """Falls that need a stilling basin: height and speed at the foot, for each controlled step."""
    r = []
    for e in g.E:
        if e[0] == 'W22' or not e[5]: continue
        v = []
        for s in 'CD': n, h, *_ = g.proof(s); hb = n.river if e[2] == 'RIV' else h[g.IX[e[2]]]; d = float(h[g.IX[e[1]]]-hb); v += [round(d, 2), round(math.sqrt(2*9.81*max(0, d)), 1)]
        r.append([e[0], g.NAME[e[1]], g.NAME.get(e[2], 'Sungai Timur'), *v])
    return r
def bridges():
    r = []
    for b, x in zip(rc.bridges(), rc.BRIDGE): u = b[8]; r.append([b[0], b[1], b[2], b[3], b[6], b[7], u, *[round(u-level(s)[x[3]], 2) for s in 'CD']])
    return r
def underground():
    """Leak and pumping when the water outside the shell stands at the level of the canal in front of Tian'anmen; hours until the sump and then one block of the floor fill when the pumps stop."""
    r = []
    for nm, a, b, y in rc.ROOMS:
        row = [nm, y]
        for s in 'CD':
            out = level(s)['J2']
            def leak(k): return k*sum((out-(z+.5))*2*(a+b) for z in range(y, 62) if z+.5 < out)+k*(out-y)*a*b
            q = leak(1e-9)*86400; row += [round(q, 1), round(9810*q/86400*(rc.OUT_Y-(y-3))/rc.MAN, 1), 3, round(3+a*b/q)]
        r.append(row)
    return r
def walls(tops):
    """Both Jingshan walls with the moat level of each system: normal, and the highest moat of the storm runs."""
    r = []
    for s in 'CD':
        lv = level(s)
        for lab, moat, c in (('normal', lv['MW'], 'normal'), ('banjir tertinggi', tops[s], 'terganggu')):
            for nm, d in (wa.DESIGNS[0], wa.DESIGNS[-1]):
                for k, v in d.items(): x = wa.check(**v, moat=min(64, moat)); r.append([s, lab, round(moat, 2), nm, k, x['slide'], x['turn'], x['bear'], 'memenuhi' if wa.ok(x, c) else 'TIDAK'])
    return r
def canon():
    """Existing records that each system would have to change, tested against the rule in scripts/validate_pack.py. Nothing is written."""
    src = (w.ROOT/'scripts'/'validate_pack.py').read_text(encoding='utf-8'); rule = "item['water_surface_y'] == 62" in src; W = {x['id']: x for x in w.INFRA['waterways']}; ok = lambda v: v == 62; new = {'C': {'qing:water/east_river_corridor': 62, 'qing:canal/east_garden_loop': 62}, 'D': {'qing:water/east_river_corridor': 61, 'qing:canal/east_garden_loop': 61}}
    r = [[s, k, W[k]['water_surface_y'], W[k]['bed_y'], v, W[k]['bed_y']-(s == 'D' and 'river' in k), 'lulus' if ok(v) else 'GAGAL'] for s in 'CD' for k, v in new[s].items()]; r += [[s, f'baru: {nm}', '', '', v, '', 'lulus' if ok(v) else 'GAGAL'] for s in 'CD' for nm, v in (('Reservoir Barat Laut', 64), ('Shichahai', 63), ('danau kekaisaran', 62), ('moat istana', 62 if s == 'C' else 61), ('moat kota dan kanal buangan', 62 if s == 'C' else 61))]; return rule, r
def main():
    print('storage: area, C kept, C to 63, C to bank, D ...'); [print('  ', *x) for x in storage()]; e = earthwork(); print('earthwork', *e, 'total dig', sum(v for k, v in e if 'digali' in k), sep='\n   '); print('drops: C m, m/s, D m, m/s'); [print('  ', *x) for x in drops()]; print('bridges C, D'); [print('  ', *x) for x in bridges()]; print('underground C: m3/day, workers, sump days, days until one block deep | D'); [print('  ', *x) for x in underground()]; a, b = canon(); print('rule in validator', a); [print('  ', *x) for x in b]
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
