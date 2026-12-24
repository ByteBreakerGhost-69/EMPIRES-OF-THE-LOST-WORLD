#!/usr/bin/env python3
"""Checks for the ADR-007 reconciliation (PROPOSED). Damage tests prove that a broken network is caught. Writes nothing."""
import math, unittest
import numpy as np
import water_network as w, gravity_network as g, flood_ground as f, jingshan_hydrology as j, wall_reaudit as wa, reconciliation as rc
class Damage:
    def __init__(s, k, **kw): s.k, s.kw = k, kw
    def __enter__(s): s.old = w.CH[s.k]; w.CH[s.k] = {**s.old, **s.kw}
    def __exit__(s, *a): w.CH[s.k] = s.old
bad = lambda: [r[0] for r in w.conflicts() if r[2] or r[3] or r[4]]
class Geometry(unittest.TestCase):
    def test_no_overlap(s): s.assertEqual(bad(), []); s.assertEqual([r for r in w.basin_checks() if r[2] or r[3]], [])
    def test_channel_through_a_building_is_caught(s):
        with Damage('W14', line=[(1910, 4450), (3105, 4450)]): s.assertIn('W14', bad())
    def test_channel_through_the_moat_is_caught(s):
        with Damage('W16', line=[(1700, 3000), (3200, 3000)]): s.assertIn('W16', bad())
    def test_nodes_are_connected(s): _, fed, dr = w.graph(); s.assertEqual((fed, dr), ([], []))
    def test_cut_outfall_is_caught(s):
        with Damage('D05', to='NOWHERE'): s.assertIn('B1', w.graph()[2])
    def test_cut_supply_is_caught(s):
        with Damage('W06', **{'from': 'NOWHERE'}): s.assertIn('L1', w.graph()[1])
    def test_no_unplanned_crossing(s): s.assertEqual(w.crossings()[2], [])
    def test_spillway_is_clear_of_buildings(s): st = w.strips(g.SPILL); s.assertEqual([m for m, q in w.fixed().items() if min(w.gap(b, q) for b in st) == 0], [])
    def test_shared_joints_meet(s):
        at = {}
        for k, c in w.CH.items():
            for node, p in ((c['from'], c['line'][0]), (c['to'], c['line'][-1])):
                if node.startswith('J'): at.setdefault(node, set()).add(p)
        s.assertEqual({n: p for n, p in at.items() if len(p) > 1}, {})
    def test_moat_cut_at_wumen_still_drains_on_both_sides(s):
        n = w.n; hole = n.g.raster(n.J, n.W+40, n.L+40); wet = {(x, z) for z in range(min(n.MOAT)//8*8, max(n.MOAT), 8) if z in n.MOAT for x in range(1600, 3200, 8) if n.MOAT[z][0] <= x < n.MOAT[z][1] and not (z in hole and hole[z][0] <= x < hole[z][1]) and not (2248 <= x < 2570 and z > 3700)}; near = lambda p: min(wet, key=lambda q: math.dist(p, q)); start = near(w.CH['W09']['line'][-1]); seen, q = {start}, [start]
        while q:
            x, z = q.pop()
            for p in ((x+8, z), (x-8, z), (x, z+8), (x, z-8)):
                if p in wet and p not in seen: seen.add(p); q.append(p)
        s.assertTrue(all(near(w.CH[k]['line'][0]) in seen for k in ('W11', 'W12')))
class Gravity(unittest.TestCase):
    def test_flow_is_solved_and_balanced(s):
        for k in g.SYS: n, h, rows, i, o, l = g.proof(k); s.assertLess(abs(i-o-l), 1e-4, k); s.assertLess(n.res, 1e-5, k); s.assertTrue(all(x[8] in ('sesuai', 'cadangan banjir') for x in rows), k)
    def test_each_body_is_balanced(s):
        n, h, *_ = g.proof('C'); q = n.flow(h, n.river); e = n.base()-g.AREA*g.LOSS; np.add.at(e, n.a, -q); m = n.b < g.NR; np.add.at(e, n.b[m], q[m]); s.assertLess(np.abs(e).max(), 1e-4)
    def test_water_always_falls_in_the_chosen_system(s): _, _, rows, *_ = g.proof('C'); s.assertTrue(all(x[3] >= x[4]-1e-9 for x in rows if x[8] == 'sesuai'))
    def test_river_above_the_city_reverses_flow_without_valves(s):
        n = g.Net('C', 63., stuck=True); s.assertLess(n.flow(n.t0[:-1], 63.)[g.EID.index('W17')], 0); n = g.Net('C', 63.); s.assertEqual(n.flow(n.t0[:-1], 63.)[g.EID.index('W17')], 0)
    def test_single_level_has_no_reserve_against_the_river(s): lim = rc.river()[1]; s.assertLessEqual(lim['A'], 2); s.assertGreater(lim['C'], 50); s.assertGreater(lim['D'], lim['C'])
    def test_river_rises_upstream(s): p = g.backwater(100, 62.); s.assertTrue(all(b[1] >= a[1] for a, b in zip(p, p[1:]))); s.assertGreater(p[-1][1], 62.2)
    def test_manning_against_hand_value(s): A, R = 29*6, 29*6/(29+12); s.assertAlmostEqual(A*R**(2/3)/.025*math.sqrt(1e-4), 182, delta=2)
class Flood(unittest.TestCase):
    @classmethod
    def setUpClass(c): c.a = f.run('C', 100, 6, dx=100, tail=4); c.b = f.run('C', 100, 6, dx=100, tail=4, shut=True); c.c = f.run('C', 200, 6, dx=100, tail=4, shut=True)
    def test_water_is_conserved(s): s.assertTrue(all(abs(r['error']) < 1e-4 and r['worst'] < 1e-4 for r in (s.a, s.b, s.c)))
    def test_shut_gates_and_more_rain_raise_the_water(s): s.assertGreater(s.b['top']['ME'], s.a['top']['ME']+.3); s.assertGreater(s.c['top']['ME'], s.b['top']['ME'])
    def test_no_river_flow_through_shut_gates(s): s.assertTrue(all(s.b['out'][k] == 0 for k in ('W17', 'W21', 'D05', 'I1b', 'I03')))
    def test_halving_the_time_step_changes_little(s): d = f.run('C', 100, 6, dx=100, tail=4, shut=True, dt=300); s.assertAlmostEqual(d['top']['ME'], s.b['top']['ME'], delta=.03)
    def test_spillway_lowers_the_moat(s): d = f.run('C', 100, 6, dx=100, tail=4, shut=True, spill=True); s.assertLess(d['top']['ME'], s.b['top']['ME'])
    def test_no_rain_no_flood(s): d = f.run('C', 0, 6, dx=100, tail=0); s.assertEqual(d['peak'], 0)
class Walls(unittest.TestCase):
    def test_matches_the_adr_008_model(s):
        for d in j.fa.DESIGN.values(): a = j.fa.wall(d['h'], d['stem'], d['base'], 30, 1, 0); b = wa.check(d['h'], d['stem'], d['base'], moat=62.); s.assertAlmostEqual(a[0], b['slide'], delta=.06); s.assertAlmostEqual(a[1], b['turn'], delta=.25); a = j.fa.wall(d['h'], d['stem'], d['base'], 30, d['h']+2, 0); b = wa.check(d['h'], d['stem'], d['base'], share=1., moat=62.); s.assertAlmostEqual(a[0], b['slide'], delta=.06)
    def test_bearing_factors(s): p = math.radians(30); q = math.exp(math.pi*math.tan(p))*math.tan(math.pi/4+p/2)**2; s.assertAlmostEqual(q, 18.4, delta=.05); s.assertAlmostEqual(2*(q+1)*math.tan(p), 22.4, delta=.05)
    def test_current_walls_do_not_meet_every_target(s): s.assertTrue(all(r[-1] == 'TIDAK' for r in wa.table() if r[0].startswith('ADR-008')))
    def test_last_design_meets_the_wall_targets_for_both_soils(s): s.assertTrue(all(r[-1] == 'memenuhi' for p in (30, 28) for r in wa.table(p) if r[0] == wa.DESIGNS[-1][0]))
    def test_settlement_still_fails_so_no_wall_is_called_safe(s): s.assertGreater(max(x[4] for x in wa.settle()), 50)
    def test_loose_slope_fails(s): r = {tuple(x[:3]): x[3] for x in rc.slope()}; s.assertLess(r[30, 0, 0], 1.5); s.assertGreaterEqual(r[30, 10, 0], 1.5)
class Rooms(unittest.TestCase):
    def test_no_floor_can_drain_by_gravity(s): s.assertTrue(all(r[1] < 62 and r[5] > 0 for r in rc.underground()))
    def test_power_by_hand(s): r = next(x for x in rc.underground() if x[1] == 48); s.assertAlmostEqual(r[7], 9810*r[3]/86400*r[5]/37.5, delta=.2)
    def test_five_bridges_fail_five_blocks(s): b = rc.bridges(); s.assertEqual(len(b), 5); s.assertTrue(all(x[9] < 5 for x in b))
    def test_storage_adds_up(s): r = rc.storage(); s.assertEqual(r[-1][1:], [sum(x[i] for x in r[:-1]) for i in range(1, 8)])
if __name__ == '__main__': unittest.main()
