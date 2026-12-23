#!/usr/bin/env python3
"""Checks for the enlarged reserve of System C (PROPOSED). Coarse grid, short runs; writes nothing."""
import csv, unittest
from pathlib import Path
import reserve as v, clash, reserve_scenarios as sc
g, w, r = v.g, v.w, v.r; H = Path(__file__).resolve().parent; rd = lambda p: list(csv.DictReader(Path(p).read_text(encoding='utf-8-sig').splitlines())); peak = lambda x: max(x['top']['MW'], x['top']['ME']); K = dict(mm=200, river=64., dx=100)
class Before(unittest.TestCase):
    def tearDown(s): v.use(v.AFTER)
    def test_earlier_design_gives_its_earlier_result(s): v.use(v.BEFORE); s.assertAlmostEqual(peak(v.case(**K)), 62.93, delta=.02)
    def test_normal_levels_did_not_move(s): old = {x['node']: x['normal_level'] for x in rd(H.parent/'SYSTEM_C_FLOOD_RELIEF'/'SYSTEM_C_LEVELS.csv')}; h = g.Net('C').steady(); s.assertTrue(all(abs(float(old[k])-h[g.IX[k]]) < .02 for k in old if k != 'T1'))
    def test_canonical_water_is_untouched(s): s.assertEqual({x['id']: (x['water_surface_y'], x['bed_y']) for x in w.INFRA['waterways'] if x['id'].startswith('qing')}, {'qing:water/east_river_corridor': (62, 56), 'qing:canal/east_garden_loop': (62, 57)})
class Clash(unittest.TestCase):
    def test_no_building_road_or_unplanned_channel_is_hit(s):
        for x in clash.check(): s.assertEqual((x[1], x[2], x[4], x[6]), ([], [], [], []), x[0]); s.assertIn(x[5], (False, 'sudut moat'), x[0])
    def test_the_old_west_route_is_caught_on_the_ring_road(s): B = w.strips(dict(line=[(540, 5560), (540, 7300)], width=41)); s.assertIn('qing:road/west_inner_ring', [m for m, q in clash.roads().items() if min(w.gap(a, b) for a in B for b in q) == 0])
    def test_a_meadow_across_a_gate_road_is_caught(s): s.assertTrue(any(x[6] for x in clash.check({**v.AFTER, 'north': ((2160, 4440, 715, 1325),)})))
    def test_floors_stay_in_the_ordinary_ground_range(s): s.assertEqual({w.BASINS[k][2] for k in ('T1', 'T2', 'T2b')}, {60})
class Storm(unittest.TestCase):
    @classmethod
    def setUpClass(c): v.use(v.AFTER); c.a = v.case(**K); c.e = v.case(**K, east=False); c.n = v.case(**K, north=False)
    def test_water_is_conserved(s): s.assertTrue(all(abs(x['error']) < 1e-6 and x['worst'] < 1e-4 for x in (s.a, s.e, s.n)))
    def test_reserve_is_at_least_a_quarter_block(s): s.assertLessEqual(peak(s.a), 62.75)
    def test_one_lost_route_stays_under_the_limit(s): s.assertLess(peak(s.e), 63)
    def test_losing_the_north_is_reported_as_a_failure(s): s.assertGreater(peak(s.n), 63)
    def test_a_stuck_bay_balances_when_the_backup_closes(s): x = v.case(**K, stuck={'W17': (.2, 2.)}); s.assertLess(abs(x['error']), 1e-6); s.assertLess(x['out']['W17'], 0)
    def test_reservoir_overflow_holds_the_bank(s): x = v.case(0, 24, tail=48, river=62., dx=100, jam=('W02', 'I01', 'I02')); s.assertLess(x['top']['R1'], 65)
class Record(unittest.TestCase):
    def test_every_run_balances(s): x = rd(H/'RESERVE_SCENARIOS.csv'); s.assertEqual(len(x), len(sc.S)); s.assertTrue(all(float(y['balance_error_share']) < 1e-6 and float(y['worst_step_error_m3s']) < 1e-4 for y in x))
    def test_no_storm_got_worse(s): s.assertTrue(all(float(y['moat_after']) <= float(y['moat_before'])+.005 for y in rd(H/'RESERVE_SCENARIOS.csv') if y['moat_before']))
    def test_failures_stay_visible(s): x = {y['id']: y['limit_63_kept'] for y in rd(H/'RESERVE_SCENARIOS.csv')}; s.assertTrue(all(x[k] == 'TIDAK' for k in ('M09', 'M14', 'M17', 'M18', 'M20', 'M21')))
    def test_report_and_adr_carry_the_table_numbers(s):
        x = {y['id']: y for y in rd(H/'RESERVE_SCENARIOS.csv')}; n = lambda q: f'{float(q):.2f}'.replace('.', ','); rep = (H/'FLOOD-RESERVE-REPORT.md').read_text(encoding='utf-8'); adr = (w.ROOT/'docs'/'decisions'/'ADR-007-CAPITAL-HYDROLOGY.md').read_text(encoding='utf-8')
        for i, _, _, _ in sc.S:
            if i not in ('M25', 'M26', 'M28', 'M23'): s.assertIn(n(x[i]['moat_after']), rep, i)
        for i in ('M01', 'M02', 'M04', 'M08', 'M09', 'M11', 'M14', 'M20'): s.assertIn(n(x[i]['moat_after']), adr, i)
        d = rd(H/'DIGGING.csv')[-1]; s.assertTrue(all(f'{int(d[k]):,}'.replace(',', '.') in rep for k in ('before_blocks', 'after_blocks', 'difference')))
    def test_adr_is_still_proposed_and_walls_are_not_called_safe(s): adr = (w.ROOT/'docs'/'decisions'/'ADR-007-CAPITAL-HYDROLOGY.md').read_text(encoding='utf-8'); s.assertIn('Status: **Proposed**', adr); s.assertIn('belum boleh dinyatakan aman', adr)
if __name__ == '__main__': unittest.main()
