#!/usr/bin/env python3
"""Tables of the extreme flood diversion study (PROPOSED). Usage: diversion_tables.py --cache FOLDER --out FOLDER"""
import csv, json, sys
from pathlib import Path
import numpy as np
import diversion as x, outlet_river as o, review_checks as rc
e, g, w, f = x.e, x.g, x.w, x.f; OUTER = 65.                               # design crest of the levees round the storage outside the map
OUT = ('XH1', 'XH2', *x.K, *x.F, 'XG'); load = lambda F: {s[0]: json.load(open(Path(F)/f'{s[0]}.json', encoding='utf-8')) for s in x.S}
COL = {'jam': 0, 'alami': 1, 'masuk': 2, 'H1': 3, 'H2': 4, 'K0': 5, 'F0': 6, 'F6': 7, 'K6': 8, 'G': 9, 'D4': 10, 'tepi': 11, 'P': 12, 'yH1': 13, 'yH2': 14, 'yK1': 15, 'yF1': 16, 'yF3': 17, 'yF6': 18, 'yG': 19, 'yD1': 20, 'yQ': 21, 'yQ9': 22, 'moat': 23}
def facts(d):
    q, t = d['outer']['highest'], d['top']; used = [k for k in OUT if not (k in x.K and d['outer']['alt'] != 'B') and not (k[:2] == 'XH' and d['outer']['alt'] not in 'CD')]; return dict(moat=round(max(t['MW'], t['ME'], t['L1']), 2), river=max(q[k] for k in e.Q), spill=d['outer']['hours']['sungai di atas Y 64'], outer=max(q[k] for k in used), where=max(used, key=lambda k: q[k]), P=q['XP'], over=max(d['over63']['MW'], d['over63']['ME']))
def verdict(d):
    """Not safe unless every limit is kept: moat and lakes at 63, the river inside its banks, the outer levees not overtopped, and the balance closed."""
    if abs(d['error']) > 1e-6: return 'TIDAK SAH, neraca tidak menutup'
    a = facts(d); return 'GAGAL, moat di atas 63' if a['moat'] > 63.005 else 'MELUAP' if a['spill'] > 0 or a['outer'] > OUTER or a['P'] > x.LEVEE else 'TERPENUHI'
def roads(npz):
    """Length of canonical road in the map with more than 5 and more than 30 cm of water."""
    h = np.load(npz)['htop']; dx = 10000//h.shape[0]; out = [0, 0]
    for p, _ in w.ROADS.values():
        for a, b in zip(p, p[1:]):
            L = np.hypot(b[0]-a[0], b[1]-a[1]); n = max(1, int(L/25))
            for i in range(n): s = (i+.5)/n; q = h[min(h.shape[0]-1, int((a[1]+(b[1]-a[1])*s)//dx)), min(h.shape[1]-1, int((a[0]+(b[0]-a[0])*s)//dx))]; out[0] += (q > .05)*L/n; out[1] += (q > .30)*L/n
    return [round(v) for v in out]
def volumes(d):
    r = np.array(d['outer']['rows'], float); go = np.maximum(r[:, [COL[k] for k in ('H1', 'H2', 'K0', 'F0')]], 0); s = go.sum(1); return dict(peak=round(float(s.max())), volume=round(float(s.sum())*3600/1e6, 1), hours=int((s > 1).sum()))
def write(P, name, head, rows):
    with open(Path(P)/name, 'w', encoding='utf-8-sig', newline='') as p: q = csv.writer(p); q.writerow(head); q.writerows(rows)
def main():
    F, P = (Path(sys.argv[sys.argv.index(a)+1]) for a in ('--cache', '--out')); D = load(F); area = {k: x.size(b) for k, b in (('H1', x.H1_BOX), ('H2', x.H2_BOX), ('F', x.F_BOX), ('G', x.G_BOX))}; rows, bal, hit = [], [], []
    for i, l, k in x.S:
        d = D[i]; a, q, b = facts(d), d['outer']['highest'], d['balance_Mm3']; v = volumes(d); rows.append([i, d['outer']['alt'], l, verdict(d), a['moat'], a['over'], a['river'], a['spill'], d['outer']['into_peak'], v['peak'], v['volume'], v['hours'], a['P'], q['XH1'], q['XH2'], q['XK1'], q['XF1'], q['XF6'], q['XG'], q['XD1'], a['outer'], round(d['peak']*100), *[z[0] for z in d['zones'].values()], d['top']['G1'], b['lewat_tepi_timur_sungai'], f"{abs(d['error']):.0e}"]); bal.append([i, l, *b.values()])
        if i[0] in 'DE' and i not in ('D22',): j = o.outlet(d); pl = rc.places(F/f'{i}.npz'); rd = roads(F/f'{i}.npz'); hit.append([i, l, *[z[0] for z in d['zones'].values()], *[z[2] for z in d['zones'].values()], round(d['peak']*100), a['moat'], a['over'], j['foot_channel_max'] if isinstance(j, dict) and 'foot_channel_max' in j else list(j.values())[2], d['top']['G1'], *rd, len(pl), '; '.join(f'{m} {c}' for m, c in pl[:6]) or 'tidak ada'])
    zone = ('forbidden_city', 'imperial_city', 'inner_city', 'outer_city', 'expansion')
    write(P, 'DIVERSION_SCENARIOS.csv', ['id', 'alternative', 'scenario', 'verdict', 'moat_max', 'hours_moat_above_63', 'river_max_in_map', 'hours_river_above_64', 'peak_into_map_m3s', 'peak_diverted_m3s', 'diverted_Mm3', 'hours_diverting', 'weir_pool_max', 'retention_west_max', 'retention_east_max', 'canal_max', 'plain_north_max', 'plain_south_max', 'lake_max', 'downstream_river_max', 'outer_storage_max', 'deepest_ground_cm', *[f'wet_{z}_pct' for z in zone], 'east_garden_max', 'over_east_bank_Mm3', 'balance_error'], rows)
    write(P, 'DIVERSION_BALANCE.csv', ['id', 'scenario', *[f'{k}_Mm3' for k in D['D01']['balance_Mm3']]], bal)
    write(P, 'AFFECTED_AREA.csv', ['id', 'scenario', *[f'wet_{z}_pct' for z in zone], *[f'over_15cm_{z}_pct' for z in zone], 'deepest_cm', 'moat_max', 'hours_jingshan_outlet_shut', 'jingshan_foot_channel_max_first_42h', 'east_garden_max', 'road_over_5cm_blocks', 'road_over_30cm_blocks', 'named_places_wet', 'worst_places_cm'], hit)
    alt = []
    for a in 'ABCD':
        d, v, c = D[a+'01'], volumes(D[a+'01']), x.ALT[a]; b = d['balance_Mm3']; q = d['outer']['highest']; room = lambda k, bed, top=64.: area[k]*(top-bed)/1e6; use = (['H1', 'H2'] if c['h1'] else [])+(['F', 'G'] if c['f'] else []); bed = {'H1': x.HGROUND, 'H2': x.HGROUND, 'F': sum(x.FGROUND)/2, 'G': x.GGROUND}; land = sum(area[k] for k in use)+c['k']*x.KL*6; cap = sum(room(k, bed[k]) for k in use); S = [D[f'{a}{n:02d}'] for n in range(1, 13)]; ok = [f'{n:02d}' for n, s in enumerate(S, 1) if verdict(s) == 'TERPENUHI']; bad = [f'{n:02d}' for n, s in enumerate(S, 1) if verdict(s)[0] == 'G']
        kept = b['retensi_utara']+b['dataran_timur']+b['telaga_tenggara']+b['kanal_pengalih'] if a != 'B' else b['kanal_pengalih']; alt.append([a, x.TITLE[a], v['peak'], v['volume'], v['hours'], {'A': 'mercu 63,2; tanah 61,5 sampai 60', 'B': 'mercu 63,2; dasar 57', 'C': 'mercu 63,2; tanah 60,5', 'D': 'mercu 63,2 lalu 63,5; tanah 61,5 sampai 60'}[a], round(cap, 1), round(max(facts(d)['outer'], 0), 2), round(kept, 1), round(b['keluar_kanal_pengalih'], 1), round(b['keluar_pelimpah_telaga'], 1), round(b['keluar_sungai_hilir'], 1), round(land/1e6, 1), round(sum(area[k]*(64-bed[k]) for k in use)/1e6+c['k']*7*x.KL*6/1e6, 1), len([n for n in ok if int(n) <= 10]), ' '.join(ok), ' '.join(bad) or '-'])
    write(P, 'ALTERNATIVES.csv', ['alternative', 'name', 'peak_diverted_m3s', 'diverted_Mm3', 'hours_diverting', 'levels', 'storage_to_Y64_Mm3', 'outer_level_max', 'kept_outside_after_168h_Mm3', 'left_by_canal_Mm3', 'left_by_lake_spill_Mm3', 'left_by_river_Mm3', 'land_km2', 'digging_if_ground_is_Y64_Mm3', 'required_cases_kept_of_10', 'cases_kept', 'cases_with_moat_above_63'], alt)
    dry = []
    for i, hrs in (('D01', 168), ('D22', 360)):
        end = D[i]['outer']['end']
        for k, n, bed in (('XH1', 'Retensi utara, barat sungai', x.HGROUND), ('XH2', 'Retensi utara, timur sungai', x.HGROUND), ('XF3', 'Dataran timur, ruas 3', x.FGROUND[0]+(x.FGROUND[1]-x.FGROUND[0])*.4), ('XG', 'Telaga tenggara', x.GGROUND)): y = end[k]; dep = max(0, min(y, 62.02)-bed); dry.append([i, hrs, n, y, bed, round(max(0, y-62.02), 2), round(dep, 2), *[round(dep*1000/m) for m in (5, 10, 20)]])
    write(P, 'DRAINING.csv', ['id', 'hour', 'place', 'level', 'ground', 'above_outlet_62_02', 'below_outlet', 'days_at_5mm', 'days_at_10mm', 'days_at_20mm'], dry)
    write(P, 'HYDROGRAPH.csv', ['hour', 'natural', 'into_map', 'to_retention_west', 'to_retention_east', 'to_canal', 'to_plain', 'plain_to_lake', 'canal_out', 'lake_spill', 'river_out', 'over_east_bank', 'weir_pool', 'retention_west', 'retention_east', 'canal', 'plain_1', 'plain_3', 'plain_6', 'lake', 'river_downstream', 'river_north', 'river_at_W17', 'moat'], D['D01']['outer']['rows'][::3])
    vol = []; r = lambda b: b
    for s, st in ((0, 175.7), (250, 126.6), (500, 90.1), (750, 61.9), (1000, 40.1), (1250, 23.5), (1500, 11.4), (1750, 3.4), (1950, 0.)):
        wv = x.e.wave(peak=x.FLOOD); t = np.arange(0, 240, .05); ex = np.array([wv(a)-x.CAP for a in t]); y = m = 0.
        for q in ex: y = max(0., y+(q-s)*180); m = max(m, y)
        vol.append([s, round(m/1e6, 1), round(float((ex > s).sum()*.05), 1)])
    write(P, 'STORAGE_NEED.csv', ['steady_release_outside_m3s', 'storage_needed_Mm3', 'hours_above_release'], vol)
    print(*alt, *dry, *vol, *hit, sep='\n'); [print(z[0], z[3], z[4:9], z[20]) for z in rows]
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
