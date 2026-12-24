#!/usr/bin/env python3
"""Checks for System C with flood relief (PROPOSED). Coarse grid, short runs; writes nothing."""
import csv, subprocess, sys, unittest
from pathlib import Path
import relief as r, review as rv, scenarios as sc
g, w = r.g, r.w; H = Path(__file__).resolve().parent; rd = lambda p: list(csv.DictReader(Path(p).read_text(encoding='utf-8-sig').splitlines())); K = dict(mm=100, hours=6, dx=100, tail=4)
class Kept(unittest.TestCase):
    def test_works_switched_off_give_the_earlier_system_c(s):
        x = r.case(200, shut=True, dx=100, field=False, sills=False, link=False, west=False); s.assertGreater(x['top']['ME'], 63.5)
    def test_normal_levels_are_those_of_system_c(s): old = {x['node']: float(x['C']) for x in rd(H.parent/'SYSTEM_C_VS_D'/'LEVELS.csv')}; s.assertTrue(all(abs(old[k]-rv.LV[k]) < .02 for k in old))
    def test_levels_are_not_one_uniform_height(s): s.assertGreaterEqual(len({round(v, 1) for k, v in rv.LV.items() if k != 'T1'}), 6)
    def test_canonical_levels_are_untouched(s): s.assertEqual({x['id']: (x['water_surface_y'], x['bed_y']) for x in w.INFRA['waterways'] if x['id'].startswith('qing')}, {'qing:water/east_river_corridor': (62, 56), 'qing:canal/east_garden_loop': (62, 57)})
class Route(unittest.TestCase):
    def test_nothing_built_is_in_the_way(s):
        F = w.fixed(); L = [w.strips(dict(line=g.SPILL['line'], width=r.WIDE)), w.strips(r.WEST), w.strips(r.INLET), w.strips(r.FARM), [r.FIELD['box']]]+[[(x-10, x+10, z-n/2, z+n/2)] for _, n, _, (x, z) in r.SILL.values()]; s.assertEqual([m for m, q in F.items() for b in L if min(w.gap(a, q) for a in b) == 0], [])
    def test_routes_keep_a_distance_from_homes_and_market(s): F = w.fixed(); s.assertTrue(all(min(w.gap(a, F[m]) for a in b) > 100 for m in ('west_residential', 'market', 'east_residential', 'History Hall') for b in (w.strips(dict(line=g.SPILL['line'], width=r.WIDE)), w.strips(r.WEST))))
    def test_a_route_through_the_market_is_caught(s): b = w.strips(dict(line=[(2500, 5560), (2500, 7300)], width=41)); s.assertEqual(min(w.gap(a, w.fixed()['market']) for a in b), 0)
    def test_meadow_floor_is_inside_the_ordinary_ground_range(s): s.assertTrue(58 < r.FIELD['floor'] and r.FIELD['floor'] >= 60)
    def test_river_extension_is_clear(s): s.assertTrue(all(not a for a, _ in rv.extension().values()))
class Storm(unittest.TestCase):
    def test_balance_and_order(s):
        a, b, c = (r.case(**K, shut=True, **e) for e in ({}, dict(sills=False), dict(sills=False, west=False, east=False))); s.assertTrue(all(abs(x['error']) < 1e-4 and x['worst'] < 1e-4 for x in (a, b, c))); m = [x['top']['ME'] for x in (a, b, c)]; s.assertTrue(m[0] <= m[1] <= m[2])
    def test_sills_let_nothing_in(s): x = r.case(**K, river=64.); s.assertTrue(all(x['out'][k] >= 0 for k in r.SILL))
    def test_meadow_stays_almost_dry_in_ordinary_rain(s): x = r.case(50, dx=100, river=62.); s.assertLess(x['top']['T1'], 60.1)
class Record(unittest.TestCase):
    def test_all_runs_converged(s): x = rd(H/'RELIEF_SCENARIOS.csv'); s.assertEqual(len(x), len(sc.S)); s.assertTrue(all(float(y['balance_error_share']) < 1e-6 and float(y['worst_step_error_m3s']) < 1e-4 for y in x))
    def test_requested_case_is_solved_on_paper_and_failures_are_kept_visible(s): x = {y['id']: y for y in rd(H/'RELIEF_SCENARIOS.csv')}; s.assertLess(float(x['K01']['palace_moat']), 63); s.assertLess(float(x['K04']['palace_moat']), 63); s.assertTrue(all(x[k]['limit_63_kept'] == 'TIDAK' for k in ('K09', 'K10', 'K11', 'K12', 'K14', 'K16', 'K17')))
    def test_grid_and_step(s): x = {y['id']: float(y['palace_moat']) for y in rd(H/'RELIEF_SCENARIOS.csv')}; s.assertLess(abs(x['K21']-x['K04']), .02); s.assertLess(abs(x['K22']-x['K04']), .02)
    def test_walls_are_not_called_safe(s): s.assertTrue(any(y['result'] == 'TIDAK' for y in rd(H/'JINGSHAN_WALLS_SYSTEM_C.csv'))); s.assertNotIn('dinding aman', (H/'SYSTEM-C-DESIGN-REPORT.md').read_text(encoding='utf-8').lower().replace('belum boleh dinyatakan aman', ''))
if __name__ == '__main__': unittest.main()
