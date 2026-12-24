#!/usr/bin/env python3
"""Checks for the Eastern River flood study (PROPOSED). Storms run on the coarse 100-block grid; writes nothing."""
import csv, unittest
from pathlib import Path
import numpy as np
import east_river as e, outlet_river as o
g, r, w = e.g, e.r, e.w; H = Path(__file__).resolve().parent; HY = H.parent; rd = lambda p: {x['id']: x for x in csv.DictReader(Path(p).read_text(encoding='utf-8-sig').splitlines())}; text = lambda p: Path(p).read_text(encoding='utf-8-sig'); n = lambda q: f'{float(q):.2f}'.replace('.', ','); peak = lambda d: max(d['top']['MW'], d['top']['ME'])
T, B = rd(H/'RIVER_SCENARIOS.csv'), rd(H/'WATER_BALANCE.csv'); REP = text(H/'EAST-RIVER-FLOOD-REPORT.md'); A7 = text(w.ROOT/'docs'/'decisions'/'ADR-007-CAPITAL-HYDROLOGY.md'); KEPT = lambda i: T[i]['limit_63_kept'] == 'ya'
class Decision(unittest.TestCase):
    def test_owner_values(s): s.assertEqual((e.NORMAL, e.PEAK, e.HISTORIC), (15., 250., 2200.)); [s.assertIn(q, A7) for q in ('| Debit normal | **15 m³/detik** |', '**250 m³/detik**', '2.200 m³/detik', '**Tetap wajib**')]; s.assertTrue({'150.0', '75.0'} <= {x['natural_peak_m3s'] for x in T.values()}); s.assertEqual({x['bank_full_m3s'] for x in T.values()}, {'231', '306', '365'})
    def test_canonical_river_is_untouched(s): x = next(q for q in w.INFRA['waterways'] if q['id'] == 'qing:water/east_river_corridor'); s.assertEqual((x['channel_width'], x['water_surface_y'], x['bed_y'], len(x['polyline'])), (31, 62, 56, 5)); s.assertEqual((e.WIDTH, e.BED), (31., 56.)); s.assertNotIn('discharge', str(x))
    def test_status(s): s.assertIn('Status: **Proposed**', A7); s.assertIn('REQUIRES REVISION', A7); s.assertEqual(A7.count('| **BLOCKER** |'), 4); s.assertNotIn('Status: **Accepted', A7)
    def test_level_64_test_is_still_there(s): x = rd(HY/'SYSTEM_C_REVISION_1'/'REVISION_SCENARIOS.csv'); s.assertEqual([x[k]['moat_after'] for k in ('N01', 'N06', 'N07')], ['62.69', '63.18', '63.34']); s.assertIn('Uji ekstrem Sungai Y 64', REP)
class Wave(unittest.TestCase):
    def test_shape(s): q = e.wave(); v = [q(t/4) for t in range(0, 961)]; s.assertAlmostEqual(max(v), 250); s.assertAlmostEqual(v[0], 15); s.assertLess(v[-1], 16); i = v.index(max(v)); s.assertEqual(i/4, 18); s.assertTrue(all(b >= a for a, b in zip(v[:i], v[1:i+1]))); s.assertTrue(all(b <= a+1e-9 for a, b in zip(v[i:], v[i+1:]))); s.assertLess(sum(x >= 249.99 for x in v), 12)
    def test_only_250_enters_from_a_flood_of_2200(s): full, cut = e.wave(2200.), e.wave(2200., cap=250.); s.assertAlmostEqual(max(full(t) for t in range(60)), 2200, delta=1); s.assertTrue(all(cut(t) <= 250 for t in range(200)))
    def test_normal_level(s): s.assertLess(o.level_exact(15., step=50.)-62, .01)
    def test_bank_full_flows(s): s.assertTrue(all(abs(o.full(n=v)-k) <= 3 for k, v in e.ROUGH.items()))
class Storms(unittest.TestCase):
    def test_constant_flow_gives_the_recorded_results(s): s.assertAlmostEqual(peak(e.storm(200, dx=100, constant=True)), 62.66, delta=.015); s.assertEqual([T[k]['moat_max'] for k in ('P60', 'P61', 'P62')], ['62.66', '63.11', '62.9'])
    def test_design_wave_keeps_the_limit_and_balances(s): d = e.storm(200, dx=100); s.assertLess(peak(d), 62.6); s.assertEqual(d['river']['spill_hours'], 0); s.assertLess(abs(d['error']), 1e-8)
    def test_coinciding_peak_breaks_it_in_six_hours(s): s.assertGreater(peak(e.storm(200, 6, dx=100, lag=0.)), 63.05); s.assertLess(peak(e.storm(200, 6, dx=100)), 63)
    def test_low_capacity_spills_at_the_northern_end(s): d = e.storm(200, dx=100, bankfull=231); m = d['river']; s.assertGreater(m['spill_hours'], 3); s.assertEqual(m['spill_reaches'][0], 'Q01'); s.assertGreater(d['balance_Mm3']['over_east_bank'], .05); s.assertLess(abs(d['error']), 1e-8)
class Record(unittest.TestCase):
    def test_every_run_balances(s): s.assertEqual(set(T), {q[0] for q in e.S}); s.assertEqual(len(T), 66); s.assertTrue(all(float(x['balance_error']) < 1e-9 for x in T.values())); b = {k: float(q) for k, q in B['H01'].items() if k.endswith('Mm3')}; s.assertAlmostEqual(b['natural_flood_Mm3'], b['river_north_Mm3']+b['led_outside_Mm3'], delta=.001); s.assertAlmostEqual(sum(b[k+'_Mm3'] for k in ('rain_run_off', 'rain_on_water', 'supply', 'river_north')), sum(b[k+'_Mm3'] for k in ('river_south', 'over_east_bank', 'evaporation', 'kept_in_water', 'kept_on_ground')), delta=.002)
    def test_open_failures_stay_failures(s): s.assertFalse([k for k in ('P52', 'P14', 'P56', 'P58', 'P59', 'P61', 'P78', 'P84', 'P85', 'P86', 'P87', 'P88', 'H04') if KEPT(k)]); s.assertIn('tidak boleh dibaca sebagai aman', REP)
    def test_meadow_drains(s): x = rd(H/'EMPTYING.csv'); s.assertEqual((float(x['P90']['W24_most_m3s']), float(x['P90']['W27_most_m3s'])), (0, 0)); s.assertTrue(all(float(x['P93'][k]) > 3 for k in ('W24_most_m3s', 'W27_most_m3s', 'W28_most_m3s'))); s.assertLess(float(x['P93']['west_end']), 62.06); s.assertEqual(x['P92']['west_hour_62_1'], 'tidak tercapai')
    def test_jingshan(s): x = rd(H/'JINGSHAN_OUTLET.csv'); s.assertTrue(all(float(q['foot_channel_max']) < 64 and float(q['spill_over_bank_m3']) == 0 for q in x.values())); s.assertEqual(float(x['P01']['hours_moat_above_outlet']), 0); s.assertGreater(float(x['P52']['hours_moat_above_outlet']), 2)
    def test_second_solver_and_numbers(s):
        x = rd(H/'SECOND_SOLVER.csv'); d = {k: round(float(q['moat_max'])-float(T[k]['moat_max']), 2) for k, q in x.items()}; s.assertTrue(all(abs(d[k]) <= .02 for k in ('P01', 'P03', 'P11', 'P60', 'P71'))); s.assertTrue(all(0 <= d[k] <= .06 for k in ('P02', 'P52', 'P61'))); s.assertIn('5 sampai 6 cm lebih tinggi', REP)
        for k in ('P01', 'P02', 'P03', 'P04', 'P11', 'P12', 'P13', 'P14', 'P21', 'P22', 'P23', 'P24', 'P31', 'P32', 'P33', 'P34', 'P41', 'P42', 'P44', 'P51', 'P53', 'P55', 'P56', 'P58', 'P59', 'P71', 'P72', 'P73', 'P74', 'P75', 'P76', 'P77', 'P78', 'P84', 'P86', 'P87', 'P88', 'H01', 'H02', 'H03', 'H04'): s.assertIn(n(T[k]['moat_max']), REP, k)
        for k in ('P01', 'P02', 'P03', 'P11', 'P12', 'P13', 'P14', 'P21', 'P22', 'P23', 'P24', 'P31', 'P32', 'P33', 'P34', 'P41', 'P42', 'P44', 'P52', 'P58', 'P62', 'P71'): s.assertIn(n(T[k]['moat_max']), A7, k)
if __name__ == '__main__': unittest.main()
