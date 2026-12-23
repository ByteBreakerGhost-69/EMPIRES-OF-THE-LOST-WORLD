#!/usr/bin/env python3
"""Automated tests for ADR-012 (PROPOSED). Run: python -m unittest -v test_grid_quantization   (standard library only; reads canonical data, writes nothing)"""
import csv, json, math, random, shutil, subprocess, unittest
from pathlib import Path
import grid_quantization as g
H = Path(__file__).resolve().parent; ROOT = H.parents[2]; A = (2378, 3033); VEC = H/'ROUNDING_TEST_VECTORS.csv'
def table(p):
    with open(p, encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))
load = lambda p: json.loads((ROOT/p).read_text(encoding='utf-8'))
class Rounding(unittest.TestCase):
    def test_translation_invariance(self):
        for k in range(-40000, 40001): x = k/4; self.assertEqual(g.snap(x)-5000, g.snap(x-5000)); self.assertEqual(g.block_of(x)+21500, g.block_of(x+21500))
    def test_negative_halves(self): self.assertEqual([g.snap(v) for v in (-2.5, -1.5, -.5, .5, 1.5, 2.5)], [-2, -1, 0, 1, 2, 3])
    def test_half_away_breaks_frames(self):
        f = lambda v: math.floor(v+.5) if v >= 0 else math.ceil(v-.5); self.assertEqual((f(4049.5)-5000, f(4049.5-5000)), (-950, -951)); self.assertEqual(g.snap(4049.5)-5000, g.snap(4049.5-5000))
    def test_adjacent_edges_never_gap_or_overlap(self):
        random.seed(1)
        for _ in range(2000): e = sorted(random.uniform(-3000, 3000) for _ in range(5)); s = [g.snap(v) for v in e]; self.assertEqual(sum(b-a for a, b in zip(s, s[1:])), s[-1]-s[0])
    def test_round_trip(self):
        for p in ((0, 0), (2378, 3033), (-7, 9999)): self.assertEqual(g.to_local(*g.to_world(*p)), p)
class Parity(unittest.TestCase):
    def test_canonical_records_follow_the_odd_centre_block_rule(self):
        n = 0
        for r in load('blueprints/json/structure_registry.json')['structures']+load('SITE_PLACEMENT_MASTER.json')['fixed_placements']:
            b = r.get('bounding_box_world') or r.get('bounds')
            if not b or r.get('center_x') is None: continue
            self.assertEqual(g.bounds(r['center_x'], r['width_x']), (b['x_min'], b['x_max_exclusive'])); self.assertEqual(g.bounds(r['center_z'], r['length_z']), (b['z_min'], b['z_max_exclusive'])); n += 1
        self.assertGreaterEqual(n, 27)
    def test_even_centred_footprint_is_refused(self):
        for s in (0, 2, 1200, 1550): self.assertRaises(ValueError, g.bounds, 0, s)
    def test_anchor_inverts_bounds(self):
        for s in (1, 41, 1201, 1551):
            for a in (-9, 0, 2378): self.assertEqual(g.anchor_of(*g.bounds(a, s)), a)
class Accepted(unittest.TestCase):
    def test_adr_015_boundary(self): lo, hi = g.bounds_from_edge(5483, 24); self.assertEqual(lo, 5483); self.assertEqual(g.to_world(0, lo)[1], 483); s = load('SITE_PLACEMENT_MASTER.json')['fixed_placements']; self.assertEqual(next(p for p in s if p['placement_id'] == 'qing:district/admin')['bounds']['z_max_exclusive']+32, 483)
    def test_adr_005_angle(self): self.assertLess(abs(math.degrees(math.atan(1/g.RUN))-2.2), .003)
    def test_adr_005_gate_centres_unchanged(self):
        rows = table(H.parent/'11_MAP_GEOREFERENCE/AXIS_ANGLE_COORDINATES.csv'); n = 0
        for r in rows:
            if r['group'] == 'Gerbang di poros': self.assertEqual(g.axis_column(A, int(r['local_z_2p2'])), int(r['local_x_2p2']), r['item']); n += 1
        self.assertEqual(n, 5)
class Raster(unittest.TestCase):
    def setUp(self): self.odd = g.raster(A, 1201, 1551); self.even = g.raster(A, 1200, 1550, half=False)
    def test_row_solver_equals_the_inequality(self):
        random.seed(2)
        for w, l, h in ((1201, 1551, True), (1200, 1550, False), (9, 21, True)):
            R = g.raster(A, w, l, h)
            for _ in range(20000): x, z = random.randint(A[0]-w, A[0]+w), random.randint(A[1]-l, A[1]+l); q = R.get(z); self.assertEqual(bool(q and q[0] <= x < q[1]), g.inside(x, z, A, w, l, h))
    def test_no_tie_is_possible(self): self.assertTrue(all(g.NORM2 % d for d in range(2, 27)))
    def test_half_turn_symmetry(self):
        for R, c in ((self.odd, 2*A[1]), (self.even, 2*A[1]-1)):
            for z, (lo, hi) in R.items(): x = 2*A[0] if c % 2 == 0 else 2*A[0]-1; self.assertEqual(R[c-z], (x-hi+1, x-lo+1))
    def test_raster_moves_with_the_frame(self): w = g.raster(g.to_world(*A), 1201, 1551); self.assertEqual({z+5000: (a-21500, b-21500) for z, (a, b) in w.items()}, self.odd)
    def test_wall_ring_has_no_diagonal_gap(self):
        inner = g.raster(A, 1201-18, 1551-18)                                          # 9 thick, test value from the archived blueprint 02
        flood_free = set(); lo, hi = min(self.odd), max(self.odd)
        for z in range(lo, hi):
            for side in (0, 1):
                w = lambda k: ((self.odd[k][0], inner[k][0]) if side == 0 else (inner[k][1], self.odd[k][1])) if k in inner else self.odd[k]
                a, b = w(z), w(z+1); self.assertGreaterEqual(min(a[1], b[1])-max(a[0], b[0]), 1, z)
    def test_axis_centre_is_inside_and_central(self): self.assertEqual(g.axis_column(A, A[1]), A[0]); lo, hi = self.odd[A[1]]; self.assertEqual(A[0]-lo, hi-1-A[0])
class Simulation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import sys; old = sys.argv; sys.argv = ['test']; import palace_quantization_simulation as p; cls.p = p; sys.argv = old
    def test_no_collision_and_32_blocks_for_both_sizes(self):
        for q in self.p.MODELS:
            for n, r in self.p.SITES.items():
                for R in (q.moat, q.wumen): self.assertGreaterEqual(self.p.gap(R, r), 32, (q.name, n))
                for k, b in q.gates.items():
                    d = self.p.rect(b, r); self.assertTrue(d == 0 or d >= 32, (q.name, k, n)); self.assertGreater(d, 0, (q.name, k, n))
    def test_boundary_and_axis(self):
        for q in self.p.MODELS:
            self.assertEqual(q.gates['Zhengyangmen'][2], 5483)
            for b in q.gates.values(): self.assertLessEqual(abs(q.axis_error(b)), .5)
    def test_axis_tie_rule(self): self.assertEqual([z for z in range(3033, 3085) if (2*(z-3033)+26) % 52 == 0], [3046, 3072]); self.assertEqual(g.axis_column(A, 3046), 2379)
class CrossLanguage(unittest.TestCase):
    """The same vectors in JavaScript and Java. Skipped where the runtime is missing."""
    def vectors(self): return [(float(r['value']), int(r['snap'])) for r in table(VEC)]
    def test_python(self): self.assertTrue(all(g.snap(v) == s for v, s in self.vectors()))
    @unittest.skipUnless(shutil.which('node'), 'node not installed')
    def test_javascript(self): v = self.vectors(); out = subprocess.run(['node', '-e', 'const v=JSON.parse(process.argv[1]);console.log(JSON.stringify(v.map(x=>Math.floor(x+0.5)+0)))', json.dumps([x for x, _ in v])], capture_output=True, text=True, check=True).stdout; self.assertEqual(json.loads(out), [s for _, s in v])
    @unittest.skipUnless(shutil.which('jshell'), 'jshell not installed')
    def test_java(self):
        v = self.vectors(); code = 'double[] v={'+','.join(repr(x) for x, _ in v)+'};\nfor(double x:v) System.out.println("R "+(long)Math.floor(x+0.5));\n/exit\n'; out = subprocess.run([shutil.which('jshell'), '-s', '-'], input=code, capture_output=True, text=True, check=True).stdout; self.assertEqual([int(l.split()[1]) for l in out.splitlines() if l.startswith('R ')], [s for _, s in v])
if __name__ == '__main__': unittest.main()
