#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): drains of Jingshan and the Shouhuang courts, seepage behind the two retaining walls, and the walls themselves again.
Soil, rain and permeability are ASSUMPTIONS, 1 block = 1 m. Nothing here verifies a structure. Usage: jingshan_hydrology.py [--out FOLDER]"""
import csv, math, sys
from pathlib import Path
import water_network as w
fa, a2, n = w.fa, w.a2, w.n; G = 9.81
def channel(width, depth, slope, rough=.03): A = width*depth; return A*(A/(width+2*depth))**(2/3)*math.sqrt(slope)/rough
def drains():
    """The bed stays at Y 63 up to the moat bank, so the outfall drops one block to the pool at Y 62. Half a block of fall fits inside the channel."""
    op, cov, broken, longest, hit, pits = a2.drains(); hill = len(a2.B); rain = 100/3.6e6; yard = (fa.OUTER[1]-fa.OUTER[0])*(fa.OUTER[3]-fa.OUTER[2]); s = .5/longest; q_hill = .6*rain*hill; q_yard = .9*rain*yard; rows = [['Saluran bukit, salah satu sisi', 3, .5, longest, round(1/s), round(q_hill, 2), round(channel(3, .5, s), 2)], ['Saluran bukit, penuh sampai bibir', 3, 1, longest, round(1/s), round(q_hill, 2), round(channel(3, 1, s), 2)]]
    ly = yard_drain(); r = w.length(ly[0]); rows.append(['Saluran halaman Shouhuang, tiap sisi', 2, .5, round(r), round(r/.5), round(q_yard/2, 2), round(channel(2, .5, .5/r), 2)]); rows.append(['Saluran halaman, penuh sampai bibir', 2, 1, round(r), round(r/.5), round(q_yard/2, 2), round(channel(2, 1, .5/r), 2)]); return rows, hill, yard
def yard_drain():
    """Covered drains, 2 wide: along the south face of the outer wall and then straight to the moat, west and east."""
    o = fa.OUTER; xw, xe = o[0]-6, o[1]+13; e = lambda x: n.north_edge(n.MOAT, x, x+1); return [(2316, 2006), (xw, 2006), (xw, e(xw))], [(2361, 2006), (xe, 2006), (xe, e(xe))]
def yard_checks():
    op, cov, *_ = a2.drains(); hill = a2.B; bad = 0; bx = [b for _, b, s, *_ in fa.PLACED if s == fa.IN]+[a2.GATE, a2.QI, a2.HALL]; big = min(x for x, _ in hill), max(x for x, _ in hill)
    for l in yard_drain():
        for a, b in zip(l, l[1:]):
            for x in range(min(a[0], b[0])-1, max(a[0], b[0])+1):
                for z in range(min(a[1], b[1])-1, max(a[1], b[1])+1): bad += (x, z) in hill or any(q[0] <= x < q[1] and q[2] <= z < q[3] for q in bx) or ((x, z) in op)
    return bad, [l[1][0] for l in yard_drain()], big
def ponding(): return [[mm, h, round(mm/1000*.9*1000/1000, 3), round(mm*.9/1000, 2)] for mm, h in ((50, 1), (100, 1), (200, 24))]
def seepage():
    """Hooghoudt: height of the wet zone midway between two drained walls 75 blocks apart, for steady seepage into the hill."""
    rows = []
    for cover, r in (('Tanpa lapisan kedap, hujan 100 mm/hari', 100), ('Lapisan kedap menahan 90%', 10), ('Musim biasa, 1 mm/hari', 1)):
        for K, soil in ((1e-6, 'lanau'), (1e-5, 'pasir lanauan'), (1e-4, 'pasir')): m = math.sqrt(r/1000/86400/K)*75/2; rows.append([cover, soil, K, round(m, 1), 'sampai permukaan' if m >= 12 else 'tinggi' if m > 5 else 'rendah'])
    return rows
def filling(pores=.1):
    """Days of steady rain that fill the wedge behind each wall once its drains are blocked."""
    out = []
    for k, d in fa.DESIGN.items():
        heel = d['base']-d['stem']; vol = d['h']*(heel+d['h'])*pores
        for lab, mm in (('tanpa lapisan kedap', 100), ('dengan lapisan kedap', 10)): catch = 22 if k == 'utara' else 27; out.append([k, lab, round(vol/(catch*mm/1000), 1)])
    return out
def force(h, t, b, back=0., front=0., q=5., phi=30):
    """The same wall in closed form: returns sliding, overturning, vertical load, horizontal load, eccentricity."""
    B, f = math.atan(.5), math.radians(phi); k = math.cos(f)**2/(math.cos(B)*(1+math.sqrt(math.sin(f+B)*math.sin(f-B))/math.cos(B))**2); heel = b-t; Hv = h+2+heel/2; up = Hv-back; s1 = q+19*up; dz = (20.5-G)*back; P = [(q*up, back+up/2), (19*up*up/2, back+up/3), (s1*back, back/2), (dz*back/2, back/3)]; T = k*sum(p for p, _ in P); Mo = k*math.cos(B)*sum(p*a for p, a in P)+G*(back**3-front**3)/6; H = T*math.cos(B)+G*(back**2-front**2)/2; V = T*math.sin(B)
    ws = max(0, min(h, back-2)); W = [(23*t*h, t/2), (23*b*2, b/2), (heel*(19*(h-ws)+20.5*ws), t+heel/2), (19*heel*heel/4, t+heel*2/3)]; U = G*(back+front)/2*b; Mu = G*front*b*b/2+G*(back-front)*b*b/3; N = sum(x for x, _ in W)+V-U; Mr = sum(x*a for x, a in W)+V*b; return round(.5*N/H, 2), round(Mr/(Mo+Mu), 2), N, H, b/2-(Mr-Mu-Mo)/N
def shut_in(mm=200):
    """While the one-way outlets are shut: runoff of the hill against the room in its own channel (3 wide, 1 deep), and depth on the courts."""
    op, cov, *_ = a2.drains(); hill = .6*mm/1000*len(a2.B); yard = (fa.OUTER[1]-fa.OUTER[0])*(fa.OUTER[3]-fa.OUTER[2]); return dict(hill_m3=round(hill), channel_m3=len(set(op) | set(cov)), courts_m3=round(.9*mm/1000*yard), court_depth=round(.9*mm/1000, 2))
def main():
    D, hill, yard = drains(); print('drains [name, width, water depth, length, 1:slope, flow, capacity m3/s]'); [print('  ', r) for r in D]; print('hill', hill, 'yard', yard, '| yard drain clashes, columns, hill span', yard_checks()); P = ponding(); print('courtyard without an outlet [mm, hours, , depth m]', P); Q = seepage(); print('wet zone midway between the walls'); [print('  ', r) for r in Q]; F = filling(); print('days to fill the wedge with blocked drains', F); print('water kept while the outlets are shut', shut_in())
    if '--out' in sys.argv:
        O = Path(sys.argv[sys.argv.index('--out')+1])
        for f, hd, rw in (('JINGSHAN_DRAIN_CAPACITY.csv', ['drain', 'width', 'water_depth', 'length', 'slope_1_in', 'flow_m3s', 'capacity_m3s'], D), ('SEEPAGE_BEHIND_WALLS.csv', ['cover', 'soil', 'permeability_m_s', 'wet_height_mid_hill', 'reading'], Q), ('WEDGE_FILLING_TIME.csv', ['wall', 'cover', 'days'], F)):
            with open(O/f, 'w', encoding='utf-8-sig', newline='') as o: x = csv.writer(o); x.writerow(hd); x.writerows(rw)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
