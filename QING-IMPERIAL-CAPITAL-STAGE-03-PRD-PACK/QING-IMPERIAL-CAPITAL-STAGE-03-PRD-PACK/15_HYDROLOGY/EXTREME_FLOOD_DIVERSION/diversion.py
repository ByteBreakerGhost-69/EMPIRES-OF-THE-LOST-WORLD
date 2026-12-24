#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): where the water of an extreme flood goes. City, Eastern River and the land outside the capital map are one network with one water balance.
The capital map is the canonical Bedrock envelope (local X 0-5000, Z 0-10000). The works tested here lie outside it, inside the canonical Java envelope (local X -2500 to 7500, Z -10000 to 20000).
Ground levels, sizes and places outside the map are DESIGN ASSUMPTIONS: no survey and no historical source gives them. Nothing is canonical, nothing was built. 1 block = 1 m.
Usage: diversion.py --cache FOLDER [--jobs N] (runs what is missing)"""
import json, math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'EAST_RIVER_FLOOD'))
import east_river as e
r, g, w, v, f = e.r, e.g, e.w, e.v, e.f; G = 9.81; FLOOD, CAP = 2200., 250.
K, F, D = ([f'{a}{i}' for i in range(1, n+1)] for a, n in (('XK', 6), ('XF', 6), ('XD', 4))); NEW = ['XP', 'XA', 'XH1', 'XH2', *K, *F, 'XG', *D]
NAME = {'XP': 'Kolam bendung utara', 'XA': 'Sungai antara bendung dan tepi peta', 'XH1': 'Retensi utara, barat sungai', 'XH2': 'Retensi utara, timur sungai', 'XG': 'Telaga tenggara', **{k: f'Kanal pengalih, ruas {i+1}' for i, k in enumerate(K)}, **{k: f'Dataran banjir timur, ruas {i+1}' for i, k in enumerate(F)}, **{k: f'Sungai hilir, ruas {i+1}' for i, k in enumerate(D)}}
# geometry, local coordinates (x0, x1, z0, z1) and ground
P_BOX = (4650, 4950, -4000, -2000); H1_BOX, H2_BOX, HGROUND = (-2300, 4300, -9700, -2700), (5200, 7400, -9700, -2700), 60.5; F_BOX, FGROUND = (5200, 7400, -2500, 9900), (61.5, 60.5); G_BOX, GGROUND = (5200, 7400, 10200, 19700), 60.; K_LINE, KBED = [(5100, -3000), (6300, -2500), (6300, 19900)], 57.
size = lambda b: float((b[1]-b[0])*(b[3]-b[2])); FL, DL = (F_BOX[3]-F_BOX[2])/6, 2625.; KL = w.length(K_LINE)/6
THROAT = 105.                                                              # fixed opening through the northern weir, 21 wide and 5 high: no gate
APPROACH = 2500.                                                           # river between the northern weir and the edge of the map, as wide and deep as the canonical river
LEVEE = 66.                                                                # crest of the levee between the northern weir and the city
BASE = dict(h1=0., h2=0., k=0., f=False, g=False, h_weir=0., k_weir=0., f_weir=0., h_crest=63.2, k_crest=63.2, f_crest=63.2, g_out=0., down=81.)
ALT = {'A': {**BASE, 'f': True, 'g': True, 'f_weir': 1500., 'g_out': 130.}, 'B': {**BASE, 'k': 380., 'k_weir': 1500.}, 'C': {**BASE, 'h1': size(H1_BOX), 'h2': size(H2_BOX), 'h_weir': 1500.}, 'D': {**BASE, 'h1': size(H1_BOX), 'h2': size(H2_BOX), 'h_weir': 1500., 'f': True, 'g': True, 'f_weir': 1200., 'f_crest': 63.5, 'g_out': 130.}, '0': dict(BASE)}
TITLE = {'0': 'Tanpa pengalihan', 'A': 'Dataran banjir timur dan telaga', 'B': 'Kanal pengalih besar', 'C': 'Retensi di hulu', 'D': 'Bertingkat: retensi hulu, lalu dataran timur'}
SOFT = 2e-3                                                               # keeps the flow over a nearly drowned weir smooth, so that every step converges
CH, WE, OR = 0, 1, 2                                                       # channel, broad weir, opening
def works(a):
    """Every link outside the map: id, from, to, kind, width (or area), length, roughness, bed or crest, one way."""
    bf = lambda i: FGROUND[0]+(FGROUND[1]-FGROUND[0])*i/5; L = [('ZT', 'XP', 'XA', OR, THROAT, 0, 0, 0, 0), ('ZA', 'XA', 'Q01', CH, e.WIDTH, APPROACH, .03, e.BED, 0), ('ZL', 'XP', 'Q01', WE, 500., 0, 0, LEVEE, 0), ('ZH1', 'XP', 'XH1', WE, a['h_weir']*.7, 0, 0, a['h_crest'], 0), ('ZH2', 'XP', 'XH2', WE, a['h_weir']*.3, 0, 0, a['h_crest'], 0), ('ZR1', 'XH1', 'XP', WE, 35. if a['h1'] else 0., 0, 0, 62.02, 1), ('ZR2', 'XH2', 'XF1', WE, 35. if a['h2'] and a['f'] else 0., 0, 0, 62.02, 1), ('ZR3', 'XH2', 'XP', WE, 35. if a['h2'] and not a['f'] else 0., 0, 0, 62.02, 1), ('ZK0', 'XP', 'XK1', WE, a['k_weir'], 0, 0, a['k_crest'], 1), ('ZF0', 'XP', 'XF1', WE, a['f_weir'], 0, 0, a['f_crest'], 1)]
    L += [(f'ZK{i+1}', K[i], K[i+1] if i < 5 else 'RIV', CH, a['k'], KL if i < 5 else KL/2, .03, KBED, 0) for i in range(6)]+[(f'ZF{i+1}', F[i], F[i+1] if i < 5 else 'XG', CH, F_BOX[1]-F_BOX[0], FL, .05, bf(i), 0) for i in range(6)]+[('ZG', 'XG', 'RIV', WE, a['g_out'], 0, 0, 62., 1)]+[(f'ZD{i+1}', D[i], D[i+1] if i < 3 else 'RIV', CH, a['down'], DL if i < 3 else DL/2, .03, 56., 0) for i in range(4)]+[(f'ZE{i+1}', D[i], 'XG', WE, DL, 0, 0, 64., 0) for i in range(4)]; return L
def build():
    if 'XP' in g.NODES: return
    e.build(); g.NODES += NEW; g.NR += len(NEW); g.IX.update({k: i for i, k in enumerate(g.NODES)}); g.IX['T2b'] = g.IX['T3']; g.AREA = np.append(g.AREA, np.ones(len(NEW))*1e3); g.LOSS = np.append(g.LOSS, np.zeros(len(NEW))); g.NAME.update(NAME)
    for k, (_, lv, _) in g.SYS.items(): lv.update({q: 62. for q in NEW}); lv.update(XH1=HGROUND, XH2=HGROUND, XG=GGROUND, **{q: FGROUND[0]+(FGROUND[1]-FGROUND[0])*i/5 for i, q in enumerate(F)})
    cell = lambda i: F[min(5, max(0, int((750+500*i-F_BOX[2])/FL)))]; out = []
    for q in g.E:
        if q[0][0] == 'B' and len(q[0]) == 3: q = (q[0], q[1], cell(int(q[0][1:])-1), *q[3:7], 0)                    # water over the eastern bank reaches the eastern plain, and can come back
        if q[0] == f'Y{e.N:02d}': q = (q[0], q[1], 'XD1', e.REACH/2+DL/2, *q[4:])
        out.append(q)
    g.E[:] = out+[(l[0], l[1], l[2], 100., 10., 0, 0, 0) for l in works(BASE)]; g.EID[:] = [q[0] for q in g.E]; v.LINK.update({l[0]: 56 for l in works(BASE)}); g._P.clear()
def weir(up, dn, width, crest):
    a = np.maximum(up, dn)-crest; b = np.minimum(up, dn)-crest; d = up-dn; p = np.maximum(a, 0); s = np.clip(np.maximum(b, 0)/np.maximum(p, 1e-9), 0, 1); q = 1.7*width*p**1.5*((1-s**1.5+SOFT)**.385-SOFT**.385)/((1+SOFT)**.385-SOFT**.385); return np.sign(d)*q
def storm(alt='D', natural=FLOOD, mm=200, hours=24, tail=144, bankfull=306, south=62., scale=1., closed=(), blocked=(), full=False, half=False, start64=False, dt=600, dx=100, change=None, throat=1., levee=LEVEE, up=0., **k):
    """One storm with a natural flood wave at the northern weir. scale: share of the diversion that still works (weirs and conveyance). closed: works that stay shut. blocked: works without conveyance. full: outer storage already filled by an earlier flood."""
    build(); a = {**ALT[alt], **(change or {})}; full_wave = e.wave(peak=float(natural), storm=hours, lag=k.pop('lag', e.LAG), fall=k.pop('fall', e.FALL)); W = works(a); real, n = g.Net, e.ROUGH[bankfull]; ids = {q: i for i, q in enumerate(g.EID)}; zi = np.array([ids[l[0]] for l in W]); kind, wid, ln, rough, lev, one = (np.array([l[j] for l in W], float) for j in (3, 4, 5, 6, 7, 8)); names = [l[0] for l in W]; part = np.array([scale if q[:2] in ('ZH', 'ZK', 'ZF', 'ZG') and q != 'ZG' or q == 'ZG' else 1. for q in names]); part[names.index('ZT')] = throat; shut = np.array([q in closed or q in blocked for q in names]); wid = np.where(shut, 0., wid*part); lev[names.index('ZL')] = levee; ch, we, op = kind == CH, kind == WE, kind == OR; ri = np.array([q[0][0] == 'Y' and len(q[0]) == 3 for q in g.E]); length = np.array([q[3] for q in g.E], float)[ri]; first = g.IX['XP']; q1, q18 = g.IX['Q01'], g.IX[e.Q[-1]]; bank = [i for q, i in ids.items() if q[0] == 'B' and len(q) == 3]
    keep = g.AREA.copy(); at = lambda q: g.IX[q]; g.AREA[at('XP')] = size(P_BOX); g.AREA[at('XA')] = e.WIDTH*APPROACH; g.AREA[at('XH1')], g.AREA[at('XH2')] = max(a['h1'], 1e3), max(a['h2'], 1e3); g.AREA[at('XG')] = size(G_BOX); lv = g.SYS['C'][1]; old = dict(lv)
    for q in K: g.AREA[at(q)] = max(a['k'], 1.)*KL
    for q in F: g.AREA[at(q)] = size(F_BOX)/6
    for q in D: g.AREA[at(q)] = a['down']*DL
    if full: lv.update(XH1=63.2, XH2=63.2, XG=63.2, **{q: 62.5 for q in F})
    if half: lv.update(XH1=62., XH2=62., XG=62., **{q: 62. for q in F})
    if start64: lv.update({q: 64. for q in (*e.Q, *D, 'XA')}); south = 64.
    if up: lv.update({q: lv[q]+up for q in ('XH1', 'XH2', 'XG', *F)}); lev[[names.index(f'ZF{i}') for i in range(1, 7)]] += up       # the plain outside the map lies higher than assumed
    begin = np.array([k['wet'] if q in ('T1', 'T2', 'T3') and k.get('wet') else lv[q] for q in g.NODES]); T = dict(t=0., wave=0., vol=np.zeros(len(g.E)), back=0., top=begin.copy(), h=begin.copy(), rows=[], most=np.zeros(len(g.E)), into=0., hours={}); mo = [at('MW'), at('ME')]; show = ('XP', 'XH1', 'XH2', 'XK1', 'XF1', 'XF3', 'XF6', 'XG', 'XD1', 'Q01', e.Q[e.reach(4503)])
    class R(real):
        def flow(s, h, river):
            q = real.flow(s, h, river).copy(); H = np.append(h, river); A, B = H[s.a], H[s.b]; x, y = A[ri], B[ri]; d = np.maximum((x+y)/2-e.BED, .2); ar = e.WIDTH*d; q[ri] = ar*(ar/(e.WIDTH+2*d))**(2/3)/n/np.sqrt(length)*(x-y)/np.sqrt(np.abs(x-y)+1e-6)
            x, y = A[zi], B[zi]; d = x-y; dep = np.maximum(np.maximum(x, y)-lev, 0); ar = wid*dep; z = np.zeros(len(zi)); z[ch] = ar[ch]*(ar[ch]/np.maximum(wid[ch]+2*dep[ch], 1e-9))**(2/3)/rough[ch]/np.sqrt(ln[ch])*d[ch]/np.sqrt(np.abs(d[ch])+1e-6); z[we] = weir(x[we], y[we], wid[we], lev[we]); z[op] = .6*wid[op]*math.sqrt(2*G)*d[op]/np.sqrt(np.abs(d[op])+1e-4); q[zi] = np.where((one > 0) & (z < 0), 0, z); return q
        def step(s, h0, inflow, dt_, river, deep=0):
            if deep == 0: inflow = inflow.copy(); qi = full_wave(T['t']+dt_/7200); inflow[first] += qi
            h = real.step(s, h0, inflow, dt_, river, deep)
            if deep == 0:
                q = s.flow(h, river); T['wave'] += qi*dt_; T['vol'] += q*dt_; T['t'] += dt_/3600; T['top'] = np.maximum(T['top'], h); T['h'] = h.copy(); T['most'] = np.maximum(T['most'], np.abs(q)); into = float(q[ids['ZT']]+q[ids['ZL']]); T['into'] = max(T['into'], into)
                for key, x in (('sungai di atas Y 64', max(h[q1:q18+1]) > 64.001), ('P di atas 65', h[first] > 65)): T['hours'][key] = T['hours'].get(key, 0)+float(x)*dt_/3600
                T['rows'].append((round(T['t'], 2), round(qi, 1), round(into, 1), *[round(float(q[ids[z]]), 1) for z in ('ZH1', 'ZH2', 'ZK0', 'ZF0', 'ZF6', 'ZK6', 'ZG', 'ZD4')], round(float(q[bank].sum()), 1), *[round(float(h[at(z)]), 3) for z in show], round(float(max(h[mo])), 3)))
            return h
    g.Net = R
    try: d = r.storm(mm, hours, river=south, tail=tail, dt=dt, dx=dx, **k)
    finally: g.Net = real; area = g.AREA.copy(); g.AREA[:] = keep; lv.update(old)
    feed = sum(g.SOURCES.values())*(hours+tail)*3600; loss = float((area*g.LOSS).sum())*(hours+tail)*3600; grow = area*(T['h']-begin); part_ = lambda q: float(sum(grow[at(z)] for z in q)); outer = {'kolam bendung': ['XP', 'XA'], 'retensi utara': ['XH1', 'XH2'], 'kanal pengalih': K, 'dataran timur': F, 'telaga tenggara': ['XG'], 'sungai hilir': D}; seen = {q for z in outer.values() for q in z}|set(e.Q); O = {q: float(T['vol'][ids[z]]) for q, z in (('sungai hilir', 'ZD4'), ('kanal pengalih', 'ZK6'), ('pelimpah telaga', 'ZG'))}
    inn = dict(banjir_alami=T['wave'], hujan_di_tanah=d['runoff'], hujan_di_air=d['pool_rain'], pasokan=feed); left = dict(kota_dan_padang=part_([q for q in g.NODES if q not in seen]), sungai_di_peta=part_(e.Q), tanah=d['ground'], **{q.replace(' ', '_'): part_(z) for q, z in outer.items()}); gone = {f'keluar_{q.replace(" ", "_")}': x for q, x in O.items()}; rest = sum(inn.values())-sum(left.values())-sum(gone.values())-loss
    d['error'] = rest/sum(inn.values()); d['balance_Mm3'] = {q: round(x/1e6, 3) for q, x in {**inn, **left, **gone, 'penguapan': loss, 'tidak_tercatat': rest, 'masuk_peta': float(T['vol'][ids['ZT']]+T['vol'][ids['ZL']]), 'lewat_tepi_timur_sungai': float(T['vol'][bank].sum()), 'di_atas_250': sum(max(0, x[1]-CAP) for x in T['rows'])*dt}.items()}
    d['outer'] = dict(alt=alt, into_peak=round(T['into'], 1), highest={q: round(float(T['top'][at(q)]), 2) for q in (*NEW, *e.Q)}, end={q: round(float(T['h'][at(q)]), 2) for q in NEW}, most={z: round(float(T['most'][ids[z]]), 1) for z in names}, hours={q: round(x, 1) for q, x in T['hours'].items()}, rows=T['rows'][5::6], show=list(show)); return d
UP = ('ZH1', 'ZH2', 'ZK0', 'ZF0'); EAST = tuple(f'ZF{i}' for i in range(1, 7)); CANAL = tuple(f'ZK{i}' for i in range(1, 7)); WET = dict(wet=62., share=1.2, drains=.5)
def cases(a):
    """The ten required cases for one concept. The path in the east is the canal in B and the plain in the others; B stores nothing, so there the receiving water downstream is full. When both fail (07), the plain is shut as well in every concept."""
    east = CANAL if a == 'B' else EAST; full = dict(south=63.5) if a == 'B' else dict(full=True)
    return [('01', 'Pengalihan bekerja', {}), ('02', 'Kapasitas pengalihan 75%', dict(scale=.75)), ('03', 'Kapasitas pengalihan 50%', dict(scale=.5)), ('04', 'Pengalihan hulu gagal total', dict(closed=UP)), ('05', 'Jalur timur tersumbat', dict(blocked=east)), ('06', 'Tampungan luar sudah penuh', full), ('07', 'Pengalihan hulu dan jalur timur gagal bersamaan', dict(closed=UP, blocked=CANAL+EAST if a == 'B' else EAST)), ('08', 'Kapasitas palung kota 231', dict(bankfull=231)), ('09', 'Sungai dan hilir di Y 64', dict(start64=True)), ('10', 'Kota sudah basah: padang terisi, limpasan naik 20%, got setengah tersumbat', dict(WET))]
MORE = [('11', 'Banjir surut dua kali lebih lambat', dict(fall=48., tail=216)), ('12', 'Tanah di luar peta 2 blok lebih tinggi daripada andaian', dict(up=2.))]
S = [(a+i, l, dict(alt=a, **k)) for a in 'ABCD' for i, l, k in cases(a)+MORE]+[(i, l, dict(alt='D', **k)) for i, l, k in (('D13', 'Tampungan luar masih berisi sampai Y 62 dari banjir sebelumnya', dict(half=True)), ('D14', 'Hujan kota 200 mm dalam 6 jam, puncak bersamaan', dict(hours=6, lag=0.)), ('D15', 'Leher bendung tergerus menjadi dua kali lebih besar', dict(throat=2.)), ('D16', 'Tanggul utara jebol sampai Y 63', dict(levee=63.)), ('D17', 'Sungai hilir selebar 31, sama dengan palung di peta', dict(change=dict(down=31.))), ('D18', 'Sungai hilir selebar 150', dict(change=dict(down=150.))), ('D19', 'Retensi hulu gagal, dataran timur bekerja', dict(closed=('ZH1', 'ZH2'))), ('D20', 'Kapasitas 50%, kota basah, palung 231', dict(scale=.5, bankfull=231, **WET)), ('D21', 'Badai rancangan 250 dengan bendung', dict(natural=250., tail=66)), ('D22', 'Dua minggu sesudah banjir', dict(tail=336)), ('D23', 'Tampungan luar penuh dan jalur timur tersumbat', dict(full=True, blocked=EAST)), ('D24', 'Tampungan luar penuh, kota basah, palung 231', dict(full=True, bankfull=231, **WET)), ('D25', 'Tanah luar 2 blok lebih tinggi dan pengalihan hulu gagal', dict(up=2., closed=UP)))]+[
 ('E01', 'Tanpa bendung dan tanpa pengalihan: 2.200 masuk peta', dict(alt='0', levee=64.)), ('E02', 'Sama, dan dataran timur tersumbat', dict(alt='0', levee=64., blocked=EAST)), ('Z01', 'Pemeriksaan: D01 dengan sel 50 blok', dict(alt='D', dx=50)), ('Z02', 'Pemeriksaan: D01 dengan langkah waktu setengah', dict(alt='D', dt=300)), ('Z03', 'Pemeriksaan: D04 dengan sel 50 blok', dict(alt='D', closed=UP, dx=50))]
def job(a):
    i, l, k, P = a; d = storm(**k); np.savez_compressed(Path(P)/f'{i}.npz', htop=d['htop']); json.dump(dict(id=i, label=l, **{q: b for q, b in d.items() if q not in ('htop', 'hours', 'inputs', 'flows')}, inputs={'mm': 200, 'hours': 24, **k}), open(Path(P)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
build()
if __name__ == '__main__':
    P_ = sys.argv[sys.argv.index('--cache')+1]; Path(P_).mkdir(exist_ok=True); n = int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    with ProcessPoolExecutor(n) as Z:
        for i in Z.map(job, [(*s, P_) for s in S if not (Path(P_)/f'{s[0]}.json').exists()]): print(i, flush=True)
