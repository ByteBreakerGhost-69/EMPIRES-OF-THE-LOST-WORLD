#!/usr/bin/env python3
"""Checks for the comparison of Systems C and D (PROPOSED). Short storms on a coarse grid; writes nothing."""
import csv, unittest
from pathlib import Path
import scenarios as sc, impacts as im, tables as tb, gravity_network as g, flood_ground as f
H = Path(__file__).resolve().parent; rd = lambda n: list(csv.DictReader((H/n).read_text(encoding='utf-8-sig').splitlines()))
class Same(unittest.TestCase):
    def test_both_systems_get_identical_inputs(s):
        J = {j[0]: j[3] for j in sc.JOBS}; s.assertTrue(all(J[c+'C'] == J[c+'D'] for c, *_ in sc.S+sc.CHECK))
    def test_requested_cases_are_all_there(s): t = ' '.join(l for _, l, _ in sc.S); s.assertTrue(all(x in t for x in ('100 mm', '200 mm', 'pintu terbuka', 'semua pintu tertutup', 'Y 62', 'Y 63', 'Y 64', 'tersumbat', 'gagal', 'Terburuk')))
class Flow(unittest.TestCase):
    def test_d_flows_when_the_river_is_at_61(s): s.assertTrue(all(r[4] in ('sesuai', 'cadangan banjir') for r in tb.flows('D', 61.)))
    def test_d_collapses_to_62_when_downstream_stays_at_62(s): n = g.Net('D', 62.); h = n.steady(); s.assertTrue(all(abs(h[g.IX[k]]-62) < .02 for k in ('MW', 'ME', 'J2', 'J4', 'G1', 'J6', 'B1')))
    def test_normal_discharge_is_the_same(s): a, b = tb.flows('C', 62.), tb.flows('D', 61.); s.assertTrue(all(abs(x[3]-y[3]) < 1e-3 for x, y in zip(a, b)))
    def test_every_steady_state_converges(s):
        for k, r in (('C', 62.), ('C', 62.5), ('D', 61.), ('D', 61.5), ('D', 62.)): n = g.Net(k, r); n.steady(); s.assertLess(n.res, 1e-5)
class Storm(unittest.TestCase):
    @classmethod
    def setUpClass(c): k = dict(mm=100, hours=6, dx=100, tail=4, spill=True); c.r = {(s, m): f.run(s, **k, **e) for s in 'CD' for m, e in (('shut', dict(shut=True)), ('choke', dict(river=62., choke=.25)), ('stuck', dict(river=64., stuck=('W17',))), ('drain', dict(shut=True, prelower=.5, feed=0.)))}
    def test_water_is_conserved(s): s.assertTrue(all(abs(r['error']) < 1e-4 and r['worst'] < 1e-4 for r in s.r.values()))
    def test_blocked_mouth_passes_less(s): a = f.run('C', 100, 6, dx=100, tail=4, spill=True, river=62.); s.assertLess(s.r['C', 'choke']['qmax']['W17'], a['qmax']['W17'])
    def test_only_the_stuck_gate_lets_the_river_in(s): o = s.r['C', 'stuck']['out']; s.assertLess(o['W17'], 0); s.assertTrue(all(o[k] >= 0 for k in ('W21', 'D05', 'I1b', 'I03')))
    def test_the_city_is_never_let_down_below_the_river(s):
        for k, r in (('C', 62.), ('D', 61.)): s.assertTrue(all(v >= r+.019 for v in s.r[k, 'drain']['start'].values()))
class Records(unittest.TestCase):
    def test_all_runs_are_balanced_and_converged(s): r = rd('ALL_SCENARIOS.csv'); s.assertEqual(len(r), len(sc.JOBS)); s.assertTrue(all(float(x['balance_error_share']) < 1e-6 and float(x['worst_step_error_m3s']) < 1e-4 for x in r))
    def test_grid_and_time_step_do_not_change_the_order(s): r = {x['id']: float(x['palace_moat']) for x in rd('ALL_SCENARIOS.csv')}; s.assertLess(abs(r['Q2C']-r['07C']), .03); s.assertLess(abs(r['Q2D']-r['07D']), .03); s.assertLess(abs(r['Q4C']-r['Q2C']), .03); s.assertLess(abs(r['Q4D']-r['Q2D']), .03); s.assertTrue(all(r[q+'D'] < r[q+'C'] for q in ('Q1', 'Q2', 'Q3')))
    def test_d_breaks_the_validator_rule_on_existing_records(s): rule, c = im.canon(); s.assertTrue(rule); s.assertEqual([x[6] for x in c[:4]], ['lulus', 'lulus', 'GAGAL', 'GAGAL'])
    def test_canonical_levels_are_untouched(s): s.assertEqual({x['id']: x['water_surface_y'] for x in im.w.INFRA['waterways'] if x['id'].startswith('qing')}, {'qing:water/east_river_corridor': 62, 'qing:canal/east_garden_loop': 62})
    def test_bridges_still_fail(s): s.assertTrue(all(x[7] < 5 and x[8] < 5 for x in im.bridges()))
if __name__ == '__main__': unittest.main()
