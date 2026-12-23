#!/usr/bin/env python3
"""ADR-007 study (PROPOSED), System C: capacity audit, five bridges, direction of the East River, underground rooms and Jingshan walls. Reads project data only. ASSUMPTIONS as in the README."""
import math, sys
import relief as r
import reconciliation as rc, wall_reaudit as wa, jingshan_hydrology as j
w, g = r.w, r.g
LV = {k: float(v) for k, v in zip(g.NODES, g.Net('C').steady())}
BED = {'R1': 57, 'J1': 58, 'S1': 58, 'S2': 58, 'S3': 58, 'IG': 58, 'J4': 56, 'B1': 56, 'T1': 60}
GROUP = [('Reservoir Barat Laut', ('R1',), 65), ('Shichahai', ('J1', 'S1', 'S2', 'S3'), 63), ('Danau kekaisaran', ('L1', 'L2', 'L3'), 63), ('Moat istana', ('MW', 'ME'), 63), ('Air Emas, Yuhe, taman, kanal buangan', ('IG', 'J2', 'J3', 'JY', 'J4', 'G1'), 63), ('Moat kota', ('J5', 'J6'), 63), ('Drainase selatan dan kolam pengendap', ('J7', 'J8', 'B1'), 63), ('Padang tahan banjir (baru)', ('T1',), 63)]
def capacity():
    """Thousand m3. dead = below the river, cannot leave by gravity; use = between the river and the normal level; flood = from normal to the limit. silt = years until 10% of the depth is filled, 1 g of silt in 10 litres of supply."""
    out = []
    for nm, ks, top in GROUP:
        a = [(g.AREA[g.IX[k]], LV[k] if k != 'T1' else 60., BED.get(k, 57)) for k in ks]; out.append([nm, round(sum(x[0] for x in a)/1e3), *[round(sum(f(*x) for x in a)/1e3) for f in (lambda A, l, b: A*max(0, min(l, 62)-b), lambda A, l, b: A*max(0, l-62), lambda A, l, b: A*max(0, top-l))]])
    out.append(['Jumlah tanpa reservoir', *[sum(x[i] for x in out[1:]) for i in range(1, 5)]]); return out
def demand(mm):
    """Water that arrives if nothing can leave, thousand m3, from the zone shares of the flood model."""
    M = r.f.land(50); wet = M['water'] >= 0; return round((sum(float(((M['zone'] == z) & ~wet & ~M['river']).sum())*2500*c for z, c in enumerate(r.f.RUN))+g.AREA.sum())*mm/1e6)
def field():
    """Meadow: earth to dig, water kept at each level, emptying by gravity and by soakage."""
    b = r.FIELD['box']; A = (b[1]-b[0])*(b[3]-b[2]); return dict(size=(b[1]-b[0], b[3]-b[2]), area=A, dig=A*4, to_62=A*2, to_63=A*3, gravity_hours_to_62=round(A*1/(1.7*21*.5**1.5)/3600), soak_days={k: round(2/k) for k in (.02, .1, .5)})
def dam():
    """Reservoir: the bank holds nothing above ground at the normal level; what a breach releases if the water stands at Y 65."""
    return dict(normal_above_ground=0, at_65=round(g.AREA[g.IX['R1']]*1), rise_per_day_without_outlet=round(2.0*86400/g.AREA[g.IX['R1']], 2))
def river():
    """Both directions with the same flow: level at the outfalls, and share of the river below the settling basin that has passed the city intakes."""
    z = {'W17': 4503, 'W21': 5560, 'D05': 7620}; rows = []
    for q in (25, 75, 150):
        p = g.backwater(q, 62.); at = lambda d: min(p, key=lambda t: abs(t[0]-d))[1]; rows.append([q, *[round(at(9500-v), 3) for v in z.values()], *[round(at(v-500), 3) for v in z.values()]])
    return rows
EXT = dict(north=[(4800, 0), (4800, 500)], south=[(4800, 9500), (4800, 10000)])
def extension(): F = w.fixed(); return {k: ([m for m, q in F.items() if min(w.gap(b, q) for b in w.strips(dict(line=l, width=91))) == 0], round(min(min(w.gap(b, q) for b in w.strips(dict(line=l, width=91))) for q in F.values()))) for k, l in EXT.items()}
def bridges(flood):
    """Room under each deck at the normal level, in the design flood and at Y 63; what stops the ramp; whether the flood still fits under the deck."""
    F = w.fixed(); out = []
    for b, x in zip(rc.bridges(), rc.BRIDGE):
        nm, c, X, Z, wd, bw, room, deck, under = b[:9]; d = sorted((round(max(0, max(q[2]-Z, Z-q[3])-wd/2)), m) for m, q in F.items() if q[0] < X+bw/2 and q[1] > X-bw/2) if 'taman' not in nm else sorted((round(max(0, max(q[0]-X, X-q[1])-wd/2)), m) for m, q in F.items() if q[2] < Z+bw/2 and q[3] > Z-bw/2 and m != 'garden'); out.append([nm, c, X, Z, room, d[0][1] if d else '', deck, under, round(under-LV[x[3]], 2), round(under-flood, 2), 64-room])
    return out
def merged():
    a, b = (next(x for x in w.ramps() if x[0] == 'W20' and x[1].startswith(s)) for s in ('poros', 'south')); lo, hi = min(a[2]-a[5]/2, b[2]-b[5]/2), max(a[2]+a[5]/2, b[2]+b[5]/2); return round(lo), round(hi), round(hi-lo)
def underground(head):
    out = []
    for nm, a, b, y in rc.ROOMS:
        def leak(k, h): return k*sum((h-(z+.5))*2*(a+b) for z in range(y, 62))+k*(h-y)*a*b
        q, f = leak(1e-9, LV['J2'])*86400, leak(1e-9, head)*86400; lift = rc.OUT_Y-(y-3); out.append([nm, y, round(q, 1), round(f, 1), lift, math.ceil(lift/4), math.ceil(9810*q/86400*lift/37.5*3), round(q*3), round(3+a*b/q)])
    return out
def settle_hill():
    """Weight of the 18-block hill itself against the wall footings: settlement of a compressible layer under the middle of the hill (one-dimensional, assumed stiffness)."""
    return [[d, E, round(19*18*.75*d/(E*1e3)*1000)] for d in (15, 30) for E in (30, 60)]
def walls(top):
    out = []
    for nm, d in (wa.DESIGNS[0], wa.DESIGNS[-1]):
        for lab, share, moat, c in (('Normal, moat 62,30', 0., LV['MW'], 'normal'), ('Banjir rancangan, drainase bekerja', 0., top, 'terganggu'), ('Banjir rancangan, setengah tersumbat', .5, top, 'ekstrem'), ('Banjir rancangan, jenuh penuh', 1., top, 'ekstrem'), ('Moat surut cepat, jenuh penuh', 1., 62., 'ekstrem')):
            for phi in (30, 28):
                for k, v in d.items(): x = wa.check(**v, phi=phi, share=share, moat=moat); out.append([nm, k, lab, phi, x['slide'], x['turn'], x['bear'], 'memenuhi' if wa.ok(x, c) else 'TIDAK'])
    return out
def main():
    [print('cap', *x) for x in capacity()]; print('demand', {m: demand(m) for m in (100, 200, 300)}); print('field', field()); print('dam', dam()); print('river q | N-S at W17 W21 D05 | S-N at W17 W21 D05'); [print('  ', *x) for x in river()]; print('extension', extension()); [print('bridge', *x) for x in bridges(62.95)]; print('merged', merged()); [print('under', *x) for x in underground(63.)]; print('hill settlement', settle_hill()); [print('wall', *x) for x in walls(62.95)]
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
