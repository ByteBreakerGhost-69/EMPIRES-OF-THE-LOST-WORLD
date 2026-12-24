#!/usr/bin/env python3
"""Checks for the flood reservation proposal. Reads only; writes nothing."""
import csv, json, unittest
from pathlib import Path
import reservation as q, ground_test as gt
H = Path(__file__).resolve().parent; ROOT = q.x.w.ROOT; text = lambda p: Path(p).read_text(encoding='utf-8-sig'); rd = lambda f: list(csv.DictReader(text(H/f).splitlines())); n = lambda v, d=1: f'{float(v):.{d}f}'.replace('.', ',')
REP, A7 = text(H/'FLOOD-RESERVATION-PROPOSAL.md'), text(ROOT/'docs'/'decisions'/'ADR-007-CAPITAL-HYDROLOGY.md'); LAY = json.loads(text(ROOT/'WORLD_LAYOUT_MASTER.json'))
class Land(unittest.TestCase):
    def test_zones_cover_the_java_world_once(s): j = LAY['regions']['qing_empire']['java_envelope']; s.assertEqual(q.world(q.JAVA), (j['x_min'], j['x_max'], j['z_min'], j['z_max'])); s.assertFalse((q.grid() < 0).any()); s.assertAlmostEqual(sum(q.areas().values()), 300); s.assertAlmostEqual(q.areas()['K'], 50)
    def test_storage_is_110_and_matches_concept_d(s): s.assertAlmostEqual(q.total()['R'], 109.78, places=2); s.assertEqual([z[2][0] for z in q.Z if z[0][0] == 'R'], [q.x.H1_BOX, q.x.H2_BOX, q.x.F_BOX, q.x.G_BOX])
    def test_nothing_reserved_inside_the_city_or_bedrock(s): b = LAY['regions']['qing_empire']['bedrock_envelope']; s.assertEqual(q.world(q.CITY), (b['x_min'], b['x_max'], b['z_min'], b['z_max'])); s.assertFalse([z[0] for z in q.Z if z[0] != 'K' for c in z[2] if c[0] < 5000 and c[1] > 0 and c[2] < 10000 and c[3] > 0])
    def test_status_only_on_the_reservation(s): r = rd('RESERVATION_ZONES.csv'); s.assertEqual({x['zone'] for x in r if x['status'] == q.STATUS}, {z for z in q.IDS if z[0] in 'RJL'}); s.assertAlmostEqual(sum(float(x['net_km2']) for x in rd('LAND_USE.csv') if x['status'] == q.STATUS), 120.995, places=9); s.assertTrue(all((int(x['world_x0']), int(x['world_z0'])) == (int(x['local_x0'])+21500, int(x['local_z0'])-5000) for x in r))
    def test_settlement_plan_is_kept(s): s.assertIn('24-36', LAY['edition_rules']['java']['extra_chinese_settlements']); s.assertIn('24–36 permukiman tetap berlaku seluruhnya', REP); s.assertTrue(all(x['settlements'] == q.HOLD for x in rd('LAND_USE.csv') if x['class'] in 'RJLU'))
class Accounting(unittest.TestCase):
    """The owner's rules for areas, overlaps and rounding."""
    def test_every_cell_counted_once(s): c = q.cells(); s.assertEqual(sum(c.values()), 120000); s.assertEqual(sum(c.values()), q.grid().size); s.assertEqual([z[0] for z in 'KRJLUD'], sorted({k[0] for k in q.IDS}, key='KRJLUD'.index)); s.assertEqual([k[0] for k in q.IDS], sorted((k[0] for k in q.IDS), key='KRJLUD'.index))
    def test_j2_and_l1(s): v = q.covers(); s.assertEqual(v['L1'], {'J2': 160, 'L1': 440}); s.assertEqual(v['J2'], {'J2': 160}); s.assertEqual((sum(v['L1'].values())/q.KM2, q.areas()['L1'], q.areas()['J2']), (1.5, 1.1, .4))
    def test_only_one_overlap_inside_the_reservation(s): s.assertEqual([(x['zone'], x['counted_in'], float(x['overlap_km2'])) for x in rd('ZONE_OVERLAPS.csv') if x['both_reserved'] == 'ya'], [('L1', 'J2', .4)])
    def test_official_total(s): s.assertEqual(q.reserved(), 120.995); s.assertEqual(q.num(q.reserved()), '121,0'); s.assertNotEqual(sum(round(v, 1) for c, v in q.total().items() if c in q.RESERVED), 121.0); x = rd('AREA_TOTALS.csv')[0]; s.assertEqual((x['total'], x['exact_km2'], x['rounded_km2']), (q.STATUS, '120.995', '121.0'))
    def test_tables_keep_full_precision(s):
        a, v = q.cells(), q.covers()
        for x in rd('RESERVATION_ZONES.csv'): k = x['zone']; s.assertEqual([float(x[c]) for c in ('zone_net_km2', 'zone_gross_km2', 'counted_in_other_zones_km2')], [m/q.KM2 for m in (a[k], sum(v[k].values()), sum(v[k].values())-a[k])], k)
        for x in rd('LAND_USE.csv'): s.assertEqual(float(x['net_km2']), sum(m for k, m in a.items() if k[0] == x['class'])/q.KM2)
    def test_geometry_is_locked(s): s.assertEqual({k: q.areas()[k] for k in q.IDS}, {'K': 50, 'R1': 46.2, 'R2': 15.4, 'R3': 27.28, 'R4': 20.9, 'J1': 1.555, 'J2': .4, 'J3': .44, 'J4': .66, 'J5': 2, 'L1': 1.1, 'L2': 5, 'L3': .06, 'U1': 5.4, 'U2': 18.905, 'U3': 7.7, 'U4': 2, 'U5': .5, 'D1': 24.5, 'D2': 70})
    def test_rules_are_written_down(s): m = text(H/'RESERVATION-MAP.svg'); [s.assertIn(k, REP) for k in ('Aturan Penghitungan Luas, Tumpang Tindih, dan Pembulatan', '**0,4 km²**', '120,995', 'Setiap petak dihitung satu kali', 'tidak boleh dijumlahkan', 'Angka itu bukan total resmi')]; [s.assertIn(k, m) for k in ('120,995 km², dibulatkan 121,0', 'J2 dan L1 bertumpang tindih 0,4 km²', 'L1 bruto 1,5 km², bersih 1,1 km²', q.STATUS)]; s.assertIn('120,995', A7)
class Ground(unittest.TestCase):
    def test_limits_of_the_ground(s): r = {(x['diversion'], float(x['ground_above_assumption'])): x for x in rd('GROUND_SENSITIVITY.csv')}; s.assertEqual([r['bekerja', u]['verdict'] for u in (0, .5, 1, 1.5, 2)], ['TERPENUHI']*4+['MELUAP']); s.assertLessEqual(float(r['hulu gagal', 1]['moat_max']), 63); s.assertGreater(float(r['hulu gagal', 1.5]['moat_max']), 63); s.assertFalse([k for k, x in r.items() if k[0] != 'bekerja' and x['verdict'] == 'TERPENUHI']); [s.assertIn(n(x['moat_max' if k[0] != 'bekerja' else 'river_max'], 2), REP) for k, x in r.items()]; s.assertTrue(all(float(x['balance_error']) < 1e-10 for x in r.values()))
    def test_one_run_again(s): a = gt.job(('bekerja', 1.)); x = next(x for x in rd('GROUND_SENSITIVITY.csv') if x['diversion'] == 'bekerja' and float(x['ground_above_assumption']) == 1); s.assertEqual((a[2], a[3], a[5]), (x['verdict'], float(x['moat_max']), float(x['river_max'])))
class Text(unittest.TestCase):
    def test_areas_in_the_proposal(s): t = q.total(); [s.assertIn(n(t[c]), REP, c) for c in t]; s.assertIn(n(t['J']+t['L']), REP); s.assertIn(n(t['R']+t['J']+t['L']), REP); s.assertIn(n(t['R']+t['J']+t['L']+t['U']), REP)
    def test_limits_are_stated(s): [s.assertIn(k, REP) for k in ('PROVISIONAL FLOOD MANAGEMENT RESERVATION', 'tidak berlaku di Bedrock', 'dua dari sepuluh skenario wajib', 'ADR-007 tetap PROPOSED / REQUIRES REVISION', 'belum diperiksa di zona mana pun')]
    def test_masterplan_is_untouched(s): s.assertFalse([f for f in ('WORLD_LAYOUT_MASTER.json', 'SITE_PLACEMENT_MASTER.json', 'INFRASTRUCTURE_NETWORK_MASTER.json') if 'RESERVATION' in text(ROOT/f)]); s.assertIn('Status: **Proposed**', A7); s.assertIn('REQUIRES REVISION', A7); s.assertEqual(A7.count('| **BLOCKER** |'), 4)
if __name__ == '__main__': unittest.main()
