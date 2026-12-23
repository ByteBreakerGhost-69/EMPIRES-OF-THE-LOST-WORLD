#!/usr/bin/env python3
"""ADR-007 reconciliation (PROPOSED): elevation table, storage, river direction, five bridges, slope of Jingshan and drainage of the underground rooms.
1 block = 1 m; flows, soil and leakage are ASSUMPTIONS. Reads project data only. Usage: reconciliation.py [--cache FOLDER --out FOLDER]"""
import csv, glob, json, math, sys
from pathlib import Path
import water_network as w, gravity_network as g, wall_reaudit as wa
BODY = [('Sungai Timur', None, 56, 'kanonis 62', 'sungai'), ('Reservoir Barat Laut', 'R1', 57, 'baru', 'tanggul Y 66'), ('Pintu air barat laut', 'J1', 58, 'baru', 'ambang'), ('Shichahai: Jishuitan, Houhai, Qianhai', 'S3', 58, 'baru', 'ambang di W06, W15'), ('Beihai, Zhonghai, Nanhai', 'L1', 57, 'baru', 'ambang di W09, W13'), ('Moat istana, sisi barat', 'MW', 57, 'baru', 'ambang di W10, W11, dan jalan Shenwumen'), ('Air Emas Dalam', 'IG', 58, 'baru', 'ambang di masukan'), ('Moat istana, sisi timur', 'ME', 57, 'baru', 'ambang di W12'), ('Air Emas Luar', 'J2', 57, 'baru', 'tanpa pintu'), ('Yuhe, sampai Taman Timur', 'JY', 57, 'baru', 'ambang'), ('Lingkar Taman Timur', 'G1', 57, 'kanonis 62', 'ambang di keluaran'), ('Kanal buangan utama', 'J4', 56, 'baru', 'pintu satu arah'), ('Moat kota', 'J6', 57, 'baru', 'pintu satu arah'), ('Drainase kotor Outer City', 'J8', 57, 'baru', 'tanpa pintu'), ('Kolam pengendap selatan', 'B1', 56, 'baru', 'pintu satu arah'), ('Kanal irigasi', 'J9', 57, 'baru', 'ambang dan pintu satu arah')]
def elevations(tops=None):
    """Normal operating level in the four systems, the block layer that shows in the game, bed, freeboard and highest level of the storm runs."""
    r = []
    for nm, k, bed, src, ctl in BODY:
        v = [g.SYS[s][2] if k is None else round(float(g.proof(s)[1][g.IX[k]]), 2) for s in 'ABCD']; c = v[2]; bank = 66 if k == 'R1' else 64; r.append([nm, *v, 62 if k is None else int(c+1e-6), bed, round(c-bed, 2), bank, round(bank-c, 2), *([t.get(k, '') if k else '' for t in tops] if tops else []), src, ctl])
    return r
def storage():
    """Room between the normal level and Y 63 and Y 64, in thousand m3, for the systems A, C and D."""
    r = []; grp = [('Shichahai', ('J1', 'S1', 'S2', 'S3')), ('Danau kekaisaran', g.LAKE), ('Moat istana dan Air Emas Dalam', ('MW', 'IG', 'ME')), ('Air Emas Luar, Yuhe, taman, kanal buangan', ('J2', 'J3', 'JY', 'J4', 'G1')), ('Moat kota', ('J5', 'J6')), ('Drainase dan kolam selatan', ('J7', 'J8', 'B1')), ('Irigasi', ('J9', 'JN'))]
    for nm, ks in grp: a = [(g.AREA[g.IX[k]], k) for k in ks]; r.append([nm, round(sum(x for x, _ in a)/1000), *[round(sum(x*max(0, top-g.SYS[s][1][k]) for x, k in a)/1000) for s in 'ACD' for top in (63, 64)]])
    r.append(['Jumlah', *[sum(x[i] for x in r) for i in range(1, 8)]]); return r
def river():
    """River level at three outfalls when the south end is held at Y 62 and the river runs north to south; and the flow at which the main outfall loses its head."""
    at = {'W17': 9500-4503, 'W21': 9500-5560, 'D05': 9500-7620, 'hulu': 9000}; rows = []
    for q in (10, 25, 50, 75, 100, 150, 200): p = g.backwater(q, 62.); f = lambda d: round(min(p, key=lambda t: abs(t[0]-d))[1], 3); rows.append([q, *[f(d) for d in at.values()]])
    def limit(head, down=62., bed=56.): lo, hi = 1, 600
    out = {}
    for s in 'ABCD':
        n, h, *_ = g.proof(s); head = float(h[g.IX['J4']])-n.river0; lo, hi = 0., 600.
        for _ in range(30): m = (lo+hi)/2; p = g.backwater(m, n.river0, bed=n.river0-6); y = min(p, key=lambda t: abs(t[0]-at['W17']))[1]-n.river0; lo, hi = (m, hi) if y < head else (lo, m)
        out[s] = round(lo)
    return rows, out
BRIDGE = [('W14', 'poros', "Sumbu upacara, depan Tian'anmen", 'J3'), ('W15', 'poros', 'Jembatan Wanning', 'JY'), ('W15', 'garden', 'Jalan taman di Yuhe', 'J4'), ('W20', 'south', 'Jalan upacara selatan di moat kota', 'J5'), ('W20', 'poros', 'Sumbu upacara, depan Zhengyangmen', 'J5')]
def bridges(top=None):
    """What each of the five short bridges can reach at a slope of 1:16. Deck one block thick."""
    r = []
    for c, road, nm, node in BRIDGE:
        x = next(q for q in w.ramps() if q[0] == c and q[1].startswith(road)); room = min(x[6], x[7]); rise = room//16; under = 63+rise; lv = g.SYS['C'][1][node]; r.append([nm, c, x[2], x[3], x[4], x[5], room, 64+rise, under, round(under-lv, 1), under-63, under-64, 64, room-64, 'tidak'])
    return r
def slope():
    """Surface sliding of the 1:2 slope, two blocks deep: friction, cohesion, share of pore water."""
    b = math.atan(.5); return [[phi, c, ru, round(c/(19*2*math.sin(b)*math.cos(b))+math.tan(math.radians(phi))/math.tan(b)*(1-ru/math.cos(b)**2), 2)] for phi, c in ((30, 0), (30, 5), (30, 10), (28, 10), (35, 5)) for ru in (0, .15, .3)]
ROOMS = [('Ruang bawah tanah History Hall lama', 1201, 901, 52), ('Konsep kompleks, lantai Y 48', 301, 241, 48), ('Konsep kompleks, lantai Y 32', 301, 241, 32), ('Konsep kompleks, lantai Y 16', 301, 241, 16), ('Konsep kompleks, lantai Y 0', 301, 241, 0), ('Imperial Vault lama, lantai Y -56', 301, 241, -56)]
OUT_Y, STAGE, MAN = 65, 4, 37.5                                            # discharge lip above the highest flood; lift per chain pump; useful watts of one worker
def underground():
    """Leak through a one-block clay-lined shell (1e-9 m/s) and through a failed lining (1e-7), then lift, stages, workers and sump."""
    r = []
    for nm, a, b, y in ROOMS:
        def leak(k): return k*sum((62-(z+.5))*2*(a+b) for z in range(y, 62))+k*(62-y)*a*b
        lift = OUT_Y-(y-3); q, bad = leak(1e-9), leak(1e-7); r.append([nm, y, 62-y, round(q*86400, 1), round(bad*86400), lift, math.ceil(lift/STAGE), round(9810*q*lift/MAN, 1), round(9810*bad*lift/MAN), round(q*86400*3)])
    return r
def main():
    print('elevations'); [print('  ', *x) for x in elevations()]; print('storage'); [print('  ', *x) for x in storage()]; a, b = river(); print('river: flow, level at W17, W21, D05, north end'); [print('  ', *x) for x in a]; print('flow at which the main outfall stops', b); print('bridges'); [print('  ', *x) for x in bridges()]; print('slope'); [print('  ', *x) for x in slope()]; print('underground: floor, head, m3/day, failed lining m3/day, lift, stages, workers, workers failed, sump m3'); [print('  ', *x) for x in underground()]
def register():
    """Every basin and channel with inlet, outlet, operating level, bed, upkeep strip, control and function."""
    _, h, rows, *_ = g.proof('C'); lv = {k: round(float(h[i]), 2) for k, i in g.IX.items()}; lv['MO'] = f"{lv['MW']:.2f} barat, {lv['ME']:.2f} timur"; q = {x[0]: round(float(x[6]), 3) for x in rows}; r = []
    for x in w.register(): k = x[0]; r.append([k, x[1], x[2], x[3], x[4], x[5], lv.get(k, lv.get(g.OWN.get(k), 64.0 if k in ('W01', 'W02') else '')), *x[7:], q.get(k, '')])
    r.append(['W22', 'Pelimpah darurat moat kota ke kolam selatan', 'saluran', 'EXPANDED_CANON', 'J6', 'J8', g.SPILL['crest'], g.SPILL['bed'], 1853*21, 21, 5, 'ambang tetap Y 62,6 dan pintu satu arah', 'Hanya saat banjir', 0]); return r
def scenarios(cache):
    r = []
    for f in sorted(glob.glob(str(Path(cache)/'*.json'))):
        d = json.load(open(f, encoding='utf-8')); t = d['top']; hi = max(t['L1'], t['MW'], t['ME']); r.append([d['id'], d['system'], d['label'], t['S3'], t['L1'], t['ME'], t['J4'], t['J6'], t['B1'], d['over63']['ME'], d['over64']['ME'], round(d['runoff']/1e6, 2), round(d['pool_rain']/1e6, 2), round(d['river']/1e6, 2), round(d['stored']/1e6, 2), round(d['ground']/1e6, 3), round(d['peak']*100, 1), *[v[0] for v in d['zones'].values()], 'ya' if hi <= 63.005 else 'TIDAK', f"{abs(d['error']):.0e}"])
    return r
def write(cache, F):
    H = ('A', 'B', 'C', 'D'); a, b = river(); tops = [json.load(open(Path(cache)/f'{k}.json', encoding='utf-8'))['top'] for k in ('H2', 'T1', 'T2')]
    T = [('ELEVATIONS_BY_SYSTEM.csv', ['water_body', *[f'normal_{s}' for s in H], 'block_layer_C', 'bed', 'depth_C', 'bank', 'freeboard_C', 'top_200mm_open', 'top_100mm_shut', 'top_200mm_shut', 'canonical', 'control'], elevations(tops)), ('SYSTEM_COMPARISON.csv', ['system', 'name', 'as_designed', 'reversed', 'still', 'outflow_m3s', 'losses_m3s', 'balance_error_ls', 'moat_above_river', 'main_canal_above_river', 'inner_golden_ls', 'river_flow_that_stops_outfall_m3s'], [[*x, b[x[0]]] for x in g.summary()]), ('GRAVITY_FLOW_PROOF.csv', ['system', 'channel', 'from', 'to', 'level_up', 'level_down', 'difference_mm', 'flow_m3s', 'speed_mm_s', 'direction'], [[s, *x] for s in H for x in g.proof(s)[2]]), ('WATER_TURNOVER.csv', ['node', 'name', 'area_m2', 'volume_m3', 'through_flow_m3s', 'days'], g.turnover('C')), ('WATER_REGISTER.csv', ['id', 'name', 'kind', 'class', 'inlet', 'outlet', 'operating_level_y', 'bed_y', 'area_blocks2', 'width', 'upkeep_strip', 'gate_or_overflow', 'function', 'flow_m3s'], register()), ('STORAGE_CAPACITY.csv', ['group', 'area_1000m2', *[f'{s}_to_{y}_1000m3' for s in 'ACD' for y in (63, 64)]], storage()), ('OUTLET_CAPACITY.csv', ['outfall', 'level_city', 'level_river', 'capacity_m3s'], g.rating()), ('RIVER_LEVELS.csv', ['flow_m3s', 'at_W17', 'at_W21', 'at_D05', 'north_end'], a), ('FLOOD_SCENARIOS.csv', ['id', 'system', 'scenario', 'shichahai', 'lakes', 'moat_east', 'main_canal', 'city_moat', 'south_basin', 'moat_hours_above_63', 'moat_hours_above_63_9', 'runoff_Mm3', 'rain_on_water_Mm3', 'to_river_Mm3', 'stored_Mm3', 'left_on_ground_Mm3', 'deepest_on_ground_cm', *[f'wet_share_{z}' for z in ('forbidden_city', 'imperial_city', 'inner_city', 'outer_city', 'expansion')], 'limit_63_kept', 'balance_error'], scenarios(cache)), ('FIVE_BRIDGES.csv', ['bridge', 'channel', 'x', 'z', 'water_width', 'bridge_width', 'ramp_room', 'deck_y', 'underside_y', 'clear_normal', 'clear_at_63', 'clear_at_64', 'ramp_needed', 'ramp_short', 'meets_5'], bridges()), ('UNDERGROUND_PUMPING.csv', ['room', 'floor_y', 'head', 'leak_m3_day', 'leak_failed_lining_m3_day', 'lift', 'stages', 'workers', 'workers_failed_lining', 'sump_3_days_m3'], underground()), ('WALL_WATER_STATES.csv', ['phi', 'design', 'wall', 'state', 'class', 'sliding', 'overturning', 'bearing', 'eccentricity', 'pressure_kPa', 'thrust_kN', 'water_thrust_kN', 'result'], [[p, *x] for p in (30, 28) for x in wa.table(p)]), ('SLOPE_CHECK.csv', ['phi', 'cohesion_kPa', 'pore_water_share', 'factor'], slope())]
    for f, hd, rw in T:
        with open(Path(F)/f, 'w', encoding='utf-8-sig', newline='') as o: x = csv.writer(o); x.writerow(hd); x.writerows(rw)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); main()
    if '--out' in sys.argv: write(sys.argv[sys.argv.index('--cache')+1], sys.argv[sys.argv.index('--out')+1])
