#!/usr/bin/env python3
"""Independent checks of the closing audit of layout option 2: wall loads in closed form, moat levels, and the additions to the Shouhuang complex.
Run from this folder: python -m unittest test_final_audit"""
import csv, json, math, unittest
from pathlib import Path
import test_alternative2 as t2
H = Path(__file__).resolve().parent; ROOT = H.parents[2]; text = t2.text; rows = t2.rows; REP = text(H/'ALTERNATIVE-2-FINAL-AUDIT.md'); ADR = t2.ADR; comma = lambda v: v.replace('.', ',')
WALLS = {'utara': (7, 3, 11), 'selatan': (5, 2, 9)}; G = 9.81
def loads(h, t, b, water):
    """Closed-form thrust in two layers (moist above, submerged below) with 5 kPa on the slope; water stands to `water` above the underside of the slab, only behind the wall."""
    B, f = math.atan(.5), math.radians(30); k = math.cos(f)**2/(math.cos(B)*(1+math.sqrt(math.sin(f+B)*math.sin(f-B))/math.cos(B))**2); heel = b-t; Hv = h+2+heel/2; up = Hv-water; s1 = 5+19*up; s2 = s1+(20.5-G)*water; P = [(5*up, water+up/2), (19*up*up/2, water+up/3), (s1*water, water/2), ((s2-s1)*water/2, water/3)]; T = k*sum(p for p, _ in P); M = k*math.cos(B)*sum(p*a for p, a in P)+G*water**3/6; hor = T*math.cos(B)+G*water*water/2; ver = T*math.sin(B)
    ws = max(0, water-2); stone, slab, fill, top = 23*t*h, 23*b*2, heel*(19*(h-ws)+20.5*ws), 19*heel*heel/4; U = G*water*b/2; N = stone+slab+fill+top+ver-U; R = stone*t/2+slab*b/2+fill*(t+heel/2)+top*(t+heel*2/3)+ver*b; return .5*N/hor, R/(M+U*b*2/3)
class Walls(unittest.TestCase):
    CASES = {'Pengering bekerja, tanah lembap': 0, 'Pengering tersumbat sebagian, air setengah tinggi': .5, 'Pengering tersumbat penuh, air sampai bibir dinding': 1}
    def test_01_loads(self):
        r = {(x['wall'], x['case']): x for x in rows('WALL_LOAD_CASES.csv') if x['phi'] == '30'}
        for w, (h, t, b) in WALLS.items():
            for c, part in self.CASES.items(): s, o = loads(h, t, b, part*(h+2)); x = r[(w, c)]; self.assertAlmostEqual(s, float(x['sliding']), delta=.015, msg=(w, c)); self.assertAlmostEqual(o, float(x['overturning']), delta=.04, msg=(w, c)); self.assertIn(comma(x['sliding']), REP)
    def test_02_saturation_is_not_hidden(self):
        r = [x for x in rows('WALL_LOAD_CASES.csv')]; self.assertTrue(all(x['passes'] == 'TIDAK' for x in r if 'sebelumnya' in x['wall'])); self.assertLess(min(float(x['sliding']) for x in r if 'penuh' in x['case']), 1.15); [self.assertIn(k, REP) for k in ('Dinding belum boleh disebut aman', 'Belum diverifikasi', 'Tepat di batas')]; self.assertIn('belum terbukti aman', ADR)
    def test_03_foundation_is_not_undermined(self):
        r = {int(x['moat_y']): x for x in rows('MOAT_LEVEL_EFFECTS.csv')}[64]; drain, slab = 64-int(r['water_in_wall_drain']), 64-int(r['water_above_slab_underside']); self.assertEqual((drain, slab), (63, 62)); self.assertGreater(drain, slab)
        for x in (x for x in rows('WALL_LOAD_CASES.csv') if 'sebelumnya' not in x['wall']): b = int(x['base']); self.assertGreater({'utara': 2049-(2027+b), 'selatan': 2102-b-2076}[x['wall']], 0)
    def test_04_moat_levels(self):
        r = {int(x['moat_y']): x for x in rows('MOAT_LEVEL_EFFECTS.csv')}; self.assertEqual([int(r[y]['outlet_freeboard']) for y in (61, 62, 63, 64)], [1, 0, -1, -2]); s = [float(r[y]['north_sliding']) for y in (62, 63, 64)]; self.assertTrue(s[0] > s[1] > s[2]); self.assertIn('tidak punya ruang bebas', ADR)
    def test_05_slip_uses_wet_soil(self): r = {(x['wall'], x['phi'], x['pore_pressure_ratio']): float(x['factor']) for x in rows('WALL_SLIP_CIRCLES.csv') if x['cohesion_kPa'] == '5'}; self.assertTrue(all(r[(w, '30', '0.3')] < r[(w, '30', '0')] for w in WALLS)); self.assertIn('1,17', REP); self.assertIn('1,11', REP)
class Complex(unittest.TestCase):
    ADD = rows('SHOUHUANG_ADDITIONS.csv')
    def box(self, r): w, d, x, z = (int(r[k]) for k in ('width_x', 'depth_z', 'centre_x', 'centre_z')); return x-(w-1)//2, x+(w+1)//2, z-(d-1)//2, z+(d+1)//2
    def test_10_clear_of_everything(self):
        b = [self.box(r) for r in self.ADD]; hit = lambda p, q: p[0] < q[1] and q[0] < p[1] and p[2] < q[3] and q[2] < p[3]; fixed = [t2.HALL, t2.GATE, t2.QI, (2304, 2365, 1870, 1891)]
        self.assertFalse([1 for i, p in enumerate(b) for q in fixed+b[i+1:] if hit(p, q)]); self.assertFalse([k for k in t2.HILL if any(p[0]-3 <= k[0] < p[1]+3 and p[2]-3 <= k[1] < p[3]+3 for p in b)])
    def test_11_no_wider_exception(self):
        for r in self.ADD:
            p = self.box(r)
            for q, k in ((t2.HALL, 'to_hall'), (t2.GATE, 'to_gate')): d = math.hypot(max(0, q[0]-p[1], p[0]-q[1]), max(0, q[2]-p[3], p[2]-q[3])); self.assertGreaterEqual(d, 32); self.assertLessEqual(abs(d-float(r[k])), .5)
        self.assertEqual(json.dumps([l for l in text(ROOT/'docs/reports/ADR-008-PROPOSED-SHOUHUANG-CLEARANCE.patch').split('\n') if 'applies_only_to_pair' in l]).count('Shouhuang'), 2)
    def test_12_path_through_the_gateways(self):
        posts = [(b[0], b[1], b[2]+i, b[2]+i+2) for r in self.ADD if 'Gapura' in r['part'] for b in [self.box(r)] for i in (0, 7, 18, 25)]; self.assertEqual(len(posts), 8); old = t2.free; t2.free = lambda x, z: old(x, z) and not any(p[0] <= x < p[1] and p[2] <= z < p[3] for p in posts)
        try: self.assertTrue(t2.reach(9, -1) and t2.reach(9, 1))
        finally: t2.free = old
        self.assertEqual({posts[2][2]-posts[1][3]}, {9})
    def test_13_axis_chain(self):
        c = rows('SHOUHUANG_AXIS_CHAIN.csv'); south = [r for r in c if r['part'] in ('Halaman luar selatan', 'Lapangan gapura', 'Gapura selatan')]; self.assertEqual(sum(int(r['blocks_at_1_6']) for r in south), 143); self.assertEqual({r['blocks_now'] for r in south}, {'0'}); self.assertIn('143 blok', REP); self.assertEqual(sum(round(float(r['metres'])*1.6) for r in south), 143)
    def test_14_needs_are_all_listed(self):
        n = rows('SHOUHUANG_NEEDS.csv'); lost = {r['part'] for r in n if r['status'] == 'Tidak tertampung'}; self.assertEqual(len(lost), 8); self.assertTrue(all(k in REP for k in ('halaman luar selatan', '砖城门', '配殿', '碑亭', '朵殿'))); self.assertIn('Belum semua kebutuhan kawasan utara tertampung', REP)
    def test_16_only_what_was_approved(self):
        a = [r for r in self.ADD if r['state'] == 'Masuk rancangan']; o = [r for r in self.ADD if r['state'] != 'Masuk rancangan']; self.assertEqual((len(a), len(o)), (7, 2)); self.assertTrue(all('Gapura' in r['part'] for r in o)); self.assertFalse([r for r in a if 'Gapura' in r['part']]); self.assertEqual({r['state'] for r in o}, {'OPTIONAL / UNRESOLVED'}); [self.assertIn('OPTIONAL / UNRESOLVED', x) for x in (ADR, REP)]; self.assertIn('**bukan bagian rancangan utama**', ADR); self.assertIn('bukti historis atau kebutuhan tata ruang yang kuat', ADR); self.assertIn('dua pintu samping', ADR); self.assertNotIn('(2208, 2019)', ADR); self.assertNotIn('dasharray="4 3"', text(H/'ALTERNATIVE-2-FINAL-PLAN.svg'))
    def test_17_assumptions_are_marked(self):
        for r in self.ADD:
            if r['state'] != 'Masuk rancangan': continue
            line = [next(l for l in x.split('\n') if f"({r['centre_x']}, {r['centre_z']})" in l and l.count('|') == 8) for x in (ADR, REP)]
            for l in line: c = [q.strip().strip('*').lower() for q in l.split('|')]; self.assertEqual(c[5:8], [r[k] for k in ('name_basis', 'size_basis', 'position_basis')], r['part']); self.assertEqual(c[3], f"{r['width_x']} × {r['depth_z']}")
        self.assertGreaterEqual(sum('asumsi desain' in (r['name_basis'], r['size_basis']) for r in self.ADD if r['state'] == 'Masuk rancangan'), 5)
    def test_18_not_called_complete(self): [self.assertIn(k, ADR) for k in ('**Kompleks Shouhuang belum selesai dirancang.**', 'Pengorbanan desain yang terdokumentasi', '配殿', '碑亭', '朵殿', '砖城门')]; self.assertIn('Kompleks Shouhuang belum lengkap', REP)
    def test_19_yards_can_be_walked(self):
        o, i = (2217, 2456, 1912, 2005), (2246, 2427, 1927, 2005); door = ((2236, 2241), (2432, 2437)); b = [self.box(r) for r in self.ADD if r['state'] == 'Masuk rancangan']; ok = lambda x, z: o[0]+2 <= x < o[1]-2 and o[2]+2 <= z < (o[3] if any(p <= x < q for p, q in door) else o[3]-3) and not (i[0] <= x < i[1] and z >= i[2]) and not any(q[0] <= x < q[1] and q[2] <= z < q[3] for q in b); c = {(x, z) for x in range(o[0], o[1]) for z in range(o[2], o[3]) if all(ok(x+p, z+q) for p in range(5) for q in range(5))}; seen, todo = {(2236, 2000)}, [(2236, 2000)]; self.assertIn((2236, 2000), c)
        while todo:
            x, z = todo.pop()
            for k in ((x+1, z), (x-1, z), (x, z+1), (x, z-1)):
                if k in c and k not in seen: seen.add(k); todo.append(k)
        self.assertIn((2432, 2000), seen)
    def test_15_status(self): self.assertIn('Status: **Proposed**', ADR); self.assertNotIn('Jingshan', text(ROOT/'CLAUDE.md')); self.assertNotIn('shouhuang', text(ROOT/'WORLD_LAYOUT_MASTER.json').lower())
if __name__ == '__main__': unittest.main()
