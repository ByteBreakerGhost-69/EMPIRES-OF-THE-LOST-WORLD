#!/usr/bin/env python3
"""Independent checks of the layout options (ADR-008). Hill, moat and clearances are rebuilt here with their own formulas.
Run from this folder: python -m unittest test_layout_options"""
import csv, json, math, unittest
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parents[2]; text = lambda p: Path(p).read_text(encoding='utf-8-sig'); rows = lambda f: list(csv.DictReader(text(H/f).splitlines()))
POS = {r['option']: r for r in rows('LAYOUT_POSITIONS.csv')}; ROOM = {(r['option'], r['demand']): r for r in rows('LAYOUT_ROOM.csv')}; TECH = {r['option']: r for r in rows('LAYOUT_TECHNICAL.csv')}; REP = text(H/'NORTH-LAYOUT-OPTIMIZATION.md'); ADR = text(ROOT/'docs/decisions/ADR-008-JINGSHAN-AND-NORTH-AXIS.md')
T = math.atan(1/26); C, S = math.cos(T), math.sin(T); XC, HALL_S = 2341, 1968; TOPS = ((0, 18, 13), (-53, 14, 12), (53, 14, 12), (-95, 10, 10), (95, 10, 10)); CUT = {'0': (0, 0), '1': (0, 16), '2': (12, 8), '3': (12, 12)}; X = range(-28, 29)
def moat(x, wide): return next(z for z in range(2090, 2200) if abs((x-2378)*C-(z-3033)*S) <= (1401+2*wide)/2 and abs((x-2378)*S+(z-3033)*C) <= (1751+2*wide)/2)
def h(x, z): return max(0, *(math.floor(t-math.hypot(max(0, abs(x-o)-k), max(0, abs(z)-k))/2+1e-9) for o, t, k in TOPS))
FULL = {(x, z): v for x in range(-130, 131) for z in range(-50, 51) if (v := h(x, z)) > 0}; I = lambda k, f: int(POS[k][f])
def hill(k): zc = I(k, 'hill_z'); n, s = CUT[k]; b = {(x, z+zc): v for (x, z), v in FULL.items() if not (x in X and (n and z+zc < zc-47+n or s and z+zc >= zc+48-s))}; first = I(k, 'gate_z_max_exclusive')+9; return b if k == '0' else {q: w for q, v in b.items() if (w := min(v, q[1]-first+1) if 29 <= abs(q[0]) <= 33 and q[1] < zc else v) > 0}
HILL = {k: hill(k) for k in CUT}
class Layout(unittest.TestCase):
    def test_01_hill_kept(self):
        for k, b in HILL.items(): zc = I(k, 'hill_z'); self.assertEqual([b[(o, zc)] for o in (-95, -53, 0, 53, 95)], [10, 14, 18, 14, 10], k); self.assertEqual([min(b.get((x, zc), 0) for x in range(a, c)) for a, c in ((-95, -53), (-53, 0), (0, 53), (53, 95))], [7, 9, 9, 7], k)
    def test_02_cut_and_walls(self):
        for k, b in HILL.items():
            zc = I(k, 'hill_z'); n, s = CUT[k]; self.assertEqual(sum(FULL.values())-sum(b.values()), int(TECH[k]['cut_blocks']), k); self.assertEqual(max(b.get((x, zc-47+n), 0) for x in X) if n else 0, int(TECH[k]['north_wall_height']), k); self.assertEqual(max(b.get((x, zc+47-s), 0) for x in X) if s else 0, int(TECH[k]['south_wall_height']), k)
        self.assertEqual([max(int(TECH[k]['north_wall_height']), int(TECH[k]['south_wall_height'])) <= 8 for k in '0123'], [True, False, True, True])
    def measure(self, k, wide):
        b = HILL[k]; g0, g1, q0, q1 = (I(k, f) for f in ('gate_z_min', 'gate_z_max_exclusive', 'qiwang_z_min', 'qiwang_z_max_exclusive')); gx, qx, zc = I(k, 'gate_x')-XC, I(k, 'qiwang_x')-XC, I(k, 'hill_z'); first = {}; last = {}
        for x, z in b: first[x] = min(first.get(x, z), z); last[x] = max(last.get(x, z), z)
        return g0-HALL_S, min(first[x] for x in range(gx-21, gx+22))-g1, q0-1-max(last[x] for x in range(qx-16, qx+17)), min(moat(x+XC, wide) for x in range(qx-16, qx+17))-q1
    def test_03_room(self):
        for k in CUT:
            for name, (court, path, street, wide) in {'sekarang': (16, 5, 17, 0), 'moat 6': (16, 5, 17, 6), 'akses 9, jalan 21': (16, 9, 21, 0), 'halaman 24': (24, 5, 17, 0), 'ketiganya': (24, 9, 21, 6), 'ketiganya, halaman 32': (32, 9, 21, 6)}.items():
                a, b, c, d = self.measure(k, wide); r = ROOM[(k, name)]; self.assertEqual((a-court, b-3-path, c-3, d-3-street), tuple(int(r[f]) for f in ('court', 'north_path', 'behind_qiwang', 'south_street')), (k, name))
    def test_04_all_three_at_once(self): self.assertEqual([ROOM[(k, 'ketiganya')]['fits'] for k in '0123'], ['TIDAK', 'ya', 'ya', 'ya']); self.assertEqual([ROOM[(k, 'ketiganya, halaman 32')]['fits'] for k in '0123'], ['TIDAK', 'TIDAK', 'TIDAK', 'ya'])
    def test_05_stairs_untouched(self):
        for k, b in HILL.items():
            zc = I(k, 'hill_z')
            for x0 in (-33, 29):
                for x in range(x0, x0+5): self.assertEqual({z: v for (i, z), v in b.items() if i == x and z >= I(k, 'gate_z_max_exclusive')+12}, {z+zc: v for (i, z), v in FULL.items() if i == x and z+zc >= I(k, 'gate_z_max_exclusive')+12}, k)
    def test_06_water(self):
        for k, b in HILL.items():
            low = {c for c in b if any((c[0]+i, c[1]+j) not in b for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))}; todo = list(low)
            while todo:
                x, z = todo.pop()
                for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    c = (x+i, z+j)
                    if c in b and c not in low and b[c] >= b[(x, z)]: low.add(c); todo.append(c)
            self.assertEqual(len(low), len(b), k)
    def test_07_old_sites_far_away(self):
        z = min(p['bounds']['z_min']+5000 for p in json.loads(text(ROOT/'SITE_PLACEMENT_MASTER.json'))['fixed_placements'] if p['region'] == 'qing'); self.assertGreater(z, 2300)
    def test_08_turned_clearance(self):
        """Two parallel bodies turned about centres on the axis: distance along the axis minus half depths."""
        r = {x['pair']: x for x in rows('COMPLEX_CLEARANCES.csv')}
        for court in (16, 24, 32): d = (HALL_S+court+11-1947)/C-(41+23)/2; self.assertLessEqual(abs(d-float(r[f'Aula – gerbang Shouhuang, halaman {court}']['both_turned'])), 1.1)
    def test_09_documents(self):
        for k in '0123':
            for a in ('gate', 'hill', 'qiwang'): self.assertIn(f"({POS[k][a+'_x']}, {POS[k][a+'_z']})", REP)
        self.assertIn('Status: **Proposed**', ADR); self.assertIn('Alternatif 2', ADR); self.assertIn('"minimum_major_building_clearance_blocks": 32', text(ROOT/'WORLD_LAYOUT_MASTER.json')); self.assertNotIn('Jingshan', text(ROOT/'CLAUDE.md'))
    def test_10_option_2_keeps_exception_land(self): self.assertEqual((I('2', 'hill_z_min'), I('2', 'hill_z_max_exclusive')), (2015, 2110)); self.assertIn('"z_min": -2985', text(ROOT/'docs/reports/ADR-008-PROPOSED-JINGSHAN-EXCEPTION.patch'))
if __name__ == '__main__': unittest.main()
