#!/usr/bin/env python3
"""Checks for System C revision 1 (PROPOSED). Storms run on the coarse 100-block grid; writes nothing."""
import csv, unittest
from pathlib import Path
import revision as r, emptying as em, bridge as br
g, w, v = r.g, r.w, r.v; H = Path(__file__).resolve().parent; HY = H.parent; rd = lambda p: list(csv.DictReader(Path(p).read_text(encoding='utf-8-sig').splitlines())); text = lambda p: Path(p).read_text(encoding='utf-8-sig'); n = lambda q: f'{float(q):.2f}'.replace('.', ','); peak = lambda d: max(d['top']['MW'], d['top']['ME']); K = dict(mm=200, river=64., dx=100)
T = {x['id']: x for x in rd(H/'REVISION_SCENARIOS.csv')}; REP = text(H/'REVISION-REPORT.md'); A7 = text(w.ROOT/'docs'/'decisions'/'ADR-007-CAPITAL-HYDROLOGY.md'); MARK = 'MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW'
class Storms(unittest.TestCase):
    @classmethod
    def setUpClass(c): c.a = r.storm(**K)
    def test_design_storm(s): s.assertLessEqual(peak(s.a), 62.70); s.assertLess(abs(s.a['error']), 1e-6); s.assertLess(s.a['flows']['X2']['back'], .1); s.assertLess(s.a['from_river_Mm3'], 1e-6)
    def test_joint_mostly_blocked_still_holds_and_fully_blocked_does_not(s): s.assertLess(peak(r.storm(**K, design=dict(x2=10))), 63); s.assertGreater(peak(r.storm(**K, joint=False)), 63.4)
    def test_northern_arm_is_reported_as_a_risk(s): s.assertGreater(peak(r.storm(**K, off=('W19b',))), 63); s.assertIn('63,13', REP); s.assertIn('63,13', A7)
    def test_river_water_can_come_back_through_the_joint(s): d = r.storm(**K, stuck={'W21': (.2, 2.)}); s.assertGreater(d['flows']['X2']['back'], 50); s.assertLess(peak(d), 63); s.assertLessEqual(d['flows']['X2']['back_hours'], 2.2); s.assertGreater(peak(r.storm(**K, stuck={'W21': (.2, r.NEVER)})), 63.9)
    def test_price_of_leaving_out_the_sills(s): k = dict(mm=200, shut=True, wet=62., dx=100); s.assertGreater(peak(r.storm(**k)), 63); s.assertLess(peak(r.storm(**k, sills=True)), 63); s.assertLess(peak(r.storm(200, river=62., wet=62., dx=100, choke=.2, off=('W17', 'D05', 'I1b', 'I03'))), 63); [s.assertIn('63,32', t) for t in (REP, A7)]
class Flow(unittest.TestCase):
    def test_normal_flow_keeps_its_direction(s): N = rd(H/'NORMAL_LINKS.csv'); s.assertEqual([x['link'] for x in N if float(x['after_l_s']) < 0], ['X2']); s.assertLess(abs(float(next(x for x in N if x['link'] == 'X2')['after_l_s'])), 30); s.assertLessEqual(max(abs(float(x['before'])-float(x['after'])) for x in rd(H/'NORMAL_LEVELS.csv')), .0025)
    def test_meadows_really_empty_into_the_river(s):
        e = em.empty(62.64, 62.34, 62.34, 0); s.assertEqual(e['lost_m3'], 0); s.assertTrue(all(q <= 62.03 for q in e['end'].values())); s.assertGreater(e['volume_Mm3']['W28'], .2); s.assertGreater(e['volume_Mm3']['W27'], e['volume_Mm3']['W28'])
    def test_west_meadow_needs_w28(s): s.assertEqual(em.empty(62.64, 62.34, 62.34, 0, w28=False)['end']['T3'], 62.34)
    def test_a_strong_river_stops_w27_but_not_w24(s): e = em.empty(62.64, 62.34, 62.34, 150); s.assertEqual(e['volume_Mm3']['W27'], 0); s.assertGreater(e['volume_Mm3']['W24'], .4); s.assertAlmostEqual(em.limit(62.34), 99, delta=3); [s.assertIn('99 m³/detik', t) for t in (REP, A7)]
    def test_sill_limits_the_drains(s): s.assertAlmostEqual(em.carries('W24', 62.65, 62.)['flow'], 17.9, delta=.3); s.assertAlmostEqual(em.carries('W27', 62.34, 62.)['flow'], 6.5, delta=.2)
class Ground(unittest.TestCase):
    def test_routes(s): G = {x[0]: x for x in em.geometry()}; s.assertEqual((G['W24'][11], G['W27'][11], G['W28'][11]), ('tidak ada', 'tidak ada', 'koridor Andingmen, perkiraan')); s.assertTrue(all(x[12] == 'tidak ada' for x in G.values())); s.assertEqual(sum(x[10] for x in G.values()), 368334); [s.assertIn('368.334', t) for t in (REP, A7)]
    def test_bridge(s):
        for wd in br.ROADS.values():
            a, b, *_ = br.positions(wd)
            for x in (a, br.GATE, b): q = br.routes(x, wd); s.assertTrue(q['utara_selatan_lebar_penuh'] and q['utara_selatan_npc'] and q['jalur_rawat_utara'] and q['jalur_rawat_selatan']); s.assertFalse(q['tanpa_jembatan'])
        s.assertLess(float(rd(H/'ANDINGMEN_BRIDGE.csv')[0]['air_under_deck_second_storm']), 0); s.assertIn('terendam sebagian', REP)
class Record(unittest.TestCase):
    def test_every_run_balances(s): s.assertEqual(set(T), {q[0] for q in r.S}); s.assertEqual(len(T), 49); s.assertTrue(all(float(x['balance_error']) < 1e-6 for x in T.values()))
    def test_open_failures_stay_failures(s): s.assertTrue(all(T[k]['limit_63_kept'] == 'TIDAK' for k in ('N06', 'N07', 'N16', 'N21', 'N22', 'N27', 'N41', 'N42', 'N44', 'N46', 'N52')))
    def test_second_solver(s): s.assertTrue(all(round(abs(float(x['moat_max'])-float(T[x['id']]['moat_after'])), 2) <= .03 for x in rd(H/'SECOND_SOLVER.csv')))
    def test_numbers_in_report_and_adr(s): [s.assertIn(n(T[k]['moat_after']), REP, k) for k in ('N01', 'N02', 'N05', 'N06', 'N07', 'N16', 'N17', 'N18', 'N20', 'N21', 'N22', 'N23', 'N27', 'N33', 'N34', 'N35', 'N43', 'N44', 'N49', 'N52', 'N53')]; [s.assertIn(n(T[k]['moat_after']), A7, k) for k in ('N01', 'N02', 'N04', 'N06', 'N07', 'N15', 'N16', 'N17', 'N18', 'N20', 'N22', 'N24', 'N27', 'N44')]
    def test_status(s): s.assertIn('Status: **Proposed**', A7); s.assertIn('REQUIRES REVISION', A7); s.assertEqual(A7.count(MARK), 3); s.assertEqual(A7.count('| **BLOCKER** |'), 4); s.assertIn('ADR-007 belum selesai', A7); s.assertIn(MARK, text(HY/'OPEN-CONFLICTS-AND-RISKS.md')); I = text(w.ROOT/'INFRASTRUCTURE_NETWORK_MASTER.json'); s.assertFalse([k for k in ('W24', 'W27', 'W28') if k in I]); s.assertTrue(all((HY/f).exists() for f in ('SYSTEM_C_RESERVE/RESERVE_SCENARIOS.csv', 'SYSTEM_C_FINAL_REVIEW/ALL_REVIEW_SCENARIOS.csv')))
if __name__ == '__main__': unittest.main()
