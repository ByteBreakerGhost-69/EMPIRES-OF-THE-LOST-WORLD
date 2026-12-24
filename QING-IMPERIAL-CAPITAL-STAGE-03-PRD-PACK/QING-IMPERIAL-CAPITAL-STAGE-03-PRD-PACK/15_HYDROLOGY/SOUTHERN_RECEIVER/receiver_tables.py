#!/usr/bin/env python3
"""Tables of the southern receiver study (PROPOSED). Usage: receiver_tables.py --cache FOLDER --out FOLDER"""
import csv, json, sys
from pathlib import Path
import numpy as np
import receiver as r, diversion_tables as tb, outlet_river as o, review_checks as rc
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'FLOOD_RESERVATION_PROPOSAL'))
import reservation as z
x, e = r.x, r.x.e; FULL = 64.; load = lambda F: {s[0]: json.load(open(Path(F)/f'{s[0]}.json', encoding='utf-8')) for s in r.S}
basins = lambda a: [(k, r.ALT[a][b], r.ALT[a][y]) for k, b, y in (('XS1', 's1', 'y1'), ('XS2', 's2', 'y2')) if r.ALT[a][b]]; area = lambda a: sum(r.size(b) for _, b, _ in basins(a))/1e6; canal = lambda a: r.size(r.ALT[a]['canal'])/1e6 if 'canal' in r.ALT[a] else 0.
def volume(a, top, cap=1.): return sum(r.size(b)*cap*max(0, top-y) for _, b, y in basins(a))/1e6
def facts(d):
    t, h, q = d['top'], d['outer']['highest'], d['receiver']; return dict(moat=round(max(t['MW'], t['ME'], t['L1']), 2), over=max(d['over63']['MW'], d['over63']['ME']), river=max(h[k] for k in e.Q), spill=d['outer']['hours']['sungai di atas Y 64'], south=max(h[f'XD{i}'] for i in range(1, 5)), basin=round(max([q['top'][n] for n in q['used']] or [0]), 2))
def receiver_ok(d): a = facts(d); return abs(d['error']) < 1e-6 and a['basin'] <= FULL and a['south'] <= FULL+.001
def verdict(d):
    if abs(d['error']) > 1e-6: return 'TIDAK SAH, neraca tidak menutup'
    a = facts(d); return 'GAGAL, moat di atas 63' if a['moat'] > 63.005 else 'MELUAP' if a['spill'] > 0 or not receiver_ok(d) else 'TERPENUHI'
def write(P, name, head, rows):
    with open(Path(P)/name, 'w', encoding='utf-8-sig', newline='') as p: q = csv.writer(p); q.writerow(head); q.writerows(rows)
def fill(d):
    """Hours until 95% of the rise of the receiver is reached."""
    q = d['receiver']; n = q['used'][0]; c = 5+['XS1', 'XS2'].index(n); lo, hi = q['start'][n], q['top'][n]; return next((round(v[0]) for v in q['rows'] if v[c] >= lo+.95*(hi-lo)), '')
def overlap():
    """Land of each design by zone of the reservation proposal, in km2."""
    g = z.grid(); out = []
    for a in r.ALT:
        m = np.zeros(g.shape, bool)
        for b in [b for _, b, _ in basins(a)]+([r.ALT[a]['canal']] if canal(a) else []): m[(b[2]-z.JAVA[2])//z.DX:(b[3]-z.JAVA[2])//z.DX, (b[0]-z.JAVA[0])//z.DX:(b[1]-z.JAVA[0])//z.DX] = True
        k = {z.IDS[i]: int((g[m] == i).sum())/z.KM2 for i in np.unique(g[m])}; d2 = z.areas()['D2']; d1 = z.areas()['D1']; out.append([a, r.ALT[a]['name'], sum(k.values()), k.get('D2', 0.), sum(v for q, v in k.items() if q[0] in 'RJL'), sum(v for q, v in k.items() if q[0] == 'U'), d2-k.get('D2', 0.), d1+d2-k.get('D2', 0.)])
    return out
def main():
    F, P = (Path(sys.argv[sys.argv.index(q)+1]) for q in ('--cache', '--out')); D = load(F); rows, bal = [], []
    for i, l, k in r.S:
        d = D[i]; a, q, b = facts(d), d['receiver'], d['balance_Mm3']; j = o.outlet(d); hrs = d['inputs'].get('hours', 24)+d['inputs'].get('tail', 144); used = q['used']; rows.append([i, k['alt'], l, verdict(d), 'ya' if receiver_ok(d) else 'TIDAK', a['moat'], a['over'], a['river'], a['spill'], a['south'], *[round(q['top'][n], 2) if n in used else '' for n in ('XS1', 'XS2')], *[round(q['end'][n], 2) if n in used else '' for n in ('XS1', 'XS2')], q['arrive_peak'], q['in_peak'], q['out_peak'], round(b['datang_lewat_sungai']+b['datang_dari_telaga_D'], 1), round(b['masuk_penerima'], 1), round(b['hujan_di_penerima'], 1) if used else 0, round(b['penerima'], 1) if used else 0, round(b['keluar_tepi_selatan'], 1), round(15*hrs*3600/1e6, 1), fill(d) if used else '', max(q['when'][n] for n in used) if used else '', d['outer']['highest']['XG'], round(d['peak']*100), len(rc.places(F/f'{i}.npz')), d['top']['G1'], f"{abs(d['error']):.0e}"]); bal.append([i, l, *[round(v, 3) for v in b.values()]])
    write(P, 'RECEIVER_SCENARIOS.csv', ['id', 'alternative', 'scenario', 'verdict_whole_system', 'receiver_kept', 'moat_max', 'hours_moat_above_63', 'river_max_in_map', 'hours_river_above_64', 'river_max_in_south', 'basin1_max', 'basin2_max', 'basin1_end', 'basin2_end', 'arrive_peak_m3s', 'inflow_peak_m3s', 'edge_outflow_peak_m3s', 'arrived_Mm3', 'taken_in_Mm3', 'rain_on_receiver_Mm3', 'stored_Mm3', 'left_at_edge_Mm3', 'normal_flow_same_time_Mm3', 'hours_to_95pct', 'hour_of_peak', 'south_east_lake_max', 'deepest_ground_cm', 'named_places_wet', 'east_garden_max', 'balance_error'], rows); write(P, 'RECEIVER_BALANCE.csv', ['id', 'scenario', *[f'{k}_Mm3' for k in D['T01']['balance_Mm3']]], bal)
    lap = {v[0]: v for v in overlap()}; alt = []
    for a in 'PWT': A = r.ALT[a]; n, c = D[a+'01'], D[a+'08']; q = n['receiver']; ok = [m for m, _, _ in r.cases(a) if receiver_ok(D[a+m])]; whole = [m for m, _, _ in r.cases(a) if verdict(D[a+m]) == 'TERPENUHI']; dig = sum(r.size(b)*(64-A[f'bed{i}']) for i, b in ((1, A['s1']), (2, A['s2'])) if b)/1e6+canal(a)*7; alt.append([a, A['name'], lap[a][2], ' dan '.join(dict.fromkeys(f'{y:g}' for _, _, y in basins(a))), ' dan '.join(dict.fromkeys(f'{A[k]:g}' for k, s in (('bed1', 's1'), ('bed2', 's2')) if A[s])), round(volume(a, 62.02), 1), round(volume(a, 63.), 1), round(volume(a, 64.), 1), q['in_peak'], q['out_peak'], round(n['balance_Mm3']['penerima'], 1), round(c['balance_Mm3']['penerima'], 1), fill(D[a+'16']), D[a+'16']['receiver']['when']['XS1'], round(max(D[a+'16']['receiver']['top'][m] for m in q['used']), 2), round(max(D[a+'17']['receiver']['top'][m] for m in q['used']), 2), round(dig, 1), len(ok), ' '.join(ok), len(whole), ' '.join(whole), lap[a][7]])
    write(P, 'RECEIVER_ALTERNATIVES.csv', ['alternative', 'name', 'area_km2', 'start_level', 'bed', 'volume_to_62_02_Mm3', 'volume_to_63_Mm3', 'volume_to_64_Mm3', 'inflow_peak_m3s', 'edge_outflow_peak_m3s', 'stored_168h_Mm3', 'stored_168h_outlet_shut_Mm3', 'hours_to_95pct', 'hour_of_peak', 'level_max_15_days', 'level_max_15_days_outlet_shut', 'digging_if_ground_is_Y64_Mm3', 'cases_receiver_kept', 'receiver_cases', 'cases_whole_system_kept', 'whole_cases', 'developable_left_km2'], alt)
    write(P, 'RECEIVER_LAND.csv', ['alternative', 'name', 'area_km2', 'in_D2_km2', 'in_reservation_km2', 'in_uncertain_km2', 'D2_left_km2', 'developable_left_km2'], overlap()); old = {q['id']: q for q in csv.DictReader(open(Path(x.__file__).parent/'DIVERSION_SCENARIOS.csv', encoding='utf-8-sig'))}
    write(P, 'EFFECT_ON_CONCEPT_D.csv', ['case_of_D', 'scenario', 'moat_edge_at_62', 'moat_with_receiver', 'river_edge_at_62', 'river_with_receiver', 'verdict_before', 'verdict_with_receiver'], [[p, old[p]['scenario'], old[p]['moat_max'], facts(D[q])['moat'], old[p]['river_max_in_map'], facts(D[q])['river'], old[p]['verdict'], verdict(D[q])] for p, q in (('D01', 'T01'), ('D02', 'T21'), ('D03', 'T22'), ('D04', 'T10'), ('D05', 'T23'), ('D06', 'T24'), ('D07', 'T11'), ('D08', 'T25'), ('D09', 'T26'), ('D10', 'T20'), ('D11', 'T13'), ('D21', 'T18'))])
    write(P, 'RECEIVER_HYDROGRAPH.csv', ['hour', 'river_from_map_m3s', 'from_south_east_lake_m3s', 'into_receiver_m3s', 'out_at_edge_m3s', 'lake_level', 'plain_level', 'river_end_level', 'river_north_end_of_south_reach'], D['T16']['receiver']['rows'][::3]); print(*alt, *overlap(), sep='\n'); [print(*v[:14], v[17:22], v[23:25], v[25], sep=' | ') for v in rows]
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
