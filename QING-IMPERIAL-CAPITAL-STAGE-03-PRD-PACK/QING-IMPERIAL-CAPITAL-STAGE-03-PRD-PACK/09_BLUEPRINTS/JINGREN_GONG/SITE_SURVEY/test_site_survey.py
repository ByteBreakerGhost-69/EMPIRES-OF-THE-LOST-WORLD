#!/usr/bin/env python3
"""The site survey of Jingren Gong: the stored tables follow from the project data, the report quotes them, and nothing was built or moved."""
import csv, json, re, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import site_survey as s
HERE, ROOT = s.HERE, s.ROOT; REP = (HERE/'JINGREN-GONG-SITE-FEASIBILITY-REPORT.md').read_text(encoding='utf-8'); QA = ROOT/'mod-java/QA/acceptance/site'; G = json.loads((QA/'report.json').read_text(encoding='utf-8')); CHECK = json.loads((HERE/'INSTRUMENT_CHECKS.json').read_text(encoding='utf-8'))
dot = lambda v: f'{v:,}'.replace(',', '.')
class Survey(unittest.TestCase):
    def test_files_are_current(t):
        with tempfile.TemporaryDirectory() as d:
            s.write(d); files = sorted(p.name for p in Path(d).iterdir()); t.assertEqual(len(files), 5)
            for f in files: t.assertEqual((Path(d)/f).read_text(encoding='utf-8'), (HERE/f).read_text(encoding='utf-8'), f)
    def test_candidate_is_unchanged_and_not_canonical(t):
        t.assertEqual((s.o.WX, s.o.WZ, s.o.HALL_WORLD), (23970, -2407, (24009, -2359))); t.assertIn('belum kanonis', REP)
        for f in ('SITE_PLACEMENT_MASTER.json', 'WORLD_LAYOUT_MASTER.json', 'INFRASTRUCTURE_NETWORK_MASTER.json'): t.assertNotIn('jingren', (ROOT/f).read_text(encoding='utf-8').lower())
        t.assertFalse([p for p in (ROOT/'mod-java/src').rglob('*.java') if re.search('24009|23970', p.read_text(encoding='utf-8'))])
    def test_only_the_lane_is_shared(t):
        n = s.near(); t.assertEqual(sum(q[8] for q in n), 0); t.assertEqual([(q[3], q[9]) for q in n if q[9]], [('Gerbang Chengqian', 12)])
    def test_lanes_and_walks_in_the_report(t):
        L, w = s.lanes(), s.walk(); t.assertEqual(L, dict(utara=4, selatan=5, selatan_gerbang=6, barat=8, timur=6))
        for a, b in (('Barat', L['barat']), ('Timur', L['timur']), ('Selatan', L['selatan'])): t.assertIn(f'| {a} | {b} |', REP)
        for a, b in (('Jalan barat', w['lorong barat']), ('Lorong timur', w['lorong timur']), ('Lorong utara, di belakang kompleks', w['lorong utara'])): t.assertIn(f'| {a} | {b} |', REP)
    def test_no_small_shift_is_better_on_every_side(t):
        q = s.shifts(); t.assertEqual(len(q), 90); t.assertIn('90 geseran', REP); t.assertFalse([a for a in q if not a['body'] and not a['lane'] and min(a['utara'], a['selatan'], a['barat'], a['timur']) >= s.LANE]); a = next(a for a in q if (a['dx'], a['dz']) == (0, 1)); t.assertEqual((a['lane'], a['utara'], a['selatan']), (0, 5, 4))
    def test_canonical_distances(t):
        d = {i: b for b, i, _ in s.canonical()}
        for i in ('qing:capital/outer_wall', 'qing:road/north_inner_ring', 'qing:district/garden', 'qing:vault/imperial_treasure_vault'): t.assertIn(f'| {dot(d[i])} |', REP)
        t.assertEqual(min(d.values()), d['qing:capital/outer_wall'])
    def test_axis_grid_and_water(t): a = s.axis(); t.assertLessEqual(max(map(abs, a['hall_rounding'])), .5); t.assertEqual(max(a['roof_deviation'].values()), 2.5); t.assertEqual(a['drift_over_depth'], 3.3); g = s.grid(); t.assertEqual((g['chunks'], g['regions']), (42, ['r.46.-5.mca'])); t.assertIn('42 chunk', REP); t.assertIn(f'{s.water()[0][0][0]} blok', REP)
    def test_nothing_was_built(t):
        t.assertNotIn('error', G); t.assertEqual(G['nothing_built'], dict(blocks_on_the_server_unchanged=True, projects_started=0)); t.assertIn('refused', G['tool_survey']['start']); t.assertEqual(G['tool_survey']['conflicts'], 0); t.assertEqual((G['ground']['lowest'], G['ground']['highest']), (64, 64))
        t.assertTrue(all(c['server_unchanged'] for c in CHECK.values()) and CHECK['building']['original_unchanged'])
    def test_instrument_finds_trouble(t): b, n = CHECK['building'], CHECK['normal']; t.assertGreater(b['placed_kinds_found'], 5); t.assertEqual(n['water_columns'], 79*95); t.assertIn(dot(b['tool_conflicts']), REP); t.assertIn(f"{n['tool_conflicts']} benturan", REP); t.assertIn(f"Y {n['lowest']}–{n['highest']}", REP)
    def test_links_and_conflicts(t):
        t.assertFalse([p for p in re.findall(r'\]\(([^)#]+)\)', REP) if not (HERE/p).exists()]); c = list(csv.DictReader((HERE/'CONFLICTS.csv').read_text(encoding='utf-8-sig').splitlines())); t.assertEqual([q['id'] for q in c], re.findall(r'^\| (K\d) \|', REP, re.M)); t.assertIn('Dunia utama tidak ada di PC ini', REP)
if __name__ == '__main__': unittest.main()
