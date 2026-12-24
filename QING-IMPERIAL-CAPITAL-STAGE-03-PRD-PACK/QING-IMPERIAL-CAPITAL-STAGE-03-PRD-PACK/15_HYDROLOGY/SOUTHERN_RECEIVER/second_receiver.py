#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): the receiver again with a second, plain calculation (explicit steps, own weir, channel and opening formulas, no code of the network solver), and the long emptying after the flood.
It takes only the hourly water that arrives in the south from the main runs. Usage: second_receiver.py --cache FOLDER --out FOLDER"""
import csv, json, math, sys
from pathlib import Path
import receiver as r
G, DT = 9.81, 20.; BASE = 15.; AREA_RIVER = 81.*4*2625
def weir(up, dn, width, crest):
    if dn > up: return -weir(dn, up, width, crest)
    a = up-crest; return 0. if a <= 0 or width <= 0 else 1.7*width*a**1.5*max(0., 1-(max(0., dn-crest)/a)**1.5)**.385
def channel(up, dn, width, bed, length, n):
    if dn > up: return -channel(dn, up, width, bed, length, n)
    d = max(0., up-bed); A = width*d; return 0. if d <= 0 else A*(A/(width+2*d))**(2/3)/n*math.sqrt((up-dn)/length)
opening = lambda up, dn, A: math.copysign(.6*A*math.sqrt(2*G*abs(up-dn)), up-dn)
def solve(alt, arrive, hours, cap=1., start=None, outlet=True, rain=.2, storm=24., loss=0., y=None, river=62., limit=None, size=r.OPENING, far=62., trace=None):
    """arrive(t): flow into the southern river in m3/s. loss: seepage and evaporation of the basins in mm a day. Returns levels, volumes and the hour of the peak."""
    a = r.ALT[alt]; A1, A2 = r.size(a['s1'])*cap, (r.size(a['s2']) if a['s2'] else 0.)*cap; g1, g2 = a['y1'], a['y2']; h1, h2 = y or (max(start or 0, g1), max(start or 0, g2)); z, c = river, 62.; AC = r.size(a['canal']) if 'canal' in a else 0.; top, inn, out, peak, hour = [h1, h2], 0., 0., 0., 0.; when = 0.; empty = None; first = (h1, h2)
    for i in range(int(hours*3600/DT)):
        t = (i+.5)*DT/3600; q = arrive(t); p = 2*rain/(storm*3600)*(1-abs(t-storm/2)/(storm/2)) if t < storm else 0.
        w1 = weir(z, h1, (a.get('i1', 0)+a.get('i3', 0))*cap, r.CREST); w2 = weir(z, h2, a.get('i2', 0)*cap, a['crest2']) if A2 else 0.; wc = weir(z, c, a['ic']*cap, r.CREST+.05) if AC else 0.; sc = channel(c, h2, 81*cap, 57., 4700., .03) if AC else 0.; b1 = max(0., weir(h1, z, 35., r.RETURN)); b2 = max(0., weir(h2, z, 35., r.RETURN)) if A2 else 0.; o = opening(z, far, size) if outlet else 0.; o = o if limit is None else max(0., min(o, limit))
        if AC: lim = abs(c-h2)*AC/DT/4; sc = max(-lim, min(lim, sc))          # small canal: never more than a quarter of the gap in one step
        lk = 0. if not A2 else (h1-h2)*min(A1, A2)/DT/600 if a['link'] == 'plain' else weir(h1, h2, 500., 62.3); inn += (w1+w2+wc)*DT; out += o*DT; hour += (w1+w2+wc)*DT/3600
        if (i+1)%int(3600/DT) == 0: peak = max(peak, hour); hour = 0.        # hourly mean: single steps swing while the weirs are drowned
        z += (q-w1-w2-wc+b1+b2-o)*DT/AREA_RIVER+p*DT; h1 += (w1-b1-lk)*DT/A1+p*DT-loss/1000/86400*DT*(h1 > g1)
        if A2: h2 += (w2+sc-b2+lk)*DT/A2+p*DT-loss/1000/86400*DT*(h2 > g2)
        if AC: c += (wc-sc)*DT/AC
        if trace is not None and (i+1)%int(86400/DT) == 0: trace.append((round(t/24), ((h1-first[0])*A1+(h2-first[1])*A2)/1e6, z, out/1e6))
        if h1 > top[0]+1e-6: top[0], when = h1, t
        top[1] = max(top[1], h2)
    return dict(top1=round(top[0], 3), top2=round(top[1], 3) if A2 else '', hour_of_peak=round(when, 1), in_Mm3=round(inn/1e6, 2), out_Mm3=round(out/1e6, 2), in_peak=round(peak, 1), river=z, end=(h1, h2), kept=((h1-first[0])*A1+(h2-first[1])*A2)/1e6)
def series(d):
    R = d['receiver']['rows']; return lambda t: next((r_[1]+r_[2] for r_ in R[min(len(R)-1, int(t)):]), R[-1][1])
CASES = [(a+n, a, k) for a in 'PWT' for n, k in (('01', {}), ('03', dict(cap=.5)), ('04', dict(start=62.)), ('08', dict(outlet=False)))]
def drain(alt, y1, y2, loss, limit=500):
    """Days until both basins are back within 5 cm of their lowest usable level: at 0 mm loss only the way through the river works."""
    a = r.ALT[alt]; A1, A2 = r.size(a['s1']), r.size(a['s2']) if a['s2'] else 0.; h = [y1, y2 if A2 else -1e9]; g = [a['y1'], a['y2']]; dt = 6*3600.; grav = dry = None
    for i in range(limit*4):
        day = i/4; z = None; lo, hi = 62., 64.5                             # level of the river for the normal flow plus what the basins give back
        for _ in range(24):
            z = (lo+hi)/2; give = sum(max(0., weir(q, z, 35., r.RETURN)) for q, A in zip(h, (A1, A2)) if A)-sum(max(0., weir(z, q, w, c)) for q, w, c, A in ((h[0], a.get('i1', 0)+a.get('i3', 0), r.CREST, A1), (h[1], a.get('i2', 0), a['crest2'], A2)) if A)
            if BASE+give > opening(z, 62., r.OPENING): lo = z
            else: hi = z
        for j, A in enumerate((A1, A2)):
            if A: w, c = ((a.get('i1', 0)+a.get('i3', 0), r.CREST), (a.get('i2', 0), a['crest2']))[j]; h[j] += (-max(0., weir(h[j], z, 35., r.RETURN))+max(0., weir(z, h[j], w, c)))*dt/A-loss/1000/4*(h[j] > g[j])
        if grav is None and max(q for q, A in zip(h, (A1, A2)) if A) < z+.05: grav = day
        if dry is None and all(q < b+.05 for q, b, A in zip(h, g, (A1, A2)) if A): dry = day; break
    return grav, dry
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); F, P = (Path(sys.argv[sys.argv.index(q)+1]) for q in ('--cache', '--out')); D = lambda i: json.load(open(F/f'{i}.json', encoding='utf-8')); rows = []
    for i, a, k in CASES: d = D(i); s = solve(a, series(d), 168, **k); q = d['receiver']; b = d['balance_Mm3']; rows.append([i, s['top1'], round(q['top']['XS1'], 3), s['top2'], round(q['top']['XS2'], 3) if r.ALT[a]['s2'] else '', s['in_Mm3'], round(b['masuk_penerima'], 2), s['out_Mm3'], round(b['keluar_tepi_selatan'], 2), s['in_peak'], q['in_peak']])
    w = lambda f, h, x: (lambda p: (csv.writer(p).writerow(h), csv.writer(p).writerows(x), p.close()))(open(P/f, 'w', encoding='utf-8-sig', newline='')); w('SECOND_RECEIVER.csv', ['id', 'basin1_max', 'main_basin1', 'basin2_max', 'main_basin2', 'in_Mm3', 'main_in', 'out_Mm3', 'main_out', 'in_peak_m3s', 'main_in_peak'], rows); em = []
    for a in 'PWT':
        for n, s in (('01', 'Sesudah banjir normal'), ('04', 'Penerima sudah terisi sampai Y 62'), ('10', 'Pengalihan hulu gagal'), ('63', 'Penuh sampai Y 63')):
            e = D(a+n)['receiver']['end'] if n != '63' else dict(XS1=63., XS2=63.)
            for loss in (0, 5, 10, 20): g_, d_ = drain(a, e['XS1'], e['XS2'], loss); em.append([a, n, s, loss, round(e['XS1'], 2), round(e['XS2'], 2) if r.ALT[a]['s2'] else '', 'tidak pernah' if g_ is None else round(g_, 1), 'tidak pernah' if d_ is None and loss == 0 else 'lebih dari 500' if d_ is None else round(d_)])
    w('EMPTYING.csv', ['alternative', 'case', 'start', 'loss_mm_per_day', 'basin1_level', 'basin2_level', 'days_until_level_with_river', 'days_until_empty'], em); print(*rows, *em, sep='\n')
