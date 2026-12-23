#!/usr/bin/env python3
"""Checks for the ADR-007 final review (PROPOSED). Storms run on the coarse 100-block grid; writes nothing."""
import csv, unittest
from pathlib import Path
import numpy as np
import critical as c, routes, outlet_river as o
v, g, w, x = c.v, c.g, c.w, c.x; H = Path(__file__).resolve().parent; HY = H.parent; rd = lambda p: list(csv.DictReader(Path(p).read_text(encoding='utf-8-sig').splitlines())); text = lambda p: Path(p).read_text(encoding='utf-8-sig'); n = lambda q: f'{float(q):.2f}'.replace('.', ',')
ALL = {r['id']: r for r in rd(H/'ALL_REVIEW_SCENARIOS.csv')}; REP = text(H/'ADR-007-DECISION-READINESS-REPORT.md'); A7, A8 = (text(w.ROOT/'docs'/'decisions'/f) for f in ('ADR-007-CAPITAL-HYDROLOGY.md', 'ADR-008-JINGSHAN-AND-NORTH-AXIS.md')); peak = lambda d: max(d['top']['MW'], d['top']['ME']); K = dict(mm=200, river=64., dx=100)
class Storms(unittest.TestCase):
    def test_the_review_reproduces_the_recorded_design(s): a, b = c.storm(**K)['top'], v.case(**K)['top']; s.assertTrue(all(abs(a[k]-b[k]) < .011 for k in b)); s.assertEqual((a['MW'], a['ME']), (b['MW'], b['ME']))
    def test_gate_x2_is_a_single_point_of_failure(s): d = c.storm(**K, off=('X2',)); s.assertGreater(peak(d), 63.4); s.assertLess(max(d['top']['T1'], d['top']['T2']), 62.6); s.assertLess(abs(d['error']), 1e-6)
    def test_an_open_joint_without_sills_keeps_the_design_level(s): s.assertLessEqual(peak(c.storm(**K, off=c.SILLS, design=dict(x2=42))), 62.75)
    def test_one_hanging_flap_breaks_the_limit(s): d = c.storm(**K, stuck={'O1': (x.BAY1, x.NEVER)}); s.assertGreater(peak(d), 63); s.assertLess(d['out']['O1'], 0)
    def test_backup_gate_counts_when_the_whole_gate_hangs(s): a, b = (c.storm(**K, stuck={'W17': (1., t)}) for t in (2., x.NEVER)); s.assertLess(peak(a), peak(b)-.3); s.assertGreater(a['out']['W17'], b['out']['W17']+5); s.assertAlmostEqual(peak(a), 63.55, delta=.05)
    def test_the_river_answers_to_the_city_and_balances(s): d = c.storm(200, flow=150, dx=100); s.assertLess(abs(d['error']), 1e-6); s.assertTrue(62.5 < d['river_model']['highest'] < 64)
class Parts(unittest.TestCase):
    def test_open_joint_hardly_moves_normal_flow(s): m = g.Net('C', shut=tuple(k for k in v.DRY+('X3',) if k != 'X2')); h = m.steady(); q = m.flow(h, m.river); s.assertLess(abs(q[g.EID.index('X2')]), .05); s.assertFalse([k for i, k in enumerate(g.EID) if k not in v.DRY+('X3',) and q[i] < 1e-4])
    def test_river_capacity_by_two_methods(s): q = np.zeros(c.NS); q[-1] = 306; y, sp = c.profile(q); s.assertAlmostEqual(y[-1], 64, delta=.06); s.assertAlmostEqual(o.full(), 306, delta=4)
    def test_routes(s): r = {a[0][:3]+('x' if 'ditolak' in a[0] else ''): dict(zip(routes.HEAD, a)) for a in routes.check()}; s.assertEqual(r['W24x']['overlaps'], 'kolam B1'); s.assertEqual((r['W24']['overlaps'], r['W27']['overlaps']), ('tidak ada', 'tidak ada')); s.assertIn('Andingmen', r['W28']['overlaps']); s.assertEqual(sum(r[k]['digging_blocks'] for k in ('W24', 'W27', 'W28')), 391734); s.assertIn('391.734', REP); s.assertIn('391.734', A7)
class Record(unittest.TestCase):
    def test_every_run_is_there_and_balances(s): s.assertEqual(len(ALL), 129); s.assertTrue(all(float(r['balance_error']) < 1e-6 for r in ALL.values()))
    def test_overflowing_river_is_never_a_pass(s): s.assertTrue(all(r['limit_63_kept'].startswith('TIDAK SAH') for r in ALL.values() if r['river_spill_Mm3'] and float(r['river_spill_Mm3']) > .005)); s.assertTrue(ALL['R09']['limit_63_kept'].startswith('TIDAK SAH'))
    def test_failures_stay_failures(s): s.assertTrue(all(ALL[k]['limit_63_kept'] == 'TIDAK' for k in ('M09', 'M14', 'M17', 'M18', 'M20', 'M21', 'F01', 'F05', 'F21', 'F23', 'F30', 'G01', 'G02', 'G03', 'V04', 'V07', 'V09', 'V10')))
    def test_independent_solver_agrees(s): I = {r['id']: r for r in rd(H/'INDEPENDENT_CHECK.csv')}; s.assertTrue(all(abs(float(I[k]['moat_max'])-float(ALL[k]['moat_max'])) <= .03 for k in ('M02', 'M09', 'M19', 'M21'))); s.assertIn(n(I['M21']['moat_max']), REP)
    def test_reserve_table_carries_the_correction(s): r = {q['id']: q for q in rd(HY/'SYSTEM_C_RESERVE'/'RESERVE_SCENARIOS.csv')}; s.assertTrue(all(float(r[k]['moat_after']) == float(ALL[k]['moat_max']) for k in r)); s.assertEqual(float(rd(H/'M21_CORRECTION.csv')[0]['moat_max']), 64.)
    def test_report_numbers(s):
        for k in ('M02', 'M08', 'M09', 'M10', 'M11', 'M13', 'M14', 'M19', 'M21', 'M27', 'F01', 'F03', 'F05', 'F08', 'F20', 'F21', 'F22', 'F24', 'F26', 'F28', 'F29', 'F30', 'F31', 'G01', 'G02', 'G03', 'G06', 'G07', 'G09', 'G14', 'G15', 'G17', 'G18', 'G21', 'G22', 'G25', 'G27', 'R02', 'R03', 'R04', 'R05', 'R06', 'V01', 'V04', 'V05', 'V09', 'V10', 'V12', 'B2C', 'B2D', 'B3C', 'B3D'): s.assertIn(n(ALL[k]['moat_max']), REP, k)
        for k in ('F01', 'F21', 'F30', 'M09', 'M14', 'M20'): s.assertIn(n(ALL[k]['moat_max']), A7, k)
    def test_jingshan(s): r = {q['id']: q for q in rd(H/'JINGSHAN_OUTLET.csv')}; s.assertTrue(all(float(q['foot_channel_max']) < 64 and float(q['spill_over_bank_m3']) == 0 for k, q in r.items())); s.assertGreater(float(r['M09']['hours_moat_above_outlet']), 0); D = text(HY/'JINGSHAN-DRAINAGE-PLAN.md'); s.assertNotIn('Keluaran tertutup hanya bila pengaman gagal', D); [s.assertIn(n(ALL[k]['moat_max']), t) for t in (D, A8, text(w.S3/'14_NORTH_AXIS'/'JINGSHAN-WALL-REVISION.md')) for k in ('M09', 'M14', 'F01', 'F30')]; s.assertTrue(all(q['targets'] == 'memenuhi' for q in rd(H/'JINGSHAN_WALL_STATES.csv')))
    def test_design_storm_is_the_same_everywhere(s): t = text(HY/'OPEN-CONFLICTS-AND-RISKS.md'); s.assertIn('**200 mm dalam 24 jam**', t); s.assertIn('Badai rancangan: hujan 200 mm dalam 24 jam', A7); s.assertIn('**200 mm dalam 24 jam yang berlaku.**', REP)
    def test_status(s): s.assertIn('Status: **Proposed**', A7); s.assertIn('REQUIRES REVISION', A7); s.assertIn('## Hasil: REQUIRES REVISION', REP); s.assertIn('Status: **Proposed**', A8); s.assertNotIn('Status: **Accepted', A7); s.assertNotIn('W24', text(w.ROOT/'INFRASTRUCTURE_NETWORK_MASTER.json'))
if __name__ == '__main__': unittest.main()
