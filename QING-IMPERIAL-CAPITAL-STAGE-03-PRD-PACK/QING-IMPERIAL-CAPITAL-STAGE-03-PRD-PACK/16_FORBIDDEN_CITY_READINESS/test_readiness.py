#!/usr/bin/env python3
"""Checks for the Forbidden City readiness audit. Reads only; writes nothing."""
import collections, csv, unittest
from pathlib import Path
import numpy as np
import readiness as r
H = Path(__file__).resolve().parent; ROOT = r.S3.parents[1]; rd = lambda f: list(csv.DictReader((H/f).read_text(encoding='utf-8-sig').splitlines())); REP = (H/'FORBIDDEN-CITY-CONSTRUCTION-READINESS-REPORT.md').read_text(encoding='utf-8'); n = lambda v: f'{int(v):,}'.replace(',', '.')
B, Z = rd('BUILDING_STATUS.csv'), rd('CONSTRUCTION_ZONES.csv')
class Zones(unittest.TestCase):
    def test_twelve_zones_cover_the_palace_once(s): g = r.owner(); s.assertEqual(g.shape, (1551, 1201)); s.assertFalse((g < 0).any()); s.assertEqual(len(Z), 12); s.assertEqual(sum(int(q['land_blocks2']) for q in Z), 1201*1551); s.assertEqual(set(np.unique(g)), set(range(12)))
    def test_accepted_position(s): s.assertEqual(r.block(600, 775), ((2378, 3033), (23878, -1967))); s.assertEqual((r.CENTRE, r.SIZE), ((2378, 3033), (1201, 1551))); a = (ROOT/'docs'/'decisions'/'ADR-002-FORBIDDEN-CITY-ANCHOR.md').read_text(encoding='utf-8'); s.assertIn('Status: **Accepted**', a); s.assertIn('(2378, 3033)', a)
    def test_axis_buildings_stay_on_the_axis(s):
        for k in ('taihedian', 'zhonghedian', 'baohedian', 'qianqinggong', 'jiaotaidian', 'kunninggong'): q = next(q for q in B if q['id'].endswith('/'+k)); s.assertLessEqual(abs(int(q['local_x'])-r.gq.axis_column(r.CENTRE, int(q['local_z']))), 5, k)
class Status(unittest.TestCase):
    def test_counts(s): c = collections.Counter(q['status'] for q in B); s.assertEqual((len(B), c[r.READY], c[r.BLUE], c[r.DECIDE], c[r.BLOCKED]), (64, 0, 38, 25, 1)); s.assertEqual({q['blueprint'] for q in B}, {'tidak ada'}); s.assertEqual(len({q['id'] for q in B}), 64); [s.assertIn(k, REP) for k in ('**Blueprint: 0 dari 64 bagian', '**38 bagian**', '**12 zona**')]
    def test_whole_registry_is_covered(s): old = {q['id'] for q in csv.DictReader((r.S3/'08_DATA'/'FORBIDDEN_CITY_BUILDING_REGISTRY.csv').read_text(encoding='utf-8-sig').splitlines())}; s.assertEqual(old-{q['id'] for q in B}, set()); s.assertEqual({q['id'] for q in B if q['in_registry'] == 'ya'}, old); s.assertEqual(sum(q['in_registry'] == 'tidak' for q in B), 20)
    def test_twelve_palaces(s): p = ('yongshou', 'yikun', 'chuxiu', 'xianfu', 'changchun', 'qixiang', 'jingren', 'chengqian', 'zhongcui', 'jingyang', 'yonghe', 'yanxi'); q = [b for b in B if any(b['id'].endswith(f'/{k}gong') for k in p)]; s.assertEqual(len(q), 12); s.assertEqual(sum(b['status'] == r.BLUE for b in q), 7)
class Prototype(unittest.TestCase):
    def test_compound(s): p = r.parts(); s.assertEqual(len(p), 19); _, m = r.compound(); s.assertEqual((round(max(o['u1'] for o in m)-min(o['u0'] for o in m)), round(max(o['v1'] for o in m)-min(o['v0'] for o in m))), (79, 94)); c = collections.Counter(q[0] for q in p); s.assertEqual((c['Aula utama'], c['Aula belakang'], c['Sayap halaman depan'], c['Sayap halaman belakang']), (1, 1, 2, 2)); q = next(b for b in B if b['id'].endswith('jingrengong')); s.assertEqual((q['zone'], q['status'], q['world_x'], q['world_z']), ('FC-08', r.BLUE, '24009', '-2359')); s.assertIn('dunia (24009, −2359)', REP)
class People(unittest.TestCase):
    def test_all_112(s): q = rd('NPC_PLACEMENT.csv'); s.assertEqual((len(q), len({v['id'] for v in q})), (112, 112)); c = collections.Counter(v['group'] for v in q); s.assertEqual(c['Di luar Forbidden City'], 28); s.assertEqual(c['Penghuni'], 9); s.assertTrue(any(v['id'] == 'CHR-B2D3E956' and 'Ying' in v['name'] for v in q)); s.assertFalse([v for v in q if 'ermaisuri' in v['role']])
class Text(unittest.TestCase):
    def test_zone_figures(s):
        for q in Z: s.assertIn(n(q['land_blocks2']), REP, q['zone']); t = sum(int(q[k]) for k in ('paving_thousand_blocks', 'roof_thousand_blocks', 'timber_thousand_blocks', 'platform_thousand_blocks')); line = next(l for l in REP.splitlines() if q['zone'] in l and '| ' in l and n(q['land_blocks2']) in l); s.assertIn(f'| {t}', line, q['zone']); s.assertIn(f"| {q['outlines']} |", line)
    def test_seven_questions_and_limits(s): [s.assertIn(f'| {i}. ', REP) for i in range(1, 8)]; roof = sum(q[6] for q in r.parts() if q[0] not in ('Tembok keliling', 'Teras depan aula utama')); s.assertAlmostEqual((roof*6.2+79*95-roof)/1000, 25, delta=1); s.assertIn('sekitar 25 ribu blok', REP); [s.assertIn(k, REP) for k in ('Belum ada yang dibangun', 'BACKLOG', '±50%', 'bukan denah 1790', 'pemilik menyetujui')]
if __name__ == '__main__': unittest.main()
