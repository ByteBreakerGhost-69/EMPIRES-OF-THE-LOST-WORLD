#!/usr/bin/env python3
"""Independent checks of ADR-008 layout option 2: walls, exact clearances, paths, drains and the two proposed diffs. Own formulas, no study functions.
Run from this folder: python -m unittest test_alternative2"""
import csv, json, math, re, unittest
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parents[2]; text = lambda p: Path(p).read_text(encoding='utf-8-sig'); rows = lambda f: list(csv.DictReader(text(H/f).splitlines())); ADR = text(ROOT/'docs/decisions/ADR-008-JINGSHAN-AND-NORTH-AXIS.md'); REP = text(H/'NORTH-LAYOUT-OPTIMIZATION.md')
XC, ZC = 2341, 2062; GATE, QI, HALL = (2317, 2360, 1992, 2015), (2327, 2360, 2105, 2122), (2265, 2408, 1927, 1968); TOPS = ((0, 18, 13), (-53, 14, 12), (53, 14, 12), (-95, 10, 10), (95, 10, 10)); R = math.sqrt(677)
def moat(x, w): return next(z for z in range(2090, 2200) if abs((x-2378)*26-(z-3033))/R <= (1401+2*w)/2 and abs((x-2378)+(z-3033)*26)/R <= (1751+2*w)/2)
def height(x, z):
    d = abs(x)
    if d <= 28 and not 2027 <= z+ZC < 2102: return 0
    v = max(0, *(math.floor(t-math.hypot(max(0, abs(x-o)-k), max(0, abs(z)-k))/2+1e-9) for o, t, k in TOPS)); return max(0, min(v, z+ZC-2023)) if 29 <= d <= 33 and z < 0 else v
HILL = {(x+XC, z+ZC): v for x in range(-130, 131) for z in range(-50, 51) if (v := height(x, z))}; EDGE = {x: moat(x, 6) for x in range(XC-150, XC+151)}; IN = lambda b, x, z: b[0] <= x < b[1] and b[2] <= z < b[3]
def free(x, z): return abs(x-XC) <= 150 and 2005 <= z < EDGE[x] and (x, z) not in HILL and not IN(GATE, x, z) and not IN(QI, x, z) and not (abs(x-XC) <= 28 and (2024 <= z < 2027 or 2102 <= z < 2105))
def reach(w, side, trimmed=True):
    """Can a w x w block be slid from the gate front to the south of Qiwang Lou on one side of the hill?"""
    old = {(x+XC, z+ZC) for x in range(-33, 34) if abs(x) >= 29 for z in range(-50, 0) if math.floor(18-math.hypot(abs(x)-13, max(0, -z-13))/2+1e-9) > 0 or math.floor(14-math.hypot(max(0, 41-abs(x)), max(0, -z-12))/2+1e-9) > 0}; ok = {(x, z) for x in range(XC-150, XC+151) for z in range(2005, 2165) if free(x, z) and (trimmed or (x, z) not in old)}
    c = {(x, z) for x, z in ok if all((x+i, z+j) in ok for i in (0, w-1) for j in range(w)) and all((x+i, z+j) in ok for j in (0, w-1) for i in range(w)) and all((x+i, z+j) in ok for i in range(w) for j in range(w))}; s = (2334, 2015)
    if s not in c: return False
    seen, q = {s}, [s]
    while q:
        x, z = q.pop()
        if z >= QI[3] and QI[0] <= x < QI[1]: return True
        for k in ((x+1, z), (x-1, z), (x, z+1), (x, z-1)):
            if k in c and k not in seen and (k[0]-s[0])*side >= -3: seen.add(k); q.append(k)
    return False
class Walls(unittest.TestCase):
    def test_01_geometry(self):
        w = {r['wall']: r for r in rows('RETAINING_WALLS.csv')}
        for name, z, top, end in (('utara', 2027, 7, 4), ('selatan', 2101, 5, 2)): h = [HILL[(x, z)] for x in range(XC-28, XC+29)]; self.assertEqual((max(h), h[0], h[-1], len(h)), (top, end, end, 57)); self.assertEqual((int(w[name]['height_max']), int(w[name]['height_ends']), int(w[name]['length'])), (top, end, 57))
        self.assertEqual((2049-(2027+11), 2102-9-2076), (11, 17))
class Clearances(unittest.TestCase):
    def test_10_exact(self):
        r = {(x['pair'], x['case']): x for x in rows('SHOUHUANG_EXACT_CLEARANCES.csv')}; k = 'Aula – gerbang Shouhuang'; both = (2*1+56*26)/R-(41+23)/2; self.assertAlmostEqual(both, float(r[(k, 'keduanya mengikuti sumbu')]['footprint_edges']), delta=.006); self.assertEqual(float(r[(k, 'keduanya sejajar grid')]['footprint_edges']), 24)
        hall = min((x-2336.5)/R+(1992-1947.5)*26/R-20.5 for x in (2317, 2360)); gate = 1992+11.5-min(0, 0)-(11.5*26/R+21.5/R)-1968; self.assertAlmostEqual(hall, float(r[(k, 'hanya yang pertama diputar')]['footprint_edges']), delta=.01); self.assertAlmostEqual(gate, float(r[(k, 'hanya yang kedua diputar')]['footprint_edges']), delta=.01)
        self.assertEqual(min(float(x['empty_blocks']) for q, x in r.items() if q[0] == k), 23); self.assertTrue(all(float(x['empty_blocks']) >= 32 for q, x in r.items() if q[0] != k))
class Circulation(unittest.TestCase):
    def test_20_path_nine_wide(self): self.assertTrue(reach(9, -1) and reach(9, 1)); self.assertFalse(reach(10, -1) or reach(10, 1))
    def test_21_old_stair_foot_blocked_the_west(self): self.assertFalse(reach(9, -1, False)); self.assertTrue(reach(9, 1, False))
    def test_22_south_reserve(self): self.assertEqual(min(EDGE[x] for x in range(QI[0], QI[1]))-QI[3], 3+21+6)
    def test_23_nothing_overlaps(self): self.assertFalse([k for k in HILL if IN(GATE, *k) or IN(QI, *k) or IN(HALL, *k)])
    def test_24_published(self): c = {r['item']: r['value'] for r in rows('ALTERNATIVE_2_CIRCULATION.csv')}; self.assertEqual([c[k] for k in ('maintenance_west', 'maintenance_east', 'drain_broken', 'drain_in_buildings', 'water_pits', 'reserve')], ['9', '9', '0', '0', '0', '6']); self.assertEqual(c['stairs_reached'].count('True'), 4)
class Diffs(unittest.TestCase):
    def test_30_clearance_patch(self):
        p = text(ROOT/'docs/reports/ADR-008-PROPOSED-SHOUHUANG-CLEARANCE.patch'); w = text(ROOT/'WORLD_LAYOUT_MASTER.json'); self.assertEqual(re.findall(r'^\+\+\+ b/(.*)$', p, re.M), ['WORLD_LAYOUT_MASTER.json']); self.assertEqual([l for l in p.split('\n') if l.startswith('-') and not l.startswith('---')], []); add = '\n'.join(l[1:] for l in p.split('\n') if l.startswith('+') and not l.startswith('+++')); a = '    "minimum_major_building_clearance_blocks": 32'; self.assertEqual(w.count(a), 1); new = json.loads(w.replace(a, add+'\n'+a)); e = new['separation_checks'].pop('approved_site_specific_clearance_exceptions'); self.assertEqual(new, json.loads(w)); self.assertEqual(list(e), ['qing:complex/shouhuang']); e = e['qing:complex/shouhuang']; self.assertEqual((e['minimum_clearance_blocks'], len(e['applies_only_to_pair']), e['approval_required_before_build']), (23, 2, True)); self.assertEqual(new['separation_checks']['minimum_major_building_clearance_blocks'], 32)
    def test_31_not_applied(self): w = text(ROOT/'WORLD_LAYOUT_MASTER.json'); self.assertNotIn('shouhuang', w.lower()); self.assertNotIn('jingshan', w.lower()); self.assertNotIn('Jingshan', text(ROOT/'CLAUDE.md'))
    def test_32_adr(self): self.assertIn('Status: **Proposed**', ADR); [self.assertIn(k, ADR) for k in ('(2338, 2003)', '(2343, 2113)', '(2341, 2062)', '23 blok kosong', '24,04', '**Aturan umum 32 blok tidak berubah.**')]; [self.assertIn(k, REP) for k in ('24,04', 'ALTERNATIVE-2-FINAL-AUDIT.md', 'cadangan, bukan lahan bangunan')]
if __name__ == '__main__': unittest.main()
