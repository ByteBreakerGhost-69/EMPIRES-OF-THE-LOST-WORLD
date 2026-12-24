#!/usr/bin/env python3
"""Checks for the extreme flood diversion study (PROPOSED). Storms run on the coarse 100-block grid; writes nothing."""
import csv, json, unittest
from pathlib import Path
import numpy as np
import diversion as x, diversion_tables as tb, second_calculation as ss
g, e, w = x.g, x.e, x.w; H = Path(__file__).resolve().parent; HY = H.parent; rd = lambda p: {q['id']: q for q in csv.DictReader(Path(p).read_text(encoding='utf-8-sig').splitlines())}; text = lambda p: Path(p).read_text(encoding='utf-8-sig'); n = lambda q, d=2: f'{float(q):.{d}f}'.replace('.', ',')
T, B = rd(H/'DIVERSION_SCENARIOS.csv'), rd(H/'DIVERSION_BALANCE.csv'); REP = text(H/'EXTREME-FLOOD-DIVERSION-REPORT.md'); A7 = text(w.ROOT/'docs'/'decisions'/'ADR-007-CAPITAL-HYDROLOGY.md'); OK = lambda i: T[i]['verdict'] == 'TERPENUHI'
class Place(unittest.TestCase):
    def test_works_stay_outside_the_capital_and_inside_the_java_world(s):
        L = json.loads(text(w.ROOT/'WORLD_LAYOUT_MASTER.json'))['regions']['qing_empire']; j, b = L['java_envelope'], L['bedrock_envelope']; s.assertEqual([b[k] for k in ('x_min', 'x_max', 'z_min', 'z_max')], [21500, 26500, -5000, 5000]); lo = (j['x_min']-21500, j['x_max']-21500, j['z_min']+5000, j['z_max']+5000); s.assertEqual(lo, (-2500, 7500, -10000, 20000))
        for q in (x.P_BOX, x.H1_BOX, x.H2_BOX, x.F_BOX, x.G_BOX): s.assertTrue(lo[0] <= q[0] < q[1] <= lo[1] and lo[2] <= q[2] < q[3] <= lo[3]); s.assertTrue(q[0] >= 5000 or q[1] <= 0 or q[2] >= 10000 or q[3] <= 0)
        s.assertTrue(all(q[0] >= 5000 or q[1] <= 0 for q in x.K_LINE))
    def test_areas_do_not_overlap(s): q = (x.P_BOX, x.H1_BOX, x.H2_BOX, x.F_BOX, x.G_BOX); s.assertFalse([1 for i, a in enumerate(q) for b in q[i+1:] if a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]])
    def test_assumed_ground_is_allowed_lowland(s): t = json.loads(text(w.ROOT/'WORLD_LAYOUT_MASTER.json'))['global_lowland_terrain']; s.assertTrue(all(t['ordinary_ground_y_min'] <= y <= t['ordinary_ground_y_max'] for y in (x.HGROUND, x.GGROUND, *x.FGROUND)))
    def test_canonical_network_is_untouched(s): q = json.dumps(w.INFRA); s.assertFalse([k for k in ('XP', 'XH1', 'diversion', 'retention') if f'"{k}' in q]); c = next(k for k in w.INFRA['waterways'] if k['id'] == 'qing:water/east_river_corridor'); s.assertEqual((c['channel_width'], c['bed_y'], c['water_surface_y']), (31, 56, 62))
class Formulas(unittest.TestCase):
    def test_weir(s): free = float(x.weir(np.array([64.2]), np.array([60.]), 100., 63.2)[0]); s.assertAlmostEqual(free, 170, delta=1); half = float(x.weir(np.array([64.2]), np.array([64.]), 100., 63.2)[0]); s.assertTrue(0 < half < free); s.assertAlmostEqual(float(x.weir(np.array([64.]), np.array([64.2]), 100., 63.2)[0]), -half, delta=1e-6); s.assertEqual(float(x.weir(np.array([63.]), np.array([60.]), 100., 63.2)[0]), 0)
    def test_volume_above_250(s): t = np.arange(0, 240, .05); q = e.wave(peak=2200.); v = sum(max(0, q(a)-250) for a in t)*180/1e6; s.assertAlmostEqual(v, 175.7, delta=.2); s.assertIn('175,7 juta m³ selama 65 jam', REP)
class Runs(unittest.TestCase):
    def test_chosen_concept_and_closed_balance(s): d = x.storm('D', tail=48); s.assertLess(abs(d['error']), 1e-9); a = tb.facts(d); s.assertLess(a['moat'], 62.7); s.assertLess(a['river'], 63.4); s.assertLess(d['outer']['into_peak'], 250); s.assertAlmostEqual(d['outer']['into_peak'], float(T['D01']['peak_into_map_m3s']), delta=1)
    def test_total_failure_is_not_safe(s): d = x.storm('D', tail=48, closed=x.UP); s.assertLess(abs(d['error']), 1e-9); s.assertGreater(d['outer']['into_peak'], 2100); s.assertGreater(tb.facts(d)['spill'], 24); s.assertEqual(tb.verdict(d), 'MELUAP')
    def test_module_leaves_the_network_as_it_was(s): a = g.AREA.copy(); lv = dict(g.SYS['C'][1]); x.storm('C', tail=1); s.assertTrue((a == g.AREA).all()); s.assertEqual(lv, g.SYS['C'][1])
class Record(unittest.TestCase):
    def test_every_run_is_there_and_balances(s):
        s.assertEqual(set(T), {q[0] for q in x.S}); s.assertEqual(len(T), 66); s.assertTrue(all(float(q['balance_error']) < 1e-10 for q in T.values()))
        for i, q in B.items(): v = {k[:-4]: float(m) for k, m in q.items() if k.endswith('_Mm3')}; inn = sum(v[k] for k in ('banjir_alami', 'hujan_di_tanah', 'hujan_di_air', 'pasokan')); out = sum(m for k, m in v.items() if k not in ('banjir_alami', 'hujan_di_tanah', 'hujan_di_air', 'pasokan', 'masuk_peta', 'lewat_tepi_timur_sungai', 'di_atas_250')); s.assertAlmostEqual(inn, out, delta=.01, msg=i)
    def test_ten_required_cases_for_every_concept(s): s.assertEqual([len([1 for i in range(1, 11) if OK(f'{a}{i:02d}')]) for a in 'ABCD'], [4, 4, 6, 8]); s.assertFalse([a for a in 'ABCD' if OK(a+'04') or OK(a+'07')])
    def test_open_failures_stay_failures(s): s.assertFalse([k for k in ('D04', 'D07', 'D12', 'D14', 'D23', 'D24', 'D25', 'E01', 'E02') if OK(k)]); s.assertIn('tidak boleh dibaca sebagai aman', REP); s.assertIn('belum ada solusi yang terbukti memadai', REP); s.assertGreater(float(B['D04']['lewat_tepi_timur_sungai_Mm3']), 150)
    def test_grid_and_step(s): s.assertTrue(all(abs(float(T[k]['moat_max'])-float(T['D01']['moat_max'])) <= .01 and abs(float(T[k]['retention_west_max'])-float(T['D01']['retention_west_max'])) <= .01 for k in ('Z01', 'Z02'))); s.assertLess(abs(float(T['Z03']['moat_max'])-float(T['D04']['moat_max'])), .1); s.assertIn(n(T['Z03']['moat_max']), REP)
    def test_second_calculation(s):
        for k, q in rd(H/'SECOND_SOLVER.csv').items():
            for a, b in (('P', 'weir_pool_max'), ('F1', 'plain_north_max'), ('G', 'lake_max'), *((('H1', 'retention_west_max'), ('H2', 'retention_east_max')) if k[0] in 'CD' else ()), *((('K1', 'canal_max'),) if k[0] == 'B' else ())): s.assertLessEqual(abs(float(q[a])-float(T[k][b])), .045, (k, a))
            s.assertTrue(1 < float(q['into'])/float(T[k]['peak_into_map_m3s']) < 1.065, k)
        s.assertLess(abs(ss.solve('D', hours=30)['P']-float(T['D01']['weir_pool_max'])), .03)
class Text(unittest.TestCase):
    def test_numbers_in_the_report(s):
        for k in [f'D{i:02d}' for i in range(1, 26) if i != 22]: s.assertIn(n(T[k]['moat_max']), REP, k)
        for k in [f'D{i:02d}' for i in range(1, 25) if i not in (21, 22)]: s.assertIn(n(T[k]['river_max_in_map']), REP, k)
        for q in csv.DictReader(text(H/'ALTERNATIVES.csv').splitlines()): [s.assertIn(n(q[k], 1), REP, k) for k in ('diverted_Mm3', 'left_by_river_Mm3') if q['alternative'] in 'CD' or k == 'diverted_Mm3']; s.assertIn(n(q['outer_level_max']), REP)
    def test_assumptions_are_named(s): [s.assertIn(q, REP) for q in ('**Tidak ada dalam data proyek.**', 'Tidak satu pun berasal dari sumber sejarah', 'Belum ada survei', 'Di dunia Bedrock wilayah itu tidak ada')]
    def test_decision_stays_open(s): s.assertIn('Status: **Proposed**', A7); s.assertIn('REQUIRES REVISION', A7); s.assertEqual(A7.count('| **BLOCKER** |'), 4); s.assertIn('EXTREME-FLOOD-DIVERSION-REPORT.md', A7); s.assertIn('156,8', A7); s.assertNotIn('Status: **Accepted', A7)
if __name__ == '__main__': unittest.main()
