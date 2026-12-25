#!/usr/bin/env python3
"""The candidate main world: the wish, the saved world, the survey and the report must say the same; the terrain plan follows the project data and is not applied."""
import json, re, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import terrain_plan as t, palace_survey_job as job
HERE, ROOT = t.HERE, t.ROOT; J = lambda p: json.loads(Path(p).read_text(encoding='utf-8')); C, REC = t.CONFIG, J(HERE/'WORLD-RECORD.json'); A = ROOT/'mod-java/QA/acceptance/mainworld'; MADE, S, COPY = J(A/'report.json')['made'], J(A/'survey/report.json'), J(A/'survey/copy.json'); REP = (HERE/'MAIN-WORLD-CANDIDATE-REPORT.md').read_text(encoding='utf-8'); dot = lambda v: f'{v:,}'.replace(',', '.')
LAYERS = [[q['block'], q['height']] for q in C['generator']['layers_bottom_to_top']]
class World(unittest.TestCase):
    def test_layers_end_at_y64(s): g = C['generator']; s.assertEqual((g['world_bottom_y'], g['world_bottom_y']+sum(h for _, h in LAYERS)-1, g['surface_block_y'], LAYERS[-1][0]), (-64, 64, 64, 'minecraft:grass_block'))
    def test_saved_world_is_the_wanted_one(s):
        w = REC['saved_world']; s.assertEqual((w['minecraft'], w['seed'], w['layers'], w['generate_structures'], w['features'], w['lakes'], w['spawn']), ('1.21.1', C['seed'], LAYERS, False, False, False, [0, 65, 0])); s.assertEqual({k: w['rules'][k] for k in C['game_rules']}, C['game_rules'])
        s.assertEqual((MADE['seed'], MADE['surface_block_y_at_spawn'], MADE['min_y'], MADE['max_y_exclusive']), (C['seed'], 64, -64, 320)); s.assertEqual([[q['block'], q['height']] for q in MADE['generator']['settings']['layers']], LAYERS); s.assertIn(f"**{C['seed']}**", REP)
    def test_backup_restores_the_same_world(s): s.assertTrue(REC['backup_restores_the_same_world']); s.assertEqual(REC['backup']['world'], REC['fingerprint'])
    def test_survey_left_the_world_alone(s): s.assertTrue(COPY['original_unchanged']); s.assertEqual(COPY['original_before'], REC['fingerprint']); s.assertEqual(COPY['original_after'], REC['fingerprint']); s.assertEqual(S['nothing_built'], dict(blocks_on_the_server_unchanged=True, projects_started=0)); s.assertIn('refused', S['tool_survey']['start']); s.assertNotIn('error', S)
    def test_every_block_of_the_palace_area(s):
        a = S['area']; x0, z0, x1, z1 = job.AREA; n = ((x1-1 >> 4)-(x0 >> 4)+1)*((z1-1 >> 4)-(z0 >> 4)+1); s.assertEqual((a['chunks'], a['chunks_that_differ_from_the_layers'], a['lowest_surface'], a['highest_surface'], a['fluid_blocks'], a['creatures'], a['structures'], a['other_blocks']), (n, 0, 64, 64, 0, 0, [], [])); s.assertEqual(a['blocks'], {b: h*256*n for b, h in LAYERS}); s.assertIn(dot(n), REP)
        for u, v in ((0, 0), (1200, 0), (0, 1550), (1200, 1550)): _, (x, z) = job.r.block(u, v); s.assertTrue(x0+80 < x < x1-80 and z0+80 < z < z1-80)
    def test_site_of_jingren_gong(s): g = S['ground']; s.assertEqual((g['columns'], g['lowest'], g['highest'], g['water_columns'], g['cave_cells_y57_to_63'], g['fill_to_y64'], g['cut_to_y64'], g['placed_by_people_or_structures'], S['tool_survey']['conflicts']), (79*95, 64, 64, 0, 0, 0, 0, {}, 0))
    def test_world_is_a_candidate_outside_the_repository(s): s.assertEqual((C['status'], REC['status'], C['terrain_plan_applied']), ('CANDIDATE_MAIN_WORLD', 'CANDIDATE_MAIN_WORLD', False)); s.assertFalse([p for d in (HERE, ROOT/'mod-java/QA', ROOT/'data', ROOT/'docs') for p in d.rglob('*') if p.suffix == '.mca' or p.name == 'level.dat'])
class Ready(unittest.TestCase):
    B = J(HERE/'BACKUP-RECORD.json'); R = (HERE/'MAIN-WORLD-READINESS-REPORT.md').read_text(encoding='utf-8')
    def test_both_backups_restore_the_recorded_world(s):
        for k in ('first', 'second'): b = s.B[k]; s.assertEqual((b['zip_sha256'], b['restored_world'], b['settings_differences']), (REC['backup']['sha256'], REC['fingerprint'], []), k)
        s.assertEqual(s.B['candidate_world_after_all_checks'], REC['fingerprint']); s.assertEqual((s.B['second']['local_bytes_before_download'], s.B['second']['local_bytes_after_download']), (0, REC['backup']['bytes'])); o = s.B['second']['opened_in_minecraft']; s.assertEqual((o['version'], o['lowest_ground'], o['highest_ground'], o['blocks_unchanged'], o['projects_started']), ('1.21.1', 64, 64, True, 0))
    def test_report_quotes_the_records(s):
        for q in (REC['fingerprint']['sha256'], REC['backup']['sha256'], str(C['seed']), 'MAIN_WORLD_CANDIDATE', 'Belum ada konstruksi', 'KANDIDAT', dot(S['area']['chunks'])): s.assertIn(q, s.R)
        s.assertEqual(len(re.findall(r'`[0-9a-f]{40}`', s.R)), 3); s.assertFalse([p for p in re.findall(r'\]\(([^)#]+)\)', s.R) if not (HERE/p).exists()]); s.assertFalse(re.search(r'Users|gmail|WORLD_BACKUPS', s.R+json.dumps(s.B)))
class Production(unittest.TestCase):
    def test_status_is_production_without_any_permission_to_build(s):
        q = J(HERE/'WORLD-STATUS.json'); r = (HERE/'PRODUCTION-WORLD-STATUS.md').read_text(encoding='utf-8'); s.assertEqual((q['status'], q['construction_allowed'], q['terrain_changes_allowed'], q['proposed_terrain_applied'], q['jingren_gong_coordinate']['status']), ('PRODUCTION_WORLD', False, False, False, 'ACCEPTED'))
        s.assertEqual((q['fingerprint_when_approved'], q['backup_sha256']), (REC['fingerprint'], REC['backup']['sha256'])); [s.assertIn(x, r) for x in (REC['fingerprint']['sha256'], REC['backup']['sha256'], str(C['seed']), 'ADR-018', 'Belum diizinkan')]; s.assertFalse([p for p in re.findall(r'\]\(([^)#]+)\)', r) if not (HERE/p).exists()]); s.assertFalse(re.search(r'Users|gmail|WORLD_BACKUPS', r))
class Permission(unittest.TestCase):
    P = J(HERE/'CONSTRUCTION-PERMISSION.json'); M = J(HERE.parent/'08_DATA/FORBIDDEN_CITY_PLACEMENT_MANIFEST.json'); T = J(ROOT/'mod-java/QA/acceptance/production/rehearsal.json'); R = (HERE/'JINGREN-GONG-CONSTRUCTION-PERMISSION-REQUEST.md').read_text(encoding='utf-8')
    def test_nothing_is_granted_without_the_words_of_the_owner(s): p = s.P; s.assertEqual(p['status'] == 'GRANTED', J(HERE/'WORLD-STATUS.json')['construction_allowed']); s.assertEqual(p['granted'], bool(p['granted_by'] and p['granted_on'] and p['owner_words'])); s.assertEqual(p['granted'], p['status'] in ('GRANTED', 'USED')); s.assertTrue(p['one_attempt'] and 'Never continue' in p['on_failure'])
    def test_scope_is_the_approved_place_and_blueprint(s):
        q, = s.M['placements']; a, e, c = q['anchor'], q['area'], s.P['scope']; b = J(HERE.parent/'09_BLUEPRINTS/JINGREN_GONG/jingren_gong.voxels.json'); s.assertEqual((c['x'], c['z'], c['width_x'], c['length_z'], c['structure_id'], c['blueprint_sha256']), (a['x'], a['z'], 79, 95, q['structure_id'], b['sha256_expected'])); s.assertEqual((q['status'], q['decision'], q['geometry_revision'], a['x'], a['z']), ('ACCEPTED', 'ADR-018', b['geometry_revision'], 24009, -2359))
        s.assertEqual(c['footprint'], {k: e[k] for k in c['footprint']}); s.assertEqual(e['geometric_centre_block'], [(e['x_min']+e['x_max_exclusive']-1)//2, (e['z_min']+e['z_max_exclusive']-1)//2]); s.assertNotEqual(e['geometric_centre_block'], [a['x'], a['z']]); s.assertTrue(all('main hall, not the geometric centre' in x for x in (a['meaning'], c['point_is'], J(HERE/'WORLD-STATUS.json')['jingren_gong_coordinate']['meaning']))); s.assertEqual((e['x_min']+a['in_blueprint'][0], e['z_min']+a['in_blueprint'][1], e['x_max_exclusive']-e['x_min'], e['z_max_exclusive']-e['z_min']), (a['x'], a['z'], e['width_x'], e['length_z'])); k = s.M['capital_to_world']; s.assertEqual((a['capital_local'][0]+k['x'], a['capital_local'][1]+k['z']), (a['x'], a['z'])); d = (ROOT/'docs/decisions/ADR-018-JINGREN-GONG-PLACEMENT.md').read_text(encoding='utf-8'); [s.assertIn(x, d) for x in ('(24009, −2359)', 'X 23970, Z −2407', 'X 24049, Z −2312', 'Tidak diberikan oleh keputusan ini')]
    def test_rehearsal_of_the_production_way_passed(s):
        t = s.T; s.assertTrue(t['passed'] and t['world_unchanged'] and t['restored_from_the_backup']); s.assertEqual((t['world'], t['mod_jar_sha256']), (REC['fingerprint'], s.P['scope']['mod_jar_sha256'])); s.assertEqual(t['success']['permit']['purpose'], 'REHEARSAL')
        f = t['success']['build']['files']; s.assertEqual((f['building_cells_wrong'], f['different_blocks'], f['entities'], f['unusual_changes'], f['world_settings_changed']), (0, 0, 0, [], [])); s.assertGreater(f['building_cells_right'], 40000)
        s.assertEqual(t['outcomes'], dict(success='BUILT', killed='RESTORED', foreign_block='UNTOUCHED', wrong_result='RESTORED')); s.assertTrue(all(t[k]['locked_again'] for k in ('killed', 'foreign_block', 'wrong_result')) and t['second_attempt']); s.assertNotIn('rollback', t['foreign_block']); s.assertTrue(t['foreign_block']['rollback_unsafe_because'])
        for k in ('killed', 'wrong_result'): f = t[k]['rollback']['files']; s.assertEqual((f['different_blocks'], f['block_entities'], f['entities'], f['unusual_changes']), (0, 0, 0, []), k)
        f = t['rollback_without_permit']['files']; s.assertEqual((f['different_blocks'], f['block_entities'], f['unusual_changes']), (0, 0, [])); q = J(ROOT/'mod-java/QA/acceptance/production/built/production/report.json'); s.assertEqual(len(q['refusals']), 10); s.assertTrue(all(x['refused'] for x in q['refusals']) and q['game_rules_unchanged']); s.assertFalse(J(ROOT/'mod-java/QA/acceptance/production/rollback/rollback/report.json')['permit_present'])
    def test_request_quotes_the_records(s): [s.assertIn(x, s.R) for x in (REC['fingerprint']['sha256'], REC['backup']['sha256'], s.P['scope']['mod_jar_sha256'], s.P['scope']['blueprint_sha256'], '(24009, −2359)', dot(s.T['success']['build']['files']['building_cells_right']))]; s.assertFalse([p for p in re.findall(r'\]\(([^)#]+)\)', s.R) if not (HERE/p).exists()]); s.assertFalse(re.search(r'Users|gmail|WORLD_BACKUPS', s.R+json.dumps(s.T)+json.dumps(s.P)))
class Terrain(unittest.TestCase):
    def test_files_are_current(s):
        with tempfile.TemporaryDirectory() as d:
            t.write(d); [s.assertEqual((Path(d)/f).read_text(encoding='utf-8'), (HERE/f).read_text(encoding='utf-8'), f) for f in ('TERRAIN_PLAN.json', 'TERRAIN-PLAN-MAP.svg')]
        s.assertFalse(J(HERE/'TERRAIN_PLAN.json')['applied_to_world'])
    def test_envelope_is_the_canonical_one(s):
        L = J(ROOT/'WORLD_LAYOUT_MASTER.json')['regions']
        for k, e in C['java_envelopes'].items(): s.assertEqual(e, {q: L[k]['java_envelope'][q] for q in e})
        e = t.ENVELOPE; s.assertEqual((e[2]-e[0], e[3]-e[1]), (10000, 30000))
    def test_canonical_water_is_copied_exactly(s):
        r = next(q for q in t.INFRA['waterways'] if q['id'] == 'qing:water/east_river_corridor'); f = next(q for q in t.F if q['id'] == r['id']); s.assertEqual((f['points'], f['width'], f['water_y'], f['bed_y'], f['status']), ([[p['x'], p['z']] for p in r['polyline']], 31, 62, 56, 'CANONICAL')); s.assertEqual({q['id'] for q in t.F if q['status'] == 'CANONICAL'}, {'qing:water/east_river_corridor', 'qing:canal/east_garden_loop'})
    def test_columns(s):
        c = t.column; s.assertEqual((c(24009, -2359)['feature'], c(23878, -1967)['ground']), ('baseline', 64)); s.assertEqual((c(26150, -2200)['water'], c(26150, -2200)['ground']), (62, 56)); s.assertEqual(c(23200, -1967)['feature'], 'qing:water/tongzihe'); s.assertEqual(max(c(x+t.DX, z+t.DZ)['ground'] for x, z in t.HILL), 82); s.assertEqual(sum(t.HILL.values()), 144334)
    def test_site_stays_flat_and_dry(s): s.assertEqual({(q['ground'], q['water']) for x in range(23970, 24049, 6) for z in range(-2407, -2312, 6) for q in [t.column(x, z)]}, {(64, None)})
    def test_lowland_limits(s):
        R = t.RULES
        for x0, z0 in ((19000, 7000), (28000, -14000), (20800, -9000), (26400, 5200)):
            h = {(a, b): t.Y+t.swell(x0+a, z0+b) for a in range(0, 512, 8) for b in range(0, 512, 8)}; s.assertTrue(R['ordinary_ground_y_min'] <= min(h.values()) and max(h.values()) <= R['ordinary_ground_y_max']); s.assertLessEqual(max(h.values())-min(h.values()), R['maximum_natural_relief_in_512_block_window'])
            for a in range(0, 384, 64): w = [v for (p, q), v in h.items() if a <= p < a+128 and a <= q < a+128]; s.assertLessEqual(max(w)-min(w), R['maximum_natural_relief_in_128_block_window'])
        s.assertEqual({t.swell(x, z) for x in range(21500, 26500, 500) for z in range(-5000, 5000, 500)}, {0})
    def test_counts_and_links_in_the_report(s):
        n = lambda k, st: sum(q['kind'] == k and q['status'] == st for q in t.F); s.assertIn(f"{n('lake', 'PROPOSED')} danau dan kolam, {n('canal', 'PROPOSED')} saluran", REP); s.assertFalse([p for p in re.findall(r'\]\(([^)#]+)\)', REP) if not (HERE/p).exists()]); s.assertIn('KANDIDAT', REP)
if __name__ == '__main__': unittest.main()
