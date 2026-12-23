#!/usr/bin/env python3
"""ADR-007 study (PROPOSED): the water network of the Qing capital as one graph. Checks geometry, crossings, inlets and outlets, and water levels.
Reads project data, never writes canonical files; places no block. Local coordinates (world = local + (21500, -5000)), 1 block = 1 m for the hydraulics. Usage: water_network.py [--out FOLDER]"""
import collections, csv, json, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent
S3 = next(p for p in (H.parent, Path.cwd()) if (p/'14_NORTH_AXIS').exists()); ROOT = S3.parents[1]; sys.path[:0] = [str(S3/'14_NORTH_AXIS'), str(S3/'11_MAP_GEOREFERENCE')]
import alternative2_audit as a2, final_audit as fa
n = a2.n; INFRA = json.loads((ROOT/'INFRASTRUCTURE_NETWORK_MASTER.json').read_text(encoding='utf-8')); loc = lambda p: (p['x']-21500, p['z']+5000)
GROUND, POOL, FLOOD, HEAD, UPPER, TABLE, BED = 64, 62, 63, 64, 63, 58, 57     # ground; lower tier = canonical water surface; flood limit; reservoir behind a bank at Y 66; upper tier; canonical water table; canal bed
RIVER = [loc(p) for p in next(w for w in INFRA['waterways'] if w['id'] == 'qing:water/east_river_corridor')['polyline']]
def river_x(z):
    for (x0, z0), (x1, z1) in zip(RIVER, RIVER[1:]):
        if z0 <= z <= z1: return x0+(x1-x0)*(z-z0)/(z1-z0)
SCALE = 1.613; CO, SI = 26/math.sqrt(677), 1/math.sqrt(677); PC = (2378.5, 3033.5)
def pal(u, m): d = -(m+10.5)*SCALE; e = u*1.594; return round(PC[0]+e*CO+d*SI), round(PC[1]-e*SI+d*CO)      # metres east and north in the palace frame -> local block
# ---------------------------------------------------------------- basins: name, box (x0, x1, z0, z1), surface, bed, class
HIS, EXP, CAN = 'HISTORICAL_CORE (urutan)', 'EXPANDED_CANON', 'CANONICAL'
BASINS = {'R1': ('Reservoir Barat Laut', (150, 450, 1440, 1900), HEAD, 57, EXP, 'Menampung dan mengendapkan air masuk'), 'S1': ('Jishuitan (积水潭)', (760, 1080, 1450, 1660), UPPER, 58, HIS, 'Danau pembagi pertama'), 'S2': ('Houhai (后海)', (1150, 1650, 1480, 1700), UPPER, 58, HIS, 'Danau kota'), 'S3': ('Qianhai (前海)', (1740, 2140, 1560, 1760), UPPER, 58, HIS, 'Danau pembagi: Yuhe dan danau istana'),
 'L1': ('Beihai (北海)', (1360, 1600, 1960, 2700), POOL, BED, HIS, 'Danau kekaisaran, sumber moat'), 'L2': ('Zhonghai (中海)', (1360, 1600, 2740, 3660), POOL, BED, HIS, 'Danau kekaisaran'), 'L3': ('Nanhai (南海)', (1665, 1890, 4000, 4400), POOL, BED, HIS, 'Danau kekaisaran, sumber Sungai Air Emas Luar'), 'MO': ('Moat Forbidden City (筒子河)', None, POOL, BED, HIS, 'Pertahanan dan penampung air istana'),
 'G1': ('Kolam Taman Timur', (3300, 4200, 3750, 4250), POOL, BED, CAN, 'Lingkar kanal taman yang sudah ada di data kanonis'), 'B1': ('Kolam pengendap dan penahan banjir selatan', (3500, 4400, 7420, 8270), POOL, 56, EXP, 'Mengendapkan air kotor dan menahan banjir')}
# ---------------------------------------------------------------- channels: from, to, line, width, surface, bed, group, class, function
C = [('W01', 'Masukan simulasi dari Yuquan–Changhe (长河)', 'SOURCE', 'R1', [(0, 1640), (150, 1640)], 13, HEAD, 58, 'pasokan', HIS), ('W02', 'Saluran pintu utama reservoir', 'R1', 'J1', [(450, 1600), (540, 1600)], 13, HEAD, 58, 'pasokan', EXP), ('W03', 'Masukan kota lewat pintu air barat laut (铁棂闸)', 'J1', 'S1', [(540, 1600), (760, 1600)], 13, UPPER, 58, 'pasokan', HIS), ('W04', 'Jishuitan ke Houhai (德胜桥)', 'S1', 'S2', [(1080, 1580), (1150, 1580)], 13, UPPER, 58, 'pasokan', HIS), ('W05', 'Houhai ke Qianhai', 'S2', 'S3', [(1650, 1640), (1740, 1640)], 13, UPPER, 58, 'pasokan', HIS),
 ('W06', 'Qianhai ke Beihai (西步粮桥)', 'S3', 'L1', [(1760, 1760), (1760, 1845), (1540, 1845), (1540, 1960)], 13, POOL, BED, 'pasokan', HIS), ('W07', 'Beihai ke Zhonghai', 'L1', 'L2', [(1480, 2700), (1480, 2740)], 13, POOL, BED, 'pasokan', HIS), ('W08', 'Zhonghai ke Nanhai', 'L2', 'L3', [(1600, 3640), (1670, 3640), (1670, 3985), (1690, 3985), (1690, 4000)], 9, POOL, BED, 'pasokan', HIS), ('W09', 'Beihai ke moat, masukan barat laut', 'L1', 'MO', [(1600, 2250), (1647, 2250)], 13, POOL, BED, 'pasokan', HIS),
 ('W10', 'Sungai Air Emas Dalam (内金水河)', 'MO', 'MO', [pal(-60, 500), pal(-60, 462), pal(-300, 440), pal(-300, -300), pal(-190, -340), pal(-110, -405), pal(110, -405), pal(190, -340), pal(330, -340), pal(330, -500)], 9, POOL, 58, 'istana', HIS), ('W11', 'Buangan barat daya moat, sisi Shejitan', 'MO', 'J2', [(1910, 3928), (1910, 4503)], 9, POOL, BED, 'buangan bersih', HIS), ('W12', 'Buangan tenggara moat, sisi Taimiao', 'MO', 'J3', [(3105, 3882), (3105, 4503)], 13, POOL, BED, 'buangan bersih', HIS), ('W13', 'Nanhai ke Sungai Air Emas Luar', 'L3', 'J2', [(1840, 4400), (1840, 4503), (1910, 4503)], 13, POOL, BED, 'pasokan', HIS),
 ('W14', 'Sungai Air Emas Luar (外金水河)', 'J2', 'J3', [(1910, 4503), (3105, 4503)], 21, POOL, BED, 'istana', HIS), ('W15', 'Yuhe (玉河) lewat Jembatan Wanning (万宁桥)', 'S3', 'J4', [(2140, 1751), (3360, 1751), (3360, 3600), (4395, 3600), (4395, 4503)], 13, POOL, BED, 'pasokan', HIS), ('W16', 'Kanal buangan utama timur', 'J3', 'J4', [(3105, 4503), (4395, 4503)], 21, POOL, BED, 'buangan bersih', EXP), ('W17', 'Kanal buangan utama, ruas pintu sungai', 'J4', 'RIVER', [(4395, 4503), (4508, 4503), (round(river_x(4503)), 4503)], 29, POOL, 56, 'buangan bersih', EXP),
 ('W18', 'Moat kota barat', 'J1', 'J5', [(540, 1600), (540, 5560)], 21, POOL, BED, 'moat kota', HIS), ('W19', 'Moat kota utara dan timur', 'J1', 'J6', [(540, 1600), (540, 1352), (4508, 1352), (4508, 5560)], 21, POOL, BED, 'moat kota', HIS), ('W20', 'Moat kota selatan (前三门护城河)', 'J5', 'J6', [(540, 5560), (4508, 5560)], 21, POOL, BED, 'moat kota', HIS), ('W21', 'Buangan ke arah Tonghui (通惠河)', 'J6', 'RIVER', [(4508, 5560), (round(river_x(5560)), 5560)], 29, POOL, 56, 'buangan bersih', HIS),
 ('D01', 'Saluran kotor Outer City barat', 'DRAIN', 'J7', [(1850, 5700), (1850, 7300)], 7, POOL, BED, 'drainase kotor', EXP), ('D02', 'Saluran kotor Outer City timur', 'DRAIN', 'J8', [(4395, 5700), (4395, 7300)], 7, POOL, BED, 'drainase kotor', EXP), ('D06', 'Moat luar selatan, ruas barat', 'DRAIN', 'J7', [(420, 7300), (1850, 7300)], 21, POOL, BED, 'drainase kotor', EXP), ('D03', 'Moat luar selatan, pengumpul air kotor', 'J7', 'J8', [(1850, 7300), (4395, 7300)], 21, POOL, BED, 'drainase kotor', EXP), ('D04', 'Masukan kolam pengendap', 'J8', 'B1', [(4395, 7300), (4395, 7360), (4100, 7360), (4100, 7420)], 21, POOL, BED, 'drainase kotor', EXP), ('D05', 'Buangan kolam pengendap', 'B1', 'RIVER', [(4400, 7620), (round(river_x(7620)), 7620)], 29, POOL, 56, 'buangan terolah', EXP),
 ('I01', 'Kanal irigasi utara', 'R1', 'RIVER', [(300, 1440), (300, 700), (round(river_x(700)), 700)], 9, POOL, BED, 'irigasi', EXP), ('I02', 'Kanal irigasi barat dan selatan', 'R1', 'J9', [(300, 1900), (300, 7560), (1200, 7560), (1200, 9400)], 9, POOL, BED, 'irigasi', EXP), ('I03', 'Ujung irigasi selatan', 'J9', 'RIVER', [(1200, 9400), (round(river_x(9400)), 9400)], 9, POOL, BED, 'irigasi', EXP),
 ('G01', 'Masukan kolam Taman Timur', 'W15', 'G1', [(3750, 3600), (3750, 3750)], 9, POOL, BED, 'pasokan', EXP), ('G02', 'Keluaran kolam Taman Timur', 'G1', 'W15', [(4200, 4100), (4395, 4100)], 9, POOL, BED, 'buangan bersih', EXP)]
KEYS = ('id', 'name', 'from', 'to', 'line', 'width', 'surface', 'bed', 'group', 'class'); CH = {c[0]: dict(zip(KEYS, c)) for c in C}
length = lambda l: sum(math.dist(a, b) for a, b in zip(l, l[1:]))
def strips(c): h = c['width']/2; return [(min(a[0], b[0])-h, max(a[0], b[0])+h, min(a[1], b[1])-h, max(a[1], b[1])+h) for a, b in zip(c['line'], c['line'][1:])]
gap = lambda p, q: math.hypot(max(0, q[0]-p[1], p[0]-q[1]), max(0, q[2]-p[3], p[2]-q[3]))
def fixed():
    """Everything that must not be touched, as boxes in local coordinates."""
    o = {}; P = json.loads((ROOT/'SITE_PLACEMENT_MASTER.json').read_text(encoding='utf-8'))['fixed_placements']; R = {s['id']: s for s in json.loads((ROOT/'blueprints/json/structure_registry.json').read_text(encoding='utf-8'))['structures']}; bx = lambda b: (b['x_min']-21500, b['x_max_exclusive']-21500, b['z_min']+5000, b['z_max_exclusive']+5000)
    for p in P:
        if p['region'] == 'qing': o[p['placement_id'].split('/')[1]] = bx(p['bounds'])
    for k, v in (('Imperial Vault', 'qing:vault/imperial_treasure_vault'), ('History Hall', 'qing:museum/great_imperial_history_hall')): o[k] = bx(R[v]['bounding_box_world'])
    for r in n.layout():
        if r[0] in ('Jalan lingkar, koridor',): continue
        o[r[0]] = n.box(r)
    for k, b, s, *_ in fa.PLACED:
        if s == fa.IN: o[k] = b
    o['Tembok luar Shouhuang'] = fa.OUTER; o.update({'Duanmen': (2332, 2521, 4253, 4316), "Tian'anmen": (2338, 2527, 4416, 4479), 'Daqingmen': (2431, 2492, 5172, 5193), 'Zhengyangmen': (2385, 2562, 5483, 5520), 'Yongdingmen': (2491, 2592, 7250, 7281), 'Zona Shejitan': (1930, 2290, 4000, 4370), 'Zona Taimiao': (2695, 3090, 4000, 4370), 'Temple of Heaven, perkiraan': (2591, 3561, 6261, 7133), 'Altar Pertanian, perkiraan titik': (2150, 2168, 6955, 6973)}); return o
WALLS = {'Inner City utara': (576, 4474, 1376, 1400), 'Inner City barat': (576, 600, 1376, 5507), 'Inner City timur': (4450, 4474, 1376, 5507), 'Inner City selatan': (384, 4556, 5483, 5507), 'Outer City barat': (384, 400, 5507, 7266), 'Outer City timur': (4540, 4556, 5507, 7266), 'Outer City selatan': (384, 4556, 7250, 7266)}
IC = [(1325, 1880), (3271, 1880), (3271, 3618), (3130, 3618), (3130, 4448), (1640, 4448), (1640, 3700), (1325, 3700)]
ROADS = {r['id'].split('/')[1]: ([loc(p) for p in r['polyline']], r['clear_width']) for r in INFRA['roads_and_trails'] if r['id'].startswith('qing') and 'north_inner_ring' not in r['id']}; ROADS['jalan lingkar utara pengganti (arah)'] = ([(560, 3465), (1285, 3465), (1285, 1792), (3311, 1792), (3311, 3465), (4440, 3465)], 25); ROADS['poros upacara (kerja)'] = ([(2321, 1559), (2541, 7265)], 41)
PLANNED = {('W17', 'W19')}                                                # the east city moat joins the main outfall at (4508, 4503); both stand at the pool level
def cross(a, b, c, d):
    r, s = (b[0]-a[0], b[1]-a[1]), (d[0]-c[0], d[1]-c[1]); q = r[0]*s[1]-r[1]*s[0]
    if abs(q) < 1e-9: return None
    t, u = ((c[0]-a[0])*s[1]-(c[1]-a[1])*s[0])/q, ((c[0]-a[0])*r[1]-(c[1]-a[1])*r[0])/q; return (round(a[0]+t*r[0]), round(a[1]+t*r[1])) if 0 <= t <= 1 and 0 <= u <= 1 else None
MOATBOX = lambda s: any(z in n.MOAT and max(s[0], n.MOAT[z][0]) < min(s[1], n.MOAT[z][1]) for z in range(math.floor(s[2]), math.ceil(s[3])))
def conflicts():
    """Hard overlaps, and the closest fixed object to every channel."""
    F = fixed(); out = []
    for k, c in CH.items():
        s = strips(c); d = sorted((round(min(gap(b, q) for b in s), 1), m) for m, q in F.items()); hit = [m for v, m in d if v == 0 and not (k in ('G01', 'G02') and m == 'garden')]; wet = k not in ('W09', 'W10', 'W11', 'W12') and any(MOATBOX(b) for b in s); lake = [v[0] for i, v in BASINS.items() if v[1] and i not in (c['from'], c['to']) and not (k in ('G01', 'G02')) and min(gap(b, v[1]) for b in s) == 0]; near = next(((v, m) for v, m in d if v > 0), None); out.append([k, c['name'], hit, wet, lake, near])
    return out
def basin_checks(): F = fixed(); return [[k, v[0], [m for m, q in F.items() if v[1] and gap(v[1], q) == 0 and not (k == 'G1' and m == 'garden')], v[1] is not None and MOATBOX(v[1]), min((round(gap(v[1], q), 1), m) for m, q in F.items() if not (k == 'G1' and m == 'garden')) if v[1] else None] for k, v in BASINS.items()]
def crossings():
    """Water gates in walls, bridges at roads, and places where two channels meet without a planned joint."""
    gates, bridges, meet = [], [], []
    for k, c in CH.items():
        for a, b in zip(c['line'], c['line'][1:]):
            for w, q in WALLS.items():
                s = (min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1]))
                if gap(s, q) == 0: gates.append([k, w, round((max(s[0], q[0])+min(s[1], q[1]))/2), round((max(s[2], q[2])+min(s[3], q[3]))/2), c['width']])
            for i, j in zip(IC, IC[1:]+IC[:1]):
                p = cross(a, b, i, j)
                if p: gates.append([k, 'Imperial City (garis usulan)', *p, c['width']])
            for r, (l, w) in ROADS.items():
                for i, j in zip(l, l[1:]):
                    p = cross(a, b, i, j)
                    if p and k != 'W10': bridges.append([k, r, *p, c['width'], max(9, w)])
    K = list(CH.items())
    for i, (k, c) in enumerate(K):
        for m, e in K[i+1:]:
            for a, b in zip(c['line'], c['line'][1:]):
                for p, q in zip(e['line'], e['line'][1:]):
                    x = cross(a, b, p, q)
                    if x and (k, m) in PLANNED: continue
                    if x and not ({c['from'], c['to']} & {e['from'], e['to']}-{'RIVER', 'DRAIN'}) and k not in (e['from'], e['to']) and m not in (c['from'], c['to']): meet.append([k, m, *x])
    u = []; [u.append(g) for g in gates if g not in u]; return u, bridges, meet
def graph():
    """Every basin and joint needs a way in from the source and a way out to the river."""
    E = [(c['from'], c['to'], k) for k, c in CH.items()]; owner = lambda v: v
    def reach(start, fwd):
        seen, q = {start}, [start]
        while q:
            v = q.pop()
            for a, b, k in E:
                a, b = (a, b) if fwd else (b, a)
                if a == v or (fwd and a == k and False):
                    for w in (b, k):
                        if w not in seen: seen.add(w); q.append(w)
                if a in CH and a == v and b not in seen: seen.add(b); q.append(b)
        return seen
    down, up = reach('SOURCE', True) | reach('DRAIN', True), reach('RIVER', False); nodes = set(BASINS) | {x for a, b, _ in E for x in (a, b) if x.startswith('J')}; fed = [v for v in nodes if v not in down]; drained = [v for v in nodes if v not in up and not any(a == v and b in CH for a, b, _ in E)]; return sorted(nodes), fed, drained
def areas():
    a = {k: (v[1][1]-v[1][0])*(v[1][3]-v[1][2]) for k, v in BASINS.items() if v[1]}; a['G1'] = round(2*(900+500)*9); a['MO'] = sum(q-p for p, q in n.MOAT.values())-sum(q-p for p, q in n.g.raster(n.J, n.W+40, n.L+40).values()); return a, {k: round(length(c['line'])*c['width']) for k, c in CH.items()}
GATES = {'W02': 'ambang dan pintu sorong; air turun dari Y 64 ke Y 63', 'W03': 'jeruji di pintu air tembok kota', 'W06': 'ambang dan pintu sorong (西步粮桥); air turun ke danau kekaisaran', 'W09': 'pintu sorong', 'W10': 'pintu sorong di masukan, jeruji di keluaran', 'W11': 'pintu sorong', 'W12': 'pintu sorong', 'W15': 'ambang dan pintu sorong di hulu Jembatan Wanning (澄清闸)', 'W18': 'ambang dan pintu sorong', 'W19': 'ambang dan pintu sorong', 'W13': 'ambang dan pintu sorong', 'W17': 'katup satu arah dan pintu sorong', 'W21': 'katup satu arah dan pintu sorong', 'D05': 'katup satu arah dan pintu sorong', 'I01': 'pintu sorong di reservoir, katup satu arah di sungai', 'I02': 'pintu sorong di reservoir', 'I03': 'katup satu arah'}
def register():
    """One line per basin and channel: inlet, outlet, levels, function, upkeep strip and gate."""
    F = {r[0]: r[5] for r in conflicts()}; r = []; into, out = collections.defaultdict(list), collections.defaultdict(list)
    for k, c in CH.items(): into[c['to']].append(k); out[c['from']].append(k)
    for k, v in BASINS.items(): r.append([k, v[0], 'kolam', v[4], '+'.join(into[k]), '+'.join(out[k]), v[2], v[3], areas()[0][k], '', 5, 'pelimpah lewat '+'+'.join(out[k]), v[5]])
    use = {'pasokan': 'Pasokan air bersih', 'istana': 'Air upacara dan pembuangan hujan istana', 'buangan bersih': 'Pembuangan air bersih dan air hujan', 'moat kota': 'Pertahanan dan pengumpul hujan', 'drainase kotor': 'Drainase kotor Outer City', 'buangan terolah': 'Pembuangan setelah diendapkan', 'irigasi': 'Pengairan ladang'}
    for k, c in CH.items(): r.append([k, c['name'], 'saluran', c['class'], c['from'], c['to'], c['surface'], c['bed'], round(length(c['line'])*c['width']), c['width'], min(5, math.floor(F[k][0])) if F[k] else 5, GATES.get(k, 'tanpa pintu; muka air sama di kedua ujung'), use[c['group']]])
    return r
def ramps():
    """Canonical rule: 5 blocks of headroom above the water. Deck at Y 68 needs 64 blocks of ramp at 1:16 on each side; what room is there?"""
    F = fixed(); out = []
    for k, r, x, z, w, b in crossings()[1]:
        l, wd = ROADS[r]; ns = abs(l[0][0]-l[-1][0]) < abs(l[0][1]-l[-1][1]) if r not in ('jalan lingkar utara pengganti (arah)',) else k == 'W06' and False; h = w/2; room = []
        for s in (-1, 1): strip = (x-b/2, x+b/2, z+(h if s > 0 else -h-300), z+(h+300 if s > 0 else -h)) if ns else (x+(h if s > 0 else -h-300), x+(h+300 if s > 0 else -h), z-b/2, z+b/2); d = [max(0, (q[2]-(z+h) if s > 0 else (z-h)-q[3]) if ns else (q[0]-(x+h) if s > 0 else (x-h)-q[1])) for q in F.values() if gap(strip, q) == 0]; room.append(round(min(d+[300])))
        out.append([k, r, x, z, w, b, *room, 'cukup' if min(room) >= 64 else 'tidak cukup untuk ruang bebas 5'])
    return out
def main():
    F = conflicts(); print('channels', len(CH), 'total length', round(sum(length(c['line']) for c in CH.values()))); [print('  ', r) for r in F if r[2] or r[3] or r[4]]; print('closest:', *[f'{r[0]} {r[5][0]} {r[5][1]}' for r in F if r[5] and r[5][0] < 32], sep='\n   '); [print('basin', r) for r in basin_checks()]
    G, B, M = crossings(); print('water gates', len(G)); [print('  ', g) for g in G]; print('bridges', len(B)); [print('  ', b) for b in B]; print('unplanned channel crossings', M); print('nodes, not fed, not drained', graph()); a, c = areas(); print('water areas', a, 'channels', sum(c.values())); print('bridge ramps'); [print('  ', r) for r in ramps()]; print('inner Golden Water length', round(length(CH['W10']['line'])), 'against 2100 m x 1.6 =', 3360)
def write(F):
    G, B, M_ = crossings(); L_ = length
    for f, hd, rw in (('CHANNEL_GEOMETRY.csv', ['id', 'length', 'width', 'line_local', 'line_world', 'closest_object', 'clearance', 'overlaps'], [[k, round(L_(c['line'])), c['width'], ' > '.join(f'({x}, {z})' for x, z in c['line']), ' > '.join(f'({x+21500}, {z-5000})' for x, z in c['line']), r[5][1] if r[5] else '', r[5][0] if r[5] else '', len(r[2])+len(r[4])+bool(r[3])] for (k, c), r in zip(CH.items(), conflicts())]), ('WATER_GATES_IN_WALLS.csv', ['channel', 'wall', 'x', 'z', 'width'], G), ('BRIDGES.csv', ['channel', 'road', 'x', 'z', 'water_width', 'bridge_width', 'ramp_room_1', 'ramp_room_2', 'headroom_5'], ramps())):
        with open(Path(F)/f, 'w', encoding='utf-8-sig', newline='') as o: w = csv.writer(o); w.writerow(hd); w.writerows(rw)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); main()
    if '--out' in sys.argv: write(sys.argv[sys.argv.index('--out')+1])
