#!/usr/bin/env python3
"""Independent checks of the ADR-008 study. The geometry is recomputed here with its own formulas, not with the study's functions.
Run from this folder: python -m unittest test_north_axis"""
import csv, json, math, re, unittest
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parents[2]; text = lambda p: Path(p).read_text(encoding='utf-8-sig'); rows = lambda f: list(csv.DictReader(text(H/f).splitlines()))
ADR, REP = text(ROOT/'docs/decisions/ADR-008-JINGSHAN-AND-NORTH-AXIS.md'), text(H/'NORTH-AXIS-STUDY-REPORT.md'); PATCH = text(ROOT/'docs/reports/ADR-008-PROPOSED-JINGSHAN-EXCEPTION.patch'); CLAUDE, WORLD = text(ROOT/'CLAUDE.md'), text(ROOT/'WORLD_LAYOUT_MASTER.json')
T = math.atan(1/26); C, S = math.cos(T), math.sin(T); CX, CZ = 2378.5, 3033.5; dot = lambda v: f'{int(v):,}'.replace(',', '.')
def inrect(x, z, w, l): a, b = x+.5-CX, z+.5-CZ; return abs(a*C-b*S) <= w/2 and abs(a*S+b*C) <= l/2
def edge(x, w, l, a, b): return next(z for z in range(a, b) if inrect(x, z, w, l))
ITEMS = {r['item']: r for r in rows('NORTH_AXIS_COORDINATES.csv')}; OPT = {r['option']: r for r in rows('JINGSHAN_HEIGHT_OPTIONS.csv')}; TOPS = ((0, 1, 13), (-53, .8, 12), (53, .8, 12), (-95, .6, 10), (95, .6, 10)); XC, ZC = 2341, 2062
FIRST = {'Menara Lonceng': (2321, 1559), 'Menara Genderang': (2327, 1697), "Di'anmen": (2334, 1880), 'Shouhuang Dian': (2336, 1947)}; PLACED = {**FIRST, 'Gerbang Shouhuang': (2338, 2003), 'Qiwang Lou': (2343, 2113)}
def height(x, z, h, s):
    best = 0
    for o, f, t in TOPS: d = math.hypot(max(0, abs(x-o)-t), max(0, abs(z)-t)); best = max(best, math.floor(math.floor(f*h+1e-9)-d/s+1e-9))
    return best
def field(h, s): return {(x, z): v for x in range(-270, 271) for z in range(-112, 113) if (v := height(x, z, h, s)) > 0}
def carve(b): return {(x, z): w for (x, z), v in b.items() if not (abs(x) <= 28 and not 2027 <= z+ZC < 2102) and (w := min(v, z+ZC-2023) if 29 <= abs(x) <= 33 and z < 0 else v) > 0}
RAW = {h: field(h, 2) for h in (18, 24, 46)}; HILL = {h: carve(b) for h, b in RAW.items()}
def apply(patch):
    """Apply the patch text to the two files in memory. Fails if a context or removed line does not match."""
    out = {}
    for part in patch.split('diff --git ')[1:]:
        name = re.search(r'^\+\+\+ b/(.+)$', part, re.M).group(1); src = {'CLAUDE.md': CLAUDE, 'WORLD_LAYOUT_MASTER.json': WORLD}[name].split('\n'); new, pos = [], 0
        for h in re.finditer(r'^@@ -(\d+),?\d* \+\d+,?\d* @@.*\n((?:[ +\-].*\n?)*)', part, re.M):
            at = int(h.group(1))-1; new += src[pos:at]; pos = at
            for l in h.group(2).rstrip('\n').split('\n'):
                if l[0] in ' -':
                    if src[pos] != l[1:]: raise ValueError(f'{name}: context differs at line {pos+1}')
                    if l[0] == ' ': new.append(l[1:])
                    pos += 1
                else: new.append(l[1:])
        out[name] = '\n'.join(new+src[pos:])
    return out
LAND = {k: int(ITEMS['Jingshan'][k])+(21500 if k[0] == 'x' else -5000) for k in ('x_min', 'x_max_exclusive', 'z_min', 'z_max_exclusive')}
def only_jingshan(patch):
    """Problems found when the patched files are compared with the originals by meaning: every old line and value must survive and only the bounded Jingshan entry may be new."""
    bad = []
    try: new = apply(patch)
    except (ValueError, KeyError, IndexError) as e: return [f'does not apply: {e}']
    if set(new) != {'CLAUDE.md', 'WORLD_LAYOUT_MASTER.json'}: bad.append('wrong set of files')
    a, b = CLAUDE.split('\n'), new.get('CLAUDE.md', '').split('\n'); extra = [l for l in b if l not in a]
    if [l for l in b if l not in extra] != a: bad.append('an existing CLAUDE.md line changed')
    if len(extra) != 1 or 'Jingshan only' not in extra[0] or f"X=[{LAND['x_min']},{LAND['x_max_exclusive']}), Z=[{LAND['z_min']},{LAND['z_max_exclusive']})" not in extra[0] or 'Y=82 (+18, slope 1:2 except two retaining walls of at most 7 and 5 blocks)' not in extra[0] or 'not a precedent' not in extra[0] or 'still apply to all other terrain' not in extra[0]: bad.append('CLAUDE.md addition is not limited to Jingshan')
    try: o, w = json.loads(WORLD), json.loads(new.get('WORLD_LAYOUT_MASTER.json', ''))
    except ValueError: return bad+['invalid JSON']
    e = w['global_lowland_terrain'].pop('approved_site_specific_relief_exceptions', {})
    if o != w: bad.append('an existing JSON value changed')
    if list(e) != ['qing:landscape/jingshan']: return bad+['exception list is not Jingshan alone']
    j = e['qing:landscape/jingshan']
    if j['applies_only_to_bounds_world'] != LAND: bad.append('bounds differ from the study land')
    if j['maximum_terrain_surface_y'] != 64+j['maximum_height_above_nominal_ground'] or j['maximum_height_above_nominal_ground'] > 18: bad.append('height above the proposal')
    if j['steepest_slope'] != '1:2': bad.append('slope differs from the proposal')
    if (j['retaining_walls']['north_maximum_height'], j['retaining_walls']['south_maximum_height']) != (7, 5): bad.append('walls differ from the proposal')
    if j['approval_required_before_build'] is not True: bad.append('approval gate missing')
    return bad
class Placement(unittest.TestCase):
    def test_01_moat_edge(self): self.assertEqual(min(edge(x, 1401, 1751, 2100, 2200) for x in range(2140, 2540)), 2151)
    def test_02_palace_wall(self): self.assertEqual(edge(2340, 1201, 1551, 2240, 2280), 2259)
    def test_03_objects_on_axis(self):
        for k in PLACED: r = ITEMS[k]; z = (int(r['z_min'])+int(r['z_max_exclusive']))/2; self.assertLessEqual(abs((int(r['x_min'])+int(r['x_max_exclusive']))/2-(CX+(z-CZ)/26)), .5, k)
    def test_04_odd_sizes_and_world(self):
        for k in PLACED: r = ITEMS[k]; w, d = int(r['x_max_exclusive'])-int(r['x_min']), int(r['z_max_exclusive'])-int(r['z_min']); self.assertTrue(w % 2 and d % 2); self.assertEqual((int(r['world_x']), int(r['world_z'])), (int(r['centre_x'])+21500, int(r['centre_z'])-5000))
    def test_05_documents_agree(self):
        for k, (x, z) in PLACED.items(): self.assertIn(f'({x}, {z})', REP); self.assertIn(f'({x}, {z})', ADR)
    def test_06_nothing_moved(self):
        for k, v in FIRST.items(): self.assertEqual((int(ITEMS[k]['centre_x']), int(ITEMS[k]['centre_z'])), v)
        self.assertEqual(ITEMS['Jalan lingkar, koridor']['centre_z'], '1792'); self.assertIn('(2378, 3033)', ADR)
    def test_07_turned_bodies(self):
        e = {}
        for k in FIRST: r = ITEMS[k]; h = (int(r['width_x'])*S+int(r['depth_z'])*C)/2; z = int(r['centre_z'])+.5; e[k] = (z-h, z+h)
        self.assertGreaterEqual(e['Menara Genderang'][0]-e['Menara Lonceng'][1], 64); self.assertGreaterEqual(e['Shouhuang Dian'][0]-e["Di'anmen"][1], 32); self.assertGreaterEqual(1776-e['Menara Genderang'][1], 32)
    def test_08_order_and_gaps(self):
        g, q, s = (ITEMS[k] for k in ('Gerbang Shouhuang', 'Qiwang Lou', 'Shouhuang Dian')); self.assertEqual((int(g['z_min'])-int(s['z_max_exclusive']), 2027-int(g['z_max_exclusive']), int(q['z_min'])-2102), (24, 12, 3)); X = range(int(q['x_min']), int(q['x_max_exclusive'])); self.assertEqual(min(edge(x, 1401, 1751, 2100, 2200) for x in X)-int(q['z_max_exclusive']), 36); self.assertEqual(min(edge(x, 1413, 1763, 2100, 2200) for x in X)-int(q['z_max_exclusive']), 3+21+6)
def inside(b, k): r = ITEMS[k]; return sum(1 for x, z in b if int(r['x_min']) <= x+XC < int(r['x_max_exclusive']) and int(r['z_min']) <= z+ZC < int(r['z_max_exclusive']))
class Hill(unittest.TestCase):
    def test_10_volumes(self):
        for n, h in (('+18', 18), ('+24', 24), ('+46', 46)): v = sum(HILL[h].values()); self.assertEqual(v, int(OPT[n]['fill_blocks'])); self.assertTrue(dot(v) in REP and dot(v) in ADR, dot(v))
    def test_11_plus18_fills_its_land(self): r = ITEMS['Jingshan']; zs = [z+ZC for _, z in RAW[18]]; xs = [x+XC for x, _ in RAW[18]]; self.assertEqual((min(xs), max(xs)+1, min(zs), max(zs)+1), tuple(int(r[k]) for k in ('x_min', 'x_max_exclusive', 'z_min', 'z_max_exclusive')))
    def test_12_nothing_buried_at_18(self): self.assertEqual([inside(HILL[18], k) for k in PLACED], [0]*len(PLACED)); self.assertEqual([OPT[n]['fits'] for n in ('+18', '+24', '+46')], ['ya', 'TIDAK', 'TIDAK'])
    def test_12b_walls_by_height(self):
        for n_, h, w in (('+18', 18, (7, 5)), ('+24', 24, (13, 11)), ('+46', 46, (35, 33))): got = tuple(max(HILL[h][(x, z-ZC)] for x in range(-28, 29)) for z in (2027, 2101)); self.assertEqual(got, w); self.assertEqual((int(OPT[n_]['north_wall']), int(OPT[n_]['south_wall'])), w); self.assertTrue(f'{w[0]} / {w[1]}' in REP and f'{w[0]} / {w[1]}' in ADR)
    def test_13_five_summits(self): self.assertEqual([HILL[18][(o, 0)] for o, *_ in sorted(TOPS)], [10, 14, 18, 14, 10]); self.assertEqual(64+max(HILL[18].values()), 82); self.assertEqual({x for (x, z), v in HILL[18].items() if v == 18 and z == 0}, set(range(-13, 14)))
    def test_14_steps_and_slope(self):
        b = RAW[18]; self.assertLessEqual(max(abs(v-b.get((x+a, z+c), 0)) for (x, z), v in b.items() for a, c in ((1, 0), (0, 1), (-1, 0), (0, -1))), 1)
        self.assertLessEqual(max(abs(v-b.get((x+2*a, z+2*c), 0)) for (x, z), v in b.items() for a, c in ((1, 0), (0, 1), (-1, 0), (0, -1))), 1)
    def test_14b_one_hill(self):
        s = sorted(TOPS); tops = [HILL[18][(o, 0)] for o, *_ in s]; sad = [min(HILL[18].get((x, 0), 0) for x in range(a[0], b[0])) for a, b in zip(s, s[1:])]; self.assertEqual(sad, [7, 9, 9, 7]); self.assertTrue(all(v*2 >= min(p, q) for v, p, q in zip(sad, tops, tops[1:]))); self.assertLessEqual(max(max(p, q)-v for v, p, q in zip(sad, tops, tops[1:])), 9)
    def test_15_pavilions_fit(self):
        d = json.loads(text(H/'JINGSHAN_OSM_OUTLINES.json'))['outlines']; kx, ky = 111320*math.cos(math.radians(39.925)), 111040.25
        for n, o, t in (('Wanchun Ting', 0, 13), ('Jifang Ting', -53, 12), ('Guanmiao Ting', 53, 12), ('Fulan Ting', -95, 10), ('Zhoushang Ting', 95, 10)):
            p = d[n]['nodes']; size = max((max(b for _, b in p)-min(b for _, b in p))*kx, (max(a for a, _ in p)-min(a for a, _ in p))*ky)*1.6; self.assertGreaterEqual((2*t+1-size)/2, 2.5, n); self.assertEqual(len({HILL[18][(o+i, j)] for i in range(-t, t+1) for j in range(-t, t+1)}), 1, n)
    def test_16_water_runs_off(self):
        b = HILL[18]; low = {k for k in b if any((k[0]+a, k[1]+c) not in b for a, c in ((1, 0), (0, 1), (-1, 0), (0, -1)))}; todo = list(low)
        while todo:
            x, z = todo.pop()
            for a, c in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                k = (x+a, z+c)
                if k in b and k not in low and b[k] >= b[(x, z)]: low.add(k); todo.append(k)
        self.assertEqual(len(low), len(b))
class Tolerance(unittest.TestCase):
    """Rebuild the space budget by hand along every column, apart from the audit script."""
    def slack(self, h, s, court, qiwang, street, path, moat):
        b = RAW[h] if s == 2 and h in RAW else field(h, s); lo, hi = min(z for _, z in b), {}
        for x, z in b: hi[x] = max(hi.get(x, z), z)
        zc = 1968+court+23+3+path-lo; e = {x: edge(x+XC, 1401+2*moat, 1751+2*moat, 2090, 2200) for x in hi}; return min(e[x]-(zc+z+1)-3-street-(20 if qiwang and abs(x) <= 16 else 0) for x, z in hi.items())
    BASE = (16, True, 17, 5, 0); ONE = {'Program lengkap: ditambah Qiwang Lou': (BASE, 8), 'Moat melebar 6 blok (batas dari Taman Timur)': ((16, True, 17, 5, 6), 2), 'Akses pemeliharaan 9 blok, jalan selatan 21': ((16, True, 21, 9, 0), 0), 'Halaman Shouhuang 24 blok': ((24, True, 17, 5, 0), 0)}
    BOTH = {'Moat 6 + akses 9': ((16, True, 21, 9, 6), 6), 'Moat 6 + halaman 24': ((24, True, 17, 5, 6), 6), 'Akses 9 + halaman 24': ((24, True, 21, 9, 0), 8), 'Moat 6 + akses 9 + halaman 24': ((24, True, 21, 9, 6), 14)}
    def test_20_room_left(self):
        r = {x['scenario']: x for x in rows('JINGSHAN_TOLERANCE.csv')}
        for lab, (kw, want) in self.ONE.items(): self.assertEqual(self.slack(18, 2, *kw), want, lab); self.assertEqual(int(r[lab]['+18, 1:2']), want, lab)
        for col, h, s in (('+16, 1:2', 16, 2), ('+20, 1:2', 20, 2), ('+24, 1:2', 24, 2), ('+24, 1:1,5', 24, 1.5)): self.assertEqual(self.slack(h, s, *self.BASE), int(r['Program lengkap: ditambah Qiwang Lou'][col]), col)
        self.assertIn('| **Cadangan selatan** | **6** | **Tidak boleh dipakai untuk bangunan baru** |', ADR)
    def test_20b_scenarios_do_not_combine(self):
        r = {x['scenario']: x for x in rows('JINGSHAN_TOLERANCE.csv')}
        for lab, (kw, more) in self.BOTH.items(): self.assertEqual(self.slack(18, 2, *kw), -more, lab); self.assertEqual(int(r[lab]['extra_blocks_needed_at_18']), more, lab)
        self.assertTrue(all(int(x['+18, 1:2']) < 0 for x in r.values() if x['group'] == 'gabungan'))
    def test_21_moat_limit(self): self.assertEqual(38-32, 6); self.assertIn('| Moat ke Taman Timur / Militer | 38 / 104 |', text(ROOT/'docs/decisions/ADR-002-FORBIDDEN-CITY-ANCHOR.md'))
class Rules(unittest.TestCase):
    def test_30_canonical_limits(self):
        for k in ('"maximum_natural_relief_in_128_block_window": 6', '"maximum_natural_relief_in_512_block_window": 12', '"local_exception_y_max": 72', '"minimum_major_landmark_clearance_blocks": 64', '"minimum_major_building_clearance_blocks": 32'): self.assertIn(k, WORLD)
    def test_31_status(self): self.assertRegex(ADR, r'Status: \*\*Proposed')
    def test_32_scale_statement(self): self.assertIn('Bukan rekonstruksi 1:1', ADR); self.assertIn('bukan skala istana 1,6', ADR)
    def test_33_patch_not_applied(self): self.assertNotIn('Jingshan', CLAUDE); self.assertNotIn('jingshan', WORLD)
    def test_34_patch_files(self): self.assertEqual(re.findall(r'^\+\+\+ b/(.*)$', PATCH, re.M), ['CLAUDE.md', 'WORLD_LAYOUT_MASTER.json'])
    def test_35_original_check_unchanged(self):
        """The check that failed on 2026-12-23, kept word for word."""
        self.assertFalse(re.search(r'^-.*(relief|Y=58)', PATCH, re.M))
    def test_36_patch_only_adds(self): self.assertEqual([l for l in PATCH.split('\n') if l.startswith('-') and not l.startswith('---')], [])
    def test_37_patch_by_meaning(self): self.assertEqual(only_jingshan(PATCH), [])
    def test_38_damaged_patches_are_caught(self):
        plus = '+    "approved_site_specific_relief_exceptions": {'; ctx = '     "do_not_flatten_by_truncating_world_height": true,'; self.assertIn(plus, PATCH); self.assertIn(ctx, PATCH)
        damaged = {'survey rule switched off': PATCH.replace(ctx, '-'+ctx[1:]+'\n+'+ctx[1:].replace('true', 'false')), 'wider bounds': PATCH.replace('"x_min": 23718', '"x_min": 21500'), 'higher hill': PATCH.replace('"maximum_terrain_surface_y": 82', '"maximum_terrain_surface_y": 88').replace('"maximum_height_above_nominal_ground": 18', '"maximum_height_above_nominal_ground": 24'), 'higher wall': PATCH.replace('"north_maximum_height": 7', '"north_maximum_height": 12'), 'steeper slope': PATCH.replace('"steepest_slope": "1:2"', '"steepest_slope": "1:1"'), 'no approval gate': PATCH.replace('"approval_required_before_build": true', '"approval_required_before_build": false'), 'second hill': PATCH.replace(plus, plus+'\n+      "qing:landscape/other": {},'), 'general wording': PATCH.replace('Jingshan only', 'hills'), 'precedent sentence dropped': PATCH.replace('It is not a precedent', 'It may be a precedent'), 'relief limit raised by a new key': PATCH.replace(plus, '+    "maximum_natural_relief_in_128_block_window": 24,\n'+plus), 'relief rule removed from CLAUDE.md': PATCH.replace(' - Natural relief ≤6', '-- Natural relief ≤6'), 'third file': PATCH+PATCH[PATCH.index('diff --git a/CLAUDE.md'):PATCH.index('diff --git a/WORLD')].replace('CLAUDE.md', 'README-FIRST.md')}
        for k, p in damaged.items():
            with self.subTest(k): self.assertNotEqual(p, PATCH); self.assertTrue(only_jingshan(p), f'not caught: {k}')
if __name__ == '__main__': unittest.main()
