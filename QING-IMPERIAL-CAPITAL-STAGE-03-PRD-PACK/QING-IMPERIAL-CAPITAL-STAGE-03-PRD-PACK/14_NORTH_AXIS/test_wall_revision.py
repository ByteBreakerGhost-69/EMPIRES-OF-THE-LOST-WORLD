#!/usr/bin/env python3
"""Independent checks of the wall revision (ADR-008, PROPOSED). The whole-wall forces are added up again here from thin slices, not with the module's formulas.
Run from this folder: python -m unittest test_wall_revision"""
import csv, math, unittest
from pathlib import Path
import wall_revision as w
H = Path(__file__).resolve().parent; ROOT = H.parents[2]; S3 = H.parent; text = lambda p: Path(p).read_text(encoding='utf-8-sig'); rows = lambda f: list(csv.DictReader(text(H/f).splitlines())); num = lambda v, d=2: f'{float(v):.{d}f}'.replace('.', ',')
ADR, REP = text(ROOT/'docs/decisions/ADR-008-JINGSHAN-AND-NORTH-AXIS.md'), text(H/'JINGSHAN-WALL-REVISION.md'); HYD = text(S3/'15_HYDROLOGY/RETAINING-WALL-HYDROLOGY-ASSESSMENT.md'); R = rows('WALL_REVISION_STATES.csv'); NEW = [r for r in R if r['design'] == 'Revisi']
WALL = {'utara': (7, [13, 11, 10, 8, 6, 5, 3], 15), 'selatan': (5, [11, 9, 7, 4, 2], 13)}
def slices(h, steps, base, share, moat, phi=30):
    """Sliding and overturning about the front edge, by adding thin horizontal slices of thrust and one-block columns of weight."""
    lip = 64+h; back = max(min(moat, lip), 63) if not share else 62+share*(h+2); front = min(moat, 64); b, f = math.atan(.5), math.radians(phi); K = math.cos(f)**2/(math.cos(b)*(1+math.sqrt(math.sin(f+b)*math.sin(f-b))/math.cos(b))**2); top = lip+base/2; m = 4000; dy = (top-62)/m; sv = 5.; Fh = Mo = V = 0.
    for i in range(m):
        y = top-(i+.5)*dy; g = 20.5-9.81 if y < back else 19.; p = K*(sv+g*dy/2)*dy; sv += g*dy; u = 9.81*(max(0, back-y)-max(0, front-y))*dy; Fh += p*math.cos(b)+u; Mo += (p*math.cos(b)+u)*(y-62); V += p*math.sin(b)
    N, M = V, V*base
    for i in range(base):
        s = 64+sum(1 for q in steps if i < q); s = lip+i//2 if i < steps[-1] else s; hill = lip+(i+.5)/2; soil = max(0, hill-s); wet = min(soil, max(0, back-s)); g = 23*(s-62)+19*(soil-wet)+20.5*wet; N += g; M += g*(i+.5)
    U = 9.81*((back-62)+(front-62))/2*base; Mu = 9.81*((front-62)*base**2/2+(back-front)*base**2/3); return .5*(N-U)/Fh, M/(Mo+Mu)
class Revision(unittest.TestCase):
    def test_01_dimensions(self):
        for k, (h, s, b) in WALL.items(): d = w.NEW[k]; self.assertEqual((d['h'], d['stem'], d['base'], d['pad']), (h, s, b, 3)); self.assertEqual(b-s[0], 2); self.assertIn(', '.join(map(str, s)), REP)
        for v in ('| Badan batu bertangga, lebar dari bawah ke puncak | 13 ke 3 | 11 ke 2 |', '| 15 × 2 | 13 × 2 |', '| Tinggi terbesar | **7** | **5** |'): self.assertIn(v, ADR)
    def test_02_seven_states_recomputed(self):
        self.assertEqual(len(w.STATES), 7)
        for k, (h, s, b) in WALL.items():
            for nm, share, moat, _ in w.STATES:
                r = next(x for x in NEW if (x['wall'], x['phi'], x['state']) == (k, '30', nm)); a, t = slices(h, s, b, share, moat); self.assertAlmostEqual(a, float(r['sliding']), delta=.02, msg=(k, nm)); self.assertAlmostEqual(t, float(r['overturning']), delta=.05, msg=(k, nm))
    def test_03_new_walls_meet_the_targets(self): self.assertEqual(len(NEW), 28); self.assertTrue(all(r['whole_wall'] == r['inside_stone'] == 'memenuhi' for r in NEW)); self.assertTrue(all(abs(float(r['joint_eccentricity'])) <= 1/6 for r in NEW))
    def test_04_old_walls_stay_failed(self):
        a = [r for r in R if r['design'].startswith('Lama')]; b = [r for r in R if r['design'].startswith('Usulan')]; self.assertEqual((len(a), len(b)), (28, 28)); self.assertTrue(all(r['whole_wall'] == 'TIDAK' for r in a)); self.assertTrue(all(r['inside_stone'] == 'TIDAK' for r in b if 'Jenuh' in r['state']))
    def test_05_same_states_as_hydrology(self):
        t = text(S3/'15_HYDROLOGY/wall_reaudit.py'); [self.assertIn(f"{share or '0.'}".lstrip('0') if share == .5 else f'{share:.0f}.', t) for _, share, _, _ in w.STATES]; self.assertEqual([(s, m, c) for _, s, m, c in w.STATES], [(0, 62.3, 'normal'), (0, 63, 'normal'), (.5, 62.3, 'terganggu'), (0, 64, 'terganggu'), (.5, 64, 'ekstrem'), (1, 62.3, 'ekstrem'), (1, 62, 'ekstrem')])
        for v in ('62,30', '62,21', '62,69', '62,92', '63,27', '64,00'): self.assertIn(v, REP)
        a7 = text(ROOT/'docs/decisions/ADR-007-CAPITAL-HYDROLOGY.md'); [self.assertIn(v, a7) for v in ('62,69', '63,27', '64,00')]
    def test_06_lower_parts(self): r = rows('WALL_REVISION_HEIGHTS.csv'); self.assertEqual([(x['wall'], x['height']) for x in r], [('utara', str(i)) for i in (7, 6, 5, 4)]+[('selatan', str(i)) for i in (5, 4, 3, 2)]); self.assertTrue(all(x['seven_states_phi_30_and_28'] == 'memenuhi' for x in r))
    def test_07_settlement_is_a_blocker(self):
        r = rows('WALL_REVISION_SETTLEMENT.csv'); self.assertTrue(all((x['without_preload'] == 'TIDAK') == (int(x['wall_and_hill_mm']) > 50) for x in r)); g = {(x['wall'], x['stiffness_MPa'], x['soft_depth']): x for x in r}; self.assertGreater(int(g['utara', '60', '30']['wall_and_hill_mm']), 58); self.assertEqual(g['utara', '30', '30']['with_preload'], 'TIDAK')
        for k in ('utara', 'selatan'): [self.assertIn(g[k, e, d]['wall_and_hill_mm'], REP) for e, d in (('30', '30'), ('30', '15'), ('45', '30'), ('60', '30'), ('60', '15'), ('100', '15'))]
        for t in (ADR, REP, HYD): self.assertIn('BLOCKER', t); self.assertIn('survei tanah', t.lower())
    def test_08_strip_load(self): self.assertAlmostEqual(w.strip(0, 1., -1, 1), .818, places=3); self.assertAlmostEqual(w.strip(0, 2., -1, 1), .550, places=3); self.assertAlmostEqual(w.strip(0, 1., -500, 500), 1, places=3)       # textbook values under the middle of a strip
    def test_09_slip(self):
        r = {(x['wall'], x['phi'], x['cohesion_kPa']): x for x in rows('WALL_REVISION_SLIP.csv')}
        for k in WALL: self.assertGreaterEqual(float(r[k, '30', '0']['very_wet']), 1.1); self.assertGreaterEqual(float(r[k, '30', '0']['dry']), 1.5); self.assertLess(float(r[k, '28', '0']['very_wet']), 1.1); self.assertIn(num(r[k, '28', '0']['very_wet']), REP); self.assertIn(num(r[k, '28', '0']['very_wet']), ADR)
    def test_10_buried_in_the_hill(self):
        import alternative2_audit as a2
        for k, (h, s, b) in WALL.items():
            for x in a2.NOTCH:
                col = lambda i: a2.at(x, 2027+i if k == 'utara' else 2101-i); q = s[-col(0):]; self.assertTrue(all(lv < col(i) for lv, wd in enumerate(q) for i in range(wd))); self.assertTrue(all(col(i) > 0 for i in range(q[0]+2)))
    def test_11_area_is_unchanged(self):
        import alternative2_audit as a2
        g = w.geometry(); n, s = g['utara'], g['selatan']; self.assertEqual((n['face'], s['face'], n['heights'], s['heights'], n['length'], s['length']), (2027, 2102, (7, 4), (5, 2), 57, 57)); self.assertEqual((n['building_gap'], s['building_gap']), (12, 3)); self.assertEqual((n['pad'], s['pad']), ((2025, 2044), (2087, 2102))); self.assertEqual((2049-n['pad'][1], s['pad'][0]-2076), (n['terrace_gap'], s['terrace_gap'])); self.assertEqual((n['cut_hits'], s['cut_hits']), (0, 2)); self.assertEqual(sum(a2.B.values()), 144334); self.assertEqual(a2.THICK, {k: v[1][-1] for k, v in WALL.items()})
        self.assertIn('2 blok ke tapak Qiwang Lou', ADR); self.assertIn('2 blok ke tapak Qiwang Lou', REP); self.assertIn('| Jalur pemeliharaan keliling bukit | 9 |', ADR); self.assertIn('| **Cadangan selatan** | **6** |', ADR)
        self.assertLess(2102+2*13, min(a2.EDGE[6][x] for x in a2.NOTCH)-6)                 # the foot of the temporary fill stays out of the southern reserve
    def test_12_old_design_is_marked(self):
        for f in (H/'ALTERNATIVE-2-FINAL-AUDIT.md', H/'RETAINING-WALL-DETAIL.svg', H/'NORTH-LAYOUT-OPTIMIZATION.md', H/'JINGSHAN-WALL-REVISION.md', S3/'15_HYDROLOGY/RETAINING-WALL-HYDROLOGY-ASSESSMENT.md', ROOT/'docs/decisions/ADR-008-JINGSHAN-AND-NORTH-AXIS.md'): self.assertIn('SUPERSEDED / NOT FOR CONSTRUCTION', text(f), f.name)
        self.assertNotIn('RETAINING-WALL-DETAIL.svg', ADR); self.assertNotIn('| 11 × 2 | 9 × 2 |', ADR)
    def test_13_never_called_safe(self): self.assertIn('Status: **Proposed**', ADR); self.assertIn('belum terbukti aman', ADR); self.assertIn('belum boleh dinyatakan aman', REP); self.assertIn('belum boleh dinyatakan aman', HYD)
    def test_14_numbers_in_the_documents(self):
        for r in (x for x in NEW if x['phi'] == '30'): v = ' / '.join(num(r[q]) for q in ('sliding', 'overturning', 'bearing')); self.assertIn(v, REP, (r['wall'], r['state']))
        for s in ('Drainase bekerja, moat Y 63', 'Jenuh penuh, moat Y 62,30'):
            for r in (x for x in NEW if x['phi'] == '30' and x['state'] == s): [self.assertIn(num(r[q]), ADR) for q in ('sliding', 'overturning', 'bearing')]; self.assertIn(' / '.join(num(r[q]) for q in ('sliding', 'overturning', 'bearing')), HYD)
if __name__ == '__main__': unittest.main()
