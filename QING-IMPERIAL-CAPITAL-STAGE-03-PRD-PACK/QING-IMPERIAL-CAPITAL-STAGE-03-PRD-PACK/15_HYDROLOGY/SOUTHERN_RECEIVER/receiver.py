#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): a receiving area for the water that concept D sends south. City, Eastern River, diversion and receiver are one network with one water balance.
All works lie inside the canonical Java envelope. Ground levels, sizes and places are DESIGN ASSUMPTIONS without survey; nothing is canonical, nothing was built. 1 block = 1 m.
Usage: receiver.py --cache FOLDER [--jobs N] (runs what is missing)"""
import json, math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'EXTREME_FLOOD_DIVERSION'))
import diversion as x
g, v, G = x.g, x.v, 9.81; CH, WE, OR = x.CH, x.WE, x.OR; NODES = ['XS1', 'XS2', 'XSC', 'XE']; NAME = {'XS1': 'Penerima 1', 'XS2': 'Penerima 2', 'XSC': 'Kanal pembagi', 'XE': 'Ujung sungai hilir'}
CREST, RETURN, OPENING = 62.1, 62.02, 30.                                  # inlet crest; crest of the way back to the river; fixed opening at the southern edge in m2, sized for the normal flow of 15 m3/s
BANK, WORLD_SOUTH = 64., 20000; size = lambda b: float((b[1]-b[0])*(b[3]-b[2]))
# boxes in local coordinates, start level (ground, or the normal water of a lake), bed, inlets
ALT = {'P': dict(name='Dataran banjir buatan', s1=(-2300, 4300, 10200, 14950), s2=(-2300, 4300, 14950, 19700), y1=61., y2=60.5, bed1=61., bed2=60.5, i1=2500., i2=2500., crest2=CREST, link='plain'),
       'W': dict(name='Telaga retensi besar', s1=(0, 4300, 10200, 19500), s2=None, y1=60., y2=60., bed1=57., bed2=57., i1=2500., i3=2500., crest2=CREST, link=None),
       'T': dict(name='Bertingkat: kanal, telaga, dan dataran', s1=(-500, 4300, 10200, 14700), s2=(-2300, 4300, 14900, 19700), canal=(4350, 4450, 10200, 14900), y1=60., y2=60.25, bed1=57., bed2=60.25, i1=2500., ic=1500., i2=2000., crest2=62.35, link='weir')}
def works(a):
    """Links of the receiver: id, from, to, kind, width or opening, length, roughness, bed or crest, one way."""
    two = a['s2'] is not None; wide = 6600.; L2 = 2*x.DL
    return [('SI1', 'XD1', 'XS1', WE, a.get('i1', 0.), 0, 0, CREST, 0), ('SI2', 'XD3', 'XS2', WE, a.get('i2', 0.), 0, 0, a['crest2'], 0), ('SI3', 'XD3', 'XS1', WE, a.get('i3', 0.), 0, 0, CREST, 0), ('SIC', 'XD1', 'XSC', WE, a.get('ic', 0.), 0, 0, CREST+.05, 0), ('SC', 'XSC', 'XS2', CH, 81. if a.get('ic') else 0., 4700., .03, 57., 0), ('STP', 'XS1', 'XS2', CH, wide if a['link'] == 'plain' else 0., 4750., .05, a['y1'], 0), ('STW', 'XS1', 'XS2', WE, 500. if a['link'] == 'weir' else 0., 0, 0, 62.3, 0),
            ('SV1', 'XD2', 'XS1', WE, L2, 0, 0, BANK, 0), ('SV2', 'XD4', 'XS2', WE, L2 if two else 0., 0, 0, BANK, 0), ('SV3', 'XD4', 'XS1', WE, 0. if two else L2, 0, 0, BANK, 0), ('SR1', 'XS1', 'XE', WE, 35., 0, 0, RETURN, 1), ('SR2', 'XS2', 'XE', WE, 35. if two else 0., 0, 0, RETURN, 1), ('SO', 'XE', 'RIV', OR, OPENING, 0, 0, 0, 0)]
INLET = ('SI1', 'SI2', 'SI3', 'SIC'); MAIN = {'P': ('SI1',), 'W': ('SI1',), 'T': ('SI1',)}; JOINT = {'P': dict(shut=('SI1', 'SI2'), lost=('XS1',)), 'W': dict(shut=('SI1', 'SI3'), lost=('XS1',)), 'T': dict(shut=('SI1', 'SIC', 'SC'), lost=('XS1',))}
def build():
    if 'XE' in g.NODES: return
    x.build(); g.NODES += NODES; g.NR += len(NODES); g.IX.update({k: i for i, k in enumerate(g.NODES)}); g.IX['T2b'] = g.IX['T3']; g.AREA = np.append(g.AREA, np.ones(len(NODES))*1e3); g.LOSS = np.append(g.LOSS, np.zeros(len(NODES))); g.NAME.update(NAME)
    for k, (_, lv, _) in g.SYS.items(): lv.update({q: 62. for q in NODES})
    g.E[:] = [(q[0], q[1], 'XE', *q[3:]) if q[0] in ('ZD4', 'ZG') else q for q in g.E]+[(l[0], l[1], l[2], 100., 10., 0, 0, 0) for l in works(ALT['P'])]; g.EID[:] = [q[0] for q in g.E]; v.LINK.update({l[0]: 56 for l in works(ALT['P'])}); g._P.clear()          # river and lake no longer end at the edge of the world
def storm(alt='T', cap=1., start=None, shut=(), lost=(), raised=0., opening=OPENING, limit=None, one_way=False, reach=0., hours=24, tail=144, **k):
    """Concept D with a receiver. cap: share of its area and inlets that is left. start: level to which it is already filled. shut: links without flow. lost: basins that cannot be used. raised: ground of the receiver higher than assumed. limit: most that the boundary lets out in m3/s. one_way: a flap keeps outside water out. reach: length of the river outside the world whose resistance lifts the water at the boundary; `south` is the level at its far end. k: as in diversion.storm."""
    build(); none = alt == '0'; a = ALT['T' if none else alt]; W = works(a); ids = {q: i for i, q in enumerate(g.EID)}; zi = np.array([ids[l[0]] for l in W]); names = [l[0] for l in W]; kind, wid, ln, rough, lev, one = (np.array([l[j] for l in W], float) for j in (3, 4, 5, 6, 7, 8)); wid[names.index('SO')] = opening; wid *= np.array([cap if q in INLET+('SC',) else 1. for q in names]); out = {'XS1': ('SI1', 'SI3', 'SV1', 'SV3', 'STP', 'STW', 'SR1'), 'XS2': ('SI2', 'SC', 'SV2', 'STP', 'STW', 'SR2')}; dead = {q for n in lost for q in out[n]} | (set(names)-{'SO'} if none else set()) | set(shut); wid[[q in dead for q in names]] = 0.
    if raised: lev[names.index('STP')] += raised
    ch, we, op = kind == CH, kind == WE, kind == OR; keep = g.AREA.copy(); lv = g.SYS['C'][1]; old = dict(lv); at = lambda q: g.IX[q]; ar = {'XS1': size(a['s1'])*cap, 'XS2': size(a['s2'])*cap if a['s2'] else 1e3, 'XSC': size(a['canal']) if 'canal' in a else 1e3, 'XE': 81*x.DL/2}
    if none: ar.update(XS1=1e3, XS2=1e3, XSC=1e3)
    for q in lost: ar[q] = 1e3
    for q, s in ar.items(): g.AREA[at(q)] = s
    lv.update(XS1=max(start or 0, a['y1']+raised), XS2=max(start or 0, a['y2']+raised), XSC=62., XE=62.); begin = {q: lv[q] for q in NODES}; real = g.Net; T = dict(t=0., vol=np.zeros(len(g.E)), top=dict(begin), when=dict.fromkeys(NODES, 0.), most=np.zeros(len(g.E)), h=dict(begin), rows=[], side=[]); zd, zg = ids['ZD4'], ids['ZG']; into = [ids[q] for q in ('SI1', 'SI2', 'SI3', 'SIC', 'SV1', 'SV2', 'SV3')]; so, y18 = ids['SO'], ids[f'Y{x.e.N:02d}']
    def edge(z, X, Y):
        """Controlled boundary: opening and outer river in series, then the flap and the limit."""
        if not (reach or one_way or limit): return z
        i = names.index('SO'); d = X[i]-Y[i]; D = max(1., Y[i]-56); A = 81*D; k1 = 1/max(.6*wid[i], 1e-9)**2/2/G; k2 = reach*.03**2/A**2/(A/(81+2*D))**(4/3); z[i] = 0. if wid[i] == 0 else d/np.sqrt(np.abs(d)+1e-4)/math.sqrt(k1+k2)
        if one_way: z[i] = max(z[i], 0.)
        if limit: z[i] = min(z[i], limit)
        return z
    ext = lambda q, y: y+q*abs(q)*reach*.03**2/(81*(y-56))**2/((81*(y-56))/(81+2*(y-56)))**(4/3); out_in = [0., 0.]
    class R(real):
        def flow(s, h, river):
            q = real.flow(s, h, river).copy(); H = np.append(h, river); X, Y = H[s.a][zi], H[s.b][zi]; d = X-Y; dep = np.maximum(np.maximum(X, Y)-lev, 0); A = wid*dep; z = np.zeros(len(zi)); z[ch] = A[ch]*(A[ch]/np.maximum(wid[ch]+2*dep[ch], 1e-9))**(2/3)/rough[ch]/np.sqrt(ln[ch])*d[ch]/np.sqrt(np.abs(d[ch])+1e-6); z[we] = x.weir(X[we], Y[we], wid[we], lev[we]); z[op] = .6*wid[op]*math.sqrt(2*G)*d[op]/np.sqrt(np.abs(d[op])+1e-4); z = edge(z, X, Y); q[zi] = np.where((one > 0) & (z < 0), 0, z); return q
        def step(s, h0, inflow, dt_, river, deep=0):
            h = real.step(s, h0, inflow, dt_, river, deep)
            if deep == 0:
                q = s.flow(h, river); out_in[0] += max(0., float(q[so]))*dt_; out_in[1] += max(0., -float(q[so]))*dt_; T['side'].append((round(float(q[so]), 2), round(ext(float(q[so]), river), 3), round(float(h[at('XE')]), 3))); T['vol'] += q*dt_; T['t'] += dt_/3600; T['most'] = np.maximum(T['most'], np.abs(q))
                for n in NODES:
                    y = float(h[at(n)]); T['h'][n] = y
                    if y > T['top'][n]+1e-9: T['top'][n], T['when'][n] = y, T['t']
                T['rows'].append((round(T['t'], 2), round(float(q[y18]), 1), round(float(q[zg]), 1), round(float(q[into].sum()), 1), round(float(q[so]), 1), *[round(float(h[at(n)]), 3) for n in ('XS1', 'XS2', 'XE', 'XD1')]))
            return h
    g.Net = R
    try: d = x.storm('D', hours=hours, tail=tail, **k)
    finally: g.Net = real; g.AREA[:] = keep; lv.clear(); lv.update(old)
    b = d['balance_Mm3']; V = lambda q: float(T['vol'][ids[q]])/1e6; mine = {n: ar[n]*(T['h'][n]-begin[n])/1e6 for n in NODES}; rain = (k.get('mm', 200)/1000)*sum(ar[n] for n in ('XS1', 'XS2'))/1e6; total = sum(b[q] for q in ('banjir_alami', 'hujan_di_tanah', 'hujan_di_air', 'pasokan')); rest = b['tidak_tercatat']+V('ZD4')+V('ZG')-V('SO')
    d['error'] = d['error']+(V('ZD4')+V('ZG')-V('SO'))/total; d['balance_Mm3'] = {**{q: w for q, w in b.items() if not q.startswith('keluar_') and q != 'tidak_tercatat'}, 'kota_dan_padang': b['kota_dan_padang']-sum(mine.values()), 'penerima': mine['XS1']+mine['XS2']+mine['XSC'], 'ujung_sungai': mine['XE'], 'keluar_tepi_selatan': V('SO'), 'tidak_tercatat': rest, 'datang_lewat_sungai': V(f'Y{x.e.N:02d}'), 'datang_dari_telaga_D': V('ZG'), 'masuk_penerima': sum(float(T['vol'][i]) for i in into)/1e6, 'hujan_di_penerima': rain}
    d['receiver'] = dict(alt=alt, area_km2=sum(ar[n] for n in ('XS1', 'XS2', 'XSC') if ar[n] > 1e4)/1e6, start=begin, top={n: round(q, 3) for n, q in T['top'].items()}, when={n: round(q, 1) for n, q in T['when'].items()}, end={n: round(q, 3) for n, q in T['h'].items()}, arrive_peak=round(max(r[1]+r[2] for r in T['rows']), 1), in_peak=round(max(r[3] for r in T['rows']), 1), out_peak=round(max(r[4] for r in T['rows']), 1), most={q: round(float(T['most'][ids[q]]), 1) for q in names}, vol={q: round(V(q), 3) for q in names}, lost=list(lost), used=[n for n in ('XS1', 'XS2') if ar[n] > 1e4], rows=T['rows'][5::6]); d['boundary'] = dict(limit=limit, one_way=one_way, reach=reach, opening=wid[names.index('SO')], far_level=k.get('south', 64. if k.get('start64') else 62.), out_Mm3=out_in[0]/1e6, back_in_Mm3=out_in[1]/1e6, over_bank_from_R4_Mm3=-sum(V(f'ZE{i}') for i in range(1, 5)), out_peak=max(v[0] for v in T['side']), out_least=min(v[0] for v in T['side']), out_end=T['side'][-1][0], outer_level_max=max(v[1] for v in T['side']), river_end_max=max(v[2] for v in T['side']), river_end_last=T['side'][-1][2], rows=[v for v in T['side']][5::6]); return d
def cases(a): return [('01', 'Penerima berfungsi normal', {}), ('02', 'Kapasitas tersisa 75%', dict(cap=.75)), ('03', 'Kapasitas tersisa 50%', dict(cap=.5)), ('04', 'Sudah terisi sampai Y 62', dict(start=62.)), ('05', 'Sudah terisi sampai Y 63', dict(start=63.)), ('06', 'Satu saluran masuk utama tersumbat', dict(shut=MAIN[a])), ('07', 'Semua saluran masuk tersumbat', dict(shut=INLET)), ('08', 'Saluran keluar tersumbat', dict(shut=('SO',))), ('09', 'Kanal atau saluran masuk dan waduk utama gagal bersamaan', JOINT[a]), ('10', 'Banjir 2.200, pengalihan hulu gagal', dict(closed=x.UP)), ('11', 'Banjir 2.200, hulu dan jalur timur gagal', dict(closed=x.UP, blocked=x.EAST)), ('12', 'Pengalihan hulu gagal dan saluran keluar tersumbat', dict(closed=x.UP, shut=('SO',))), ('13', 'Banjir surut dua kali lebih lambat', dict(fall=48., tail=216)), ('14', 'Tanah penerima 1 blok lebih tinggi', dict(raised=1.)), ('15', 'Kapasitas 50% dan saluran keluar tersumbat', dict(cap=.5, shut=('SO',)))]
S = [(a+i, l, dict(alt=a, **k)) for a in 'PWT' for i, l, k in cases(a)]+[('N01', 'Tanpa penerima, tepi selatan tertutup', dict(alt='0', shut=('SO',))), ('N02', 'Tanpa penerima, tepi selatan hanya dilewati aliran normal', dict(alt='0')), ('N03', 'Tanpa penerima, hanya aliran normal, 15 hari', dict(alt='0', tail=336)), ('N04', 'Tanpa penerima, hanya aliran normal, pengalihan hulu gagal', dict(alt='0', closed=x.UP)), *[(a+'16', 'Lima belas hari', dict(alt=a, tail=336)) for a in 'PWT'], *[(a+'17', 'Lima belas hari, saluran keluar tersumbat', dict(alt=a, tail=336, shut=('SO',))) for a in 'PWT'], ('T18', 'Badai rancangan 250', dict(alt='T', natural=250., tail=66)), ('T19', 'Tampungan D penuh dan penerima terisi sampai Y 62', dict(alt='T', full=True, start=62.)), ('T20', 'Kota sudah basah', dict(alt='T', **x.WET)), *[(f'T{21+j}', f'Alternatif D: {l}', dict(alt='T', **k)) for j, (i, l, k) in enumerate(q for q in x.cases('D') if q[0] in ('02', '03', '05', '06', '08', '09'))], ('Z01', 'Pemeriksaan: T01 dengan sel 50 blok', dict(alt='T', dx=50)), ('Z02', 'Pemeriksaan: T01 dengan langkah waktu setengah', dict(alt='T', dt=300))]
def job(a):
    i, l, k, P = a; d = storm(**k); np.savez_compressed(Path(P)/f'{i}.npz', htop=d['htop']); json.dump(dict(id=i, label=l, **{q: b for q, b in d.items() if q not in ('htop', 'hours', 'inputs', 'flows')}, inputs={'mm': 200, 'hours': 24, **k}), open(Path(P)/f'{i}.json', 'w', encoding='utf-8'), ensure_ascii=False, default=float); return i
build()
if __name__ == '__main__':
    P_ = sys.argv[sys.argv.index('--cache')+1]; Path(P_).mkdir(exist_ok=True); n = int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    with ProcessPoolExecutor(n) as Z:
        for i in Z.map(job, [(*s, P_) for s in S if not (Path(P_)/f'{s[0]}.json').exists()]): print(i, flush=True)
