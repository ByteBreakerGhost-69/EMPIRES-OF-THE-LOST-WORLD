#!/usr/bin/env python3
"""Checks for the southern receiver proposal. Storms run on the coarse 100-block grid; writes nothing."""
import csv, json, unittest
from pathlib import Path
import receiver as r, receiver_tables as tb, second_receiver as sr
x, z, g = r.x, tb.z, r.g; H = Path(__file__).resolve().parent; ROOT = x.w.ROOT; text = lambda p: Path(p).read_text(encoding='utf-8-sig'); rd = lambda f: list(csv.DictReader(text(H/f).splitlines())); n = lambda v, d=2: z.num(float(v), d)
T = {q['id']: q for q in rd('RECEIVER_SCENARIOS.csv')}; B = {q['id']: q for q in rd('RECEIVER_BALANCE.csv')}; ALT = {q['alternative']: q for q in rd('RECEIVER_ALTERNATIVES.csv')}; REP, A7 = text(H/'SOUTHERN-RECEIVER-PROPOSAL.md'), text(ROOT/'docs'/'decisions'/'ADR-007-CAPITAL-HYDROLOGY.md'); OK = lambda i: T[i]['verdict_whole_system'] == 'TERPENUHI'
BOXES = [(a, b) for a, A in r.ALT.items() for b in (A['s1'], A['s2'], A.get('canal')) if b]
class Place(unittest.TestCase):
    def test_inside_the_java_world(s): j = json.loads(text(ROOT/'WORLD_LAYOUT_MASTER.json'))['regions']['qing_empire']['java_envelope']; s.assertEqual([j[k] for k in ('x_min', 'x_max', 'z_min', 'z_max')], [19000, 29000, -15000, 15000]); s.assertTrue(all(j['x_min'] <= b[0]+21500 < b[1]+21500 <= j['x_max'] and j['z_min'] <= b[2]-5000 < b[3]-5000 <= j['z_max'] for _, b in BOXES))
    def test_only_on_land_outside_the_reservation(s): s.assertTrue(all(abs(q[2]-q[3]) < 1e-9 and q[4] == q[5] == 0 for q in tb.overlap())); s.assertAlmostEqual(z.reserved(), 120.995); s.assertEqual([float(q['developable_left_km2']) for q in rd('RECEIVER_LAND.csv')], [q[7] for q in tb.overlap()])
    def test_parts_do_not_overlap(s): s.assertFalse([a for i, (a, p) in enumerate(BOXES) for b, q in BOXES[i+1:] if a == b and p[0] < q[1] and q[0] < p[1] and p[2] < q[3] and q[2] < p[3]])
    def test_ground_is_allowed(s): s.assertTrue(all(60 <= A[k] <= 68 for A in r.ALT.values() for k in ('y1', 'y2')))
class Runs(unittest.TestCase):
    def test_recommended_design_closes_the_balance(s): d = r.storm('T', tail=24); s.assertLess(abs(d['error']), 1e-7); a = tb.facts(d); s.assertLess(a['moat'], 62.7); s.assertLess(a['basin'], 62.3); s.assertEqual(d['receiver']['vol']['SO'] > 0, True)
    def test_shut_edge_lets_nothing_out(s): d = r.storm('T', tail=12, shut=('SO',)); s.assertEqual(d['balance_Mm3']['keluar_tepi_selatan'], 0); s.assertLess(abs(d['error']), 1e-7)
    def test_network_is_left_as_it_was(s): a = g.AREA.copy(); lv = dict(g.SYS['C'][1]); net = g.Net; r.storm('W', hours=6, tail=1); s.assertTrue((a == g.AREA).all()); s.assertEqual(lv, g.SYS['C'][1]); s.assertIs(net, g.Net)
class Record(unittest.TestCase):
    def test_every_run_is_there_and_balances(s):
        s.assertEqual(set(T), {q[0] for q in r.S}); s.assertEqual(len(T), 66); s.assertTrue(all(float(q['balance_error']) <= 1e-7 for q in T.values())); IN = ('banjir_alami', 'hujan_di_tanah', 'hujan_di_air', 'pasokan'); NOT = IN+('masuk_peta', 'lewat_tepi_timur_sungai', 'di_atas_250', 'datang_lewat_sungai', 'datang_dari_telaga_D', 'masuk_penerima', 'hujan_di_penerima')
        for i, q in B.items(): v = {k[:-4]: float(m) for k, m in q.items() if k.endswith('_Mm3')}; s.assertAlmostEqual(sum(v[k] for k in IN), sum(m for k, m in v.items() if k not in NOT), delta=.012, msg=i)
    def test_receiver_holds_in_all_required_cases(s): s.assertTrue(all(T[a+m]['receiver_kept'] == 'ya' for a in 'PWT' for m, _, _ in r.cases(a))); s.assertEqual([int(ALT[a]['cases_whole_system_kept']) for a in 'PWT'], [12, 12, 12])
    def test_open_failures_stay_failures(s): s.assertFalse([k for k in ('T10', 'T11', 'T12', 'T19', 'W10', 'N04') if OK(k)]); s.assertEqual(T['T19']['receiver_kept'], 'TIDAK'); s.assertIn('tidak cukup', REP); s.assertIn('**64,40**', REP); s.assertEqual(T['N04']['moat_max'], '64.4')
    def test_shut_edge_is_stored_inside(s): q = T['T08']; s.assertEqual(float(q['left_at_edge_Mm3']), 0); s.assertAlmostEqual(float(q['stored_Mm3']), float(q['taken_in_Mm3'])+float(q['rain_on_receiver_Mm3']), delta=.2); s.assertLess(float(q['stored_Mm3']), float(ALT['T']['volume_to_63_Mm3']))
    def test_concept_d_keeps_its_eight_cases(s): e = rd('EFFECT_ON_CONCEPT_D.csv'); s.assertEqual(sum(q['verdict_with_receiver'] == 'TERPENUHI' for q in e if q['case_of_D'] <= 'D10'), 8); s.assertTrue(all((q['verdict_before'] == 'TERPENUHI') == (q['verdict_with_receiver'] == 'TERPENUHI') for q in e)); s.assertLessEqual(max(float(q['moat_with_receiver'])-float(q['moat_edge_at_62']) for q in e if q['verdict_before'] == 'TERPENUHI'), .031)
    def test_grid_and_step(s): s.assertTrue(all(T[k][c] == T['T01'][c] for k in ('Z01', 'Z02') for c in ('moat_max', 'basin1_max', 'basin2_max')))
    def test_second_calculation(s):
        for q in rd('SECOND_RECEIVER.csv'): s.assertLessEqual(abs(float(q['basin1_max'])-float(q['main_basin1'])), .011, q['id']); s.assertLess(abs(float(q['in_Mm3'])/float(q['main_in'])-1), .02, q['id']); s.assertLess(abs(float(q['in_peak_m3s'])/float(q['main_in_peak'])-1), .015, q['id'])
        s.assertAlmostEqual(sr.weir(64.2, 60., 100., 63.2), 170, delta=1); s.assertAlmostEqual(sr.weir(60., 64.2, 100., 63.2), -170, delta=1)
    def test_water_below_the_outlet_never_leaves_by_gravity(s): s.assertTrue(all(q['days_until_empty'] == 'tidak pernah' for q in rd('EMPTYING.csv') if q['loss_mm_per_day'] == '0'))
class Text(unittest.TestCase):
    def test_numbers(s):
        for a in 'PWT': [s.assertIn(n(ALT[a][k], 1), REP, (a, k)) for k in ('area_km2', 'volume_to_63_Mm3', 'volume_to_64_Mm3', 'stored_168h_Mm3', 'stored_168h_outlet_shut_Mm3', 'developable_left_km2')]; s.assertIn(n(ALT[a]['level_max_15_days']), REP)
        for m in [f'{i:02d}' for i in range(1, 16)]+['19', '20']: s.assertIn(n(max(float(v or 0) for v in (T['T'+m]['basin1_max'], T['T'+m]['basin2_max']))), REP, m); s.assertIn(n(T['T'+m]['moat_max']), REP, m); s.assertIn(n(T['T'+m]['river_max_in_map']), REP, m)
    def test_normal_flow_needs_an_exit(s): s.assertAlmostEqual(15*86400/1e6, 1.296); s.assertAlmostEqual(15*86400/.01/1e6, 129.6); s.assertGreater(129.6, z.total()['D']); s.assertIn('**tidak bisa menjadi tujuan akhir** sungai', REP)
    def test_status(s): [s.assertIn(k, REP) for k in ('proposal terpisah, PROPOSED', 'PROPOSED / REQUIRES REVISION', 'Usulan baru, belum dicadangkan', 'Tidak berlaku di Bedrock', 'tidak diperlukan dan tidak diusulkan')]; s.assertIn('Status: **Proposed**', A7); s.assertIn('REQUIRES REVISION', A7); s.assertEqual(A7.count('| **BLOCKER** |'), 4); s.assertIn('SOUTHERN-RECEIVER-PROPOSAL.md', A7)
if __name__ == '__main__': unittest.main()
