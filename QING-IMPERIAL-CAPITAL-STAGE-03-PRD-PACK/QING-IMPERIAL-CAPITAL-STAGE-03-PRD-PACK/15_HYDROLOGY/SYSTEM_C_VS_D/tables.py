#!/usr/bin/env python3
"""Tables of the C and D comparison (PROPOSED). Usage: tables.py --cache FOLDER --out FOLDER"""
import csv, json, sys
from pathlib import Path
import scenarios as sc, impacts as im, gravity_network as g, water_network as w
ORDER = [c for c, *_ in sc.S]+[c for c, *_ in sc.SAME]
def load(F, i): return json.load(open(Path(F)/f'{i}.json', encoding='utf-8'))
def row(d):
    t = d['top']; m = max(t['MW'], t['ME']); q = d['qmax']; lim = max(m, t['L1'])
    return [d['id'], d['system'], d['label'], t['S3'], t['L1'], m, t['G1'], t['J4'], t['J6'], t['B1'], max(d['over63']['MW'], d['over63']['ME']), max(d['over64']['MW'], d['over64']['ME']), 'ya' if lim <= 63.005 else 'TIDAK', round(d['runoff']/1e6, 2), round(d['pool_rain']/1e6, 2), round(d['river']/1e6, 2), round(d['stored']/1e6, 2), round(d['ground']/1e6, 3), d['inmax'], round(q['W17']+q['W21']+q['D05']+q['I1b']+q['I03'], 1), q['W22'], round(d['peak']*100, 1), *[v[0] for v in d['zones'].values()], f"{abs(d['error']):.0e}", f"{d['worst']:.0e}"]
HEAD = ['id', 'system', 'scenario', 'shichahai', 'imperial_lakes', 'palace_moat', 'east_garden', 'main_canal', 'city_moat', 'south_basin', 'moat_hours_above_63', 'moat_hours_above_63_9', 'limit_63_kept', 'runoff_Mm3', 'rain_on_water_Mm3', 'net_to_river_Mm3', 'change_in_storage_Mm3', 'left_on_ground_Mm3', 'peak_inflow_m3s', 'peak_river_gates_m3s', 'peak_overflow_W22_m3s', 'deepest_on_ground_cm', 'wet_forbidden_city', 'wet_imperial_city', 'wet_inner_city', 'wet_outer_city', 'wet_expansion', 'balance_error_share', 'worst_step_error_m3s']
def spill():
    """Capacity of the emergency overflow: level in the city moat against the flow over its fixed crest at Y 62.6, south basin below the crest."""
    return [[lv, round(1.7*g.SPILL['width']*(lv-g.SPILL['crest'])**1.5, 1)] for lv in (62.7, 62.8, 63., 63.25, 63.5, 64.)]
def write(F, O):
    ids = sorted((p.stem for p in Path(F).glob('*.json')), key=lambda k: (k[0] in 'DQ', k)); D = {i: load(F, i) for i in ids}; tops = {s: max(max(D[c+s]['top']['MW'], D[c+s]['top']['ME']) for c in ORDER) for s in 'CD'}; rule, can = im.canon(); lv = {s: im.level(s) for s in 'CD'}; alt = g.Net('D', 62.); h = alt.steady()
    T = [('ALL_SCENARIOS.csv', HEAD, [row(D[i]) for i in ids]), ('LEVELS.csv', ['node', 'name', 'C', 'D', 'D_if_downstream_stays_62', 'bed_C', 'bed_D'], [[k, g.NAME[k], round(lv['C'][k], 2), round(lv['D'][k], 2), round(float(h[g.IX[k]]), 2), im.BED[k], im.BED[k]-(k in im.LOWER)] for k in g.NODES]), ('STORAGE.csv', ['group', 'area_1000m2', *[f'{s}_{x}_1000m3' for s in 'CD' for x in ('normal', 'to_63', 'to_bank')]], im.storage()), ('FLOW_CHECK.csv', ['system', 'river', 'channel', 'level_up', 'level_down', 'flow_m3s', 'direction'], [[s, r, *z] for s, r in (('C', 62.), ('D', 61.), ('D', 62.)) for z in flows(s, r)]), ('EXTRA_WORK_FOR_D.csv', ['work', 'blocks'], im.earthwork()), ('CONTROLLED_DROPS.csv', ['channel', 'from', 'to', 'C_drop', 'C_speed_m_s', 'D_drop', 'D_speed_m_s'], im.drops()), ('FIVE_BRIDGES.csv', ['bridge', 'channel', 'x', 'z', 'ramp_room', 'deck_y', 'underside_y', 'C_clear', 'D_clear'], im.bridges()), ('UNDERGROUND.csv', ['room', 'floor', *[f'{s}_{x}' for s in 'CD' for x in ('leak_m3_day', 'workers', 'sump_days', 'days_to_one_block_without_pumps')]], im.underground()), ('JINGSHAN_WALLS.csv', ['system', 'state', 'moat', 'design', 'wall', 'sliding', 'overturning', 'bearing', 'result'], im.walls(tops)), ('CANONICAL_CHANGES.csv', ['system', 'record', 'level_now', 'bed_now', 'level_needed', 'bed_needed', 'validator_rule'], can), ('OVERFLOW_CAPACITY.csv', ['city_moat_level', 'capacity_m3s'], spill())]
    for f, hd, rw in T:
        with open(Path(O)/f, 'w', encoding='utf-8-sig', newline='') as o: x = csv.writer(o); x.writerow(hd); x.writerows(rw)
    return D, tops
def flows(s, r):
    n = g.Net(s, r); h = n.steady(); q = n.flow(h, r); H = list(h)+[r]; return [[e[0], round(float(H[n.a[i]]), 4), round(float(H[n.b[i]]), 4), round(float(q[i]), 4), 'cadangan banjir' if e[0] == 'W22' else 'sesuai' if q[i] > 1e-4 else 'BERBALIK' if q[i] < -1e-4 else 'DIAM'] for i, e in enumerate(g.E)]
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); D, t = write(*(sys.argv[sys.argv.index(a)+1] for a in ('--cache', '--out'))); print('highest moat', t, 'worst balance', max(abs(d['error']) for d in D.values()), 'worst step', max(d['worst'] for d in D.values()), 'runs', len(D))
