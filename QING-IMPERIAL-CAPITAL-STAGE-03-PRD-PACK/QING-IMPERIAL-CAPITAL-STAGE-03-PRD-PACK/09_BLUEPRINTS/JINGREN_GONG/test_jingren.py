#!/usr/bin/env python3
"""Validation of the Jingren Gong blueprint. Rebuilds the model and compares it with every file in this folder; reads only, writes only to a temporary folder. The real Minecraft classes are checked separately (minecraft_check/RESULT.json)."""
import collections, csv, gzip, hashlib, json, re, struct, tempfile, unittest
from pathlib import Path
import custom_blocks as cb, palace_blocks as pb, jg_checks as k, jg_site, jingren_model as m, jingren_outputs as o
from jg_blocks import *
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[3]; V = m.build(); C = k.cells(); L = k.lightmap(C); P = k.surfaces(C); D = k.distances(P, (39, 94, 65)); BP = json.loads((HERE/'jingren_gong.voxels.json').read_text(encoding='utf-8')); MC = json.loads((HERE/'minecraft_check/RESULT.json').read_text(encoding='utf-8')); DOC = (HERE/'JINGREN-GONG-BLUEPRINT.md').read_text(encoding='utf-8')
rd = lambda f: list(csv.DictReader((HERE/f).read_text(encoding='utf-8-sig').splitlines())); dot = lambda v: f'{int(v):,}'.replace(',', '.')
def read_nbt(b):
    b = gzip.decompress(b); i = 0
    def take(f): nonlocal i; n = struct.calcsize('>'+f); r = struct.unpack('>'+f, b[i:i+n]); i += n; return r[0]
    def s(): nonlocal i; n = take('H'); r = b[i:i+n].decode(); i += n; return r
    def val(t):
        if t in (1, 3): return take({1: 'b', 3: 'i'}[t])
        if t == 8: return s()
        if t == 9: q, n = take('b'), take('i'); return [val(q) for _ in range(n)]
        d = {}
        while (q := take('b')): name = s(); d[name] = val(q)
        return d
    take('b'); s(); return val(10)
class Files(unittest.TestCase):
    def test_voxel_file_equals_the_model(s):
        got = {(x+i, int(y), z): (BP['palette'][p], BP['part_order'][q], f) for y, r in BP['layers'].items() for z, x, n, p, q, f in r for i in range(n)}; s.assertEqual(got, V); s.assertEqual(BP['sha256_expected'], o.digest(o.expected())); s.assertEqual(BP['block_count'], len(C))
    def test_structure_files_rebuild_every_cell(s):
        got = {}; tx, tz = m.TILE
        for r in rd('BATCHES.csv'):
            t = read_nbt((HERE/'nbt'/r['file']).read_bytes()); s.assertEqual(t['DataVersion'], 3955); pal = [q['Name']+('['+','.join(f'{a}={b}' for a, b in sorted(q['Properties'].items()))+']' if 'Properties' in q else '') for q in t['palette']]
            for b in t['blocks']: p = (b['pos'][0]+int(r['x0'])-tx, b['pos'][1]+int(r['y0']), b['pos'][2]+int(r['z0'])-tz); s.assertNotIn(p, got); got[p] = pal[b['state']]
            s.assertEqual(hashlib.sha256(gzip.decompress((HERE/'nbt'/r['file']).read_bytes())).hexdigest(), r['sha256_uncompressed']); s.assertLessEqual(max(t['size'][0], t['size'][2]), 16)
        s.assertEqual(got, o.expected())
    def test_tables_are_current(s):
        with tempfile.TemporaryDirectory() as t:
            o.tables(Path(t)); n = 0
            for f in Path(t).rglob('*'):
                if f.is_file(): g = lambda q: q.read_bytes().replace(b'\r\n', b'\n') if q.suffix != '.nbt' else q.read_bytes(); s.assertEqual(g(f), g(HERE/f.relative_to(t)), f.name); n += 1
            s.assertEqual(n, 43)
    def test_palace_block_files_are_current(s):
        with tempfile.TemporaryDirectory() as d:
            pb.write(d); new = {f.relative_to(d) for f in Path(d).rglob('*') if f.is_file()}; s.assertEqual(new, {f.relative_to(HERE/'palace_blocks') for f in (HERE/'palace_blocks').rglob('*') if f.is_file()})
            from PIL import Image
            for f in new: a, b = Path(d)/f, HERE/'palace_blocks'/f; s.assertEqual(Image.open(a).convert('RGBA').tobytes(), Image.open(b).convert('RGBA').tobytes(), f) if f.suffix == '.png' else s.assertEqual(a.read_text(encoding='utf-8'), b.read_text(encoding='utf-8'), f)
    def test_custom_block_files_are_current(s):
        with tempfile.TemporaryDirectory() as t:
            cb.write(t)
            for f in Path(t).rglob('*.json'): s.assertEqual(f.read_text(encoding='utf-8'), (HERE/'custom_blocks'/f.relative_to(t)).read_text(encoding='utf-8'), f.name)
            from PIL import Image
            for f in Path(t).rglob('*.png'): s.assertEqual(Image.open(f).tobytes(), Image.open(HERE/'custom_blocks'/f.relative_to(t)).convert('RGB').tobytes(), f.name)
class Geometry(unittest.TestCase):
    def test_owner_decisions(s):
        s.assertEqual((m.SIZE, m.TILE), ((79, 95), (24, 16))); s.assertTrue(all(0 <= x < 79 and 3 <= z < 95 for x, y, z in V)); s.assertTrue(all(h.floor >= 65 for h in m.H.values())); s.assertEqual({q[0].split('[')[0] for p, q in V.items() if p[1] == 64 and q[1] == 'court'}, {'minecraft:stone_bricks', 'minecraft:polished_andesite'}); s.assertEqual(BP['frame']['rotation'], 'GRID')
    def test_depth_limit(s): s.assertGreaterEqual(min(p[1] for p in V), 57); s.assertEqual(max(p[1] for p in V), 85)
    def test_no_building_cuts_another(s): s.assertEqual({(a, b) for _, a, b, *_ in m.CLASH}, {('court', 'drain'), ('wall', 'drain')}); s.assertEqual(m.CUTS, [])
    def test_mirror_symmetry(s):
        """Halls, walls and roofs are symmetric about X 39, apart from furniture, the well and the lamps."""
        shape = lambda p: p in V and V[p][2] < 6 and V[p][1] not in ('well', 'court'); d = [p for p in V if shape(p) and not (78-p[0], p[1], p[2]) in V]; s.assertEqual(d, [])
    def test_modules_and_openings(s):
        s.assertEqual({b-a for h in ('main', 'rear') for a, b in zip(m.H[h].cols, m.H[h].cols[1:])}, {8}); q = {(a[0], a[1], a[6], a[7]) for a in m.OPENINGS if a[1] in ('pintu', 'gerbang')}; s.assertIn(('main', 'pintu', 5, 4), q); s.assertIn(('gate', 'gerbang', 5, 5), q); s.assertTrue(all(w >= 3 and h >= 3 for _, _, w, h in q))
    def test_fits_between_the_neighbours(s): n = jg_site.neighbours(); s.assertEqual(sum(q[1] for q in n), 0); s.assertEqual([(q[0], q[2]) for q in n if q[2]], [('承干门', 12)]); s.assertEqual((o.WX, o.WZ), (o.LX+21500, o.LZ-5000))
    def test_roofs_follow_the_map(s): d = jg_site.deviation(); s.assertEqual(len(d), 14); s.assertEqual(max(d.values()), 2.5)
    def test_grid_place_matches_the_readiness_audit(s): q = next(r for r in csv.DictReader((HERE.parents[1]/'16_FORBIDDEN_CITY_READINESS/BUILDING_STATUS.csv').read_text(encoding='utf-8-sig').splitlines()) if r['id'] == o.ID); s.assertEqual((int(q['local_x']), int(q['local_z'])), o.HALL_LOCAL); s.assertEqual((int(q['world_x']), int(q['world_z'])), o.HALL_WORLD)
class Structure(unittest.TestCase):
    def test_nothing_floats(s): s.assertEqual(k.floating(C), []); s.assertEqual(k.hanging(C), [])
    def test_roof_is_carried(s): s.assertLessEqual(max(k.spans(C).values()), 3)
    def test_roofs_have_no_holes(s):
        """Looking straight down, every column inside a body ends in a roof tile, except the open eye of the well pavilion."""
        top = {}
        for x, y, z in C: top[x, z] = max(y, top.get((x, z), 0))
        for h in m.H.values():
            for a in range(h.L):
                for b in range(-h.W, h.W+1): x, z = h.xz(a, b); s.assertIn('yellow_glazed', C[x, top[x, z], z], (h.id, x, z))
        s.assertIn('water', C[21, 62, 34])
    def test_rooms_are_closed(s):
        """No room touches the open sky, and its walls leak only through the listed openings."""
        for r in m.ROOMS[:-1]:
            for x in range(r[2], r[4]):
                for z in range(r[3], r[5]): s.assertTrue(any((x, y, z) in C and 'yellow_glazed' in C[x, y, z] for y in range(70, 86)), r[0])
    def test_drains_reach_the_outside(s):
        for x, z0 in ((3, 11), (75, 11), (17, 24), (61, 24)): s.assertTrue(all('stone_brick_slab' in C[x, 64, z] and (x, 63, z) in C for z in range(z0, 95)), x)
        for x in (3, 17, 61, 75): s.assertEqual(split(C[x, 64, 94])[1]['type'], 'bottom')
    def test_well(s): s.assertTrue(all('minecraft:water[' in C[21, y, 34] for y in (60, 61, 62))); s.assertIn((21, 67, 33), C); s.assertTrue(all((21+a, y, 34+b) in C for y in range(59, 67) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))); s.assertIn((21, 59, 34), C)
class Use(unittest.TestCase):
    def test_every_room_is_reached_and_lit(s):
        for r in o.rooms(): s.assertGreater(r[6], 15, r[0]); s.assertGreaterEqual(r[8], 4, r[0]); s.assertGreaterEqual(r[9], 4, r[0])
    def test_no_dark_floor(s): s.assertEqual(k.dark(C, L), [])
    def test_routes_and_anchors(s):
        for a in o.ANCHORS:
            q = o.stand(P, a[3], a[4], a[5]); s.assertIn(q, D, a[0])
            if a[2][:2] in ('MH', 'RH', 'SD', 'SB', 'KU', 'KS', 'KB', 'GB'): r = next(r for r in m.ROOMS if r[0] == a[2]); s.assertTrue(r[2] <= a[3] < r[4] and r[3] <= a[5] < r[5], a[0])
        s.assertTrue(all(r[4] for r in o.routes())); s.assertEqual(len(o.routes()), 10)
    def test_characters_exist(s): have = {json.loads(p.read_text(encoding='utf-8'))['character_id'] for p in ROOT.glob('CHARACTER_PRODUCTION/CHARACTERS/*/*/metadata.json')}; s.assertLessEqual({a[1] for a in o.ANCHORS}, have)
    def test_gate_is_the_only_way_in(s):
        """Without the gate passage nobody can walk from the south edge or the north lane into the courts."""
        Q = {n: t for n, t in P.items() if not (37 <= n[0] <= 41 and 89 <= n[1] <= 93)}; E = k.distances(Q, (39, 88, 65)); s.assertGreater(len(E), 3000); s.assertFalse([n for n in E if n[1] < 10 or n[1] > 93])
class Blocks(unittest.TestCase):
    def test_vanilla_states_are_valid(s):
        for t in {v[0] for v in V.values()}:
            n, p = split(t)
            if n.startswith('minecraft:'): f = k.FACTS[n]['properties']; s.assertEqual(set(p), set(f), n); s.assertTrue(all(p[a] in f[a] for a in p), t)
    def test_custom_states_follow_the_specification(s):
        used = {v[0] for v in V.values() if 'yellow_glazed' in v[0]}; s.assertEqual({split(t)[0].split('yellow_glazed_')[1] for t in used}, set(cb.SPEC))
        for t in used: n, p = split(t); q = cb.SPEC[n.split('yellow_glazed_')[1]][3]; s.assertEqual(set(p), set(q)); s.assertTrue(all(p[a] in q[a] for a in p), t)
    def test_every_used_state_has_a_model(s):
        A = HERE/'custom_blocks/assets/empires'
        for t in {v[0] for v in V.values() if 'yellow_glazed' in v[0]}:
            n, p = split(t); v = json.loads((A/f'blockstates/{n[8:]}.json').read_text())['variants']; hit = [x for key, x in v.items() if all(p[a.split('=')[0]] == a.split('=')[1] for a in key.split(','))]; s.assertEqual(len(hit), 1, t); d = json.loads((A/f'models/block/{hit[0]["model"].split("/")[1]}.json').read_text())
            for x in d['textures'].values(): s.assertTrue((A/f'textures/block/{x.split("/")[1]}.png').exists(), x)
            for e in d.get('elements', []): s.assertTrue(all(-16 <= c <= 32 for c in e['from']+e['to'])); s.assertTrue(all(0 <= c <= 16 for f in e['faces'].values() for c in f['uv']))
    def test_palace_models_are_sound(s):
        """Limits of the Minecraft model format and a texture for every face, for every state of every block. Only the panels of a door that stands open are invisible."""
        for n, c in [(n, c) for n in pb.DEF for c in pb.combos(n)]:
            suffix, b = pb.look(n, c); m = pb.model(n, b); s.assertEqual('elements' in m, suffix != '_away', (n, c))
            if suffix == '_away': s.assertEqual(pb.use(n), 'door'); continue
            for e in m['elements']: s.assertTrue(all(-16 <= c <= 32 for c in e['from']+e['to']) and all(a < b for a, b in zip(e['from'], e['to'])), n); s.assertTrue(all(0 <= c <= 16 for f in e['faces'].values() for c in f['uv']), n); s.assertTrue(all(f['texture'][1:] in m['textures'] for f in e['faces'].values()), n)
            s.assertTrue(all(0 <= q <= 16 for b in pb.shape(n) for q in b) and pb.shape(n), n)
    def test_palace_states_follow_the_specification(s):
        """Every placed block has exactly the properties of its use, the family file tells the mod the same, and each state finds one model."""
        fam = json.loads((HERE/'palace_blocks/data/empires/palace_blocks.json').read_text(encoding='utf-8'))['blocks']; s.assertEqual({n: q['use'] for n, q in fam.items()}, {n: q.get('use', '') for n, q in pb.DEF.items()})
        for t in {v[0] for v in V.values() if palace(v[0])}: n, p = split(t); q = pb.states(n[8:]); s.assertEqual(set(p), set(q) | {'facing'}, t); s.assertTrue(all(p[a] in q[a][1] for a in q), t)
        for n in pb.DEF:
            v = json.loads((HERE/f'palace_blocks/assets/empires/blockstates/{n}.json').read_text(encoding='utf-8'))['variants']
            for c in pb.combos(n):
                for f in pb.ROT: p = dict(c, facing=f); s.assertEqual(sum(all(p[a.split('=')[0]] == a.split('=')[1] for a in key.split(',')) for key in v), 1, (n, p))
    def test_everything_in_the_rooms_can_be_used(s):
        """Only parts of the building itself, and the back of the bed canopy, have no use."""
        s.assertEqual({n for n in pb.DEF if not pb.use(n)}, {'palace_door_skirt', 'lacquer_panel', 'palace_column', 'palace_column_top', 'column_base', 'beam_dragon', 'beam_dragon_end', 'beam_phoenix', 'beam_whirl', 'beam_whirl_end', 'dougong', 'eave_rafters', 'dragon_ceiling', 'hall_wall', 'hall_wall_border', 'hall_wall_base', 'palace_floor', 'marble_relief', 'marble_cloud', 'bed_canopy_rear'})
    def test_beds_are_whole(s):
        """Every bed has both halves, the head one block further the way the bed looks, as in Minecraft."""
        half = {p: split(v[0]) for p, v in V.items() if palace(v[0]) and pb.use(split(v[0])[0][8:]) == 'bed'}; go = dict(north=(0, -1), south=(0, 1), west=(-1, 0), east=(1, 0)); s.assertGreaterEqual(len(half), 16)
        for (x, y, z), (n, p) in half.items(): d = 1 if p['part'] == 'foot' else -1; a, b = go[p['facing']]; s.assertEqual(half.get((x+a*d, y, z+b*d)), (n, dict(p, part='head' if d == 1 else 'foot')), (x, y, z))
    def test_all_palace_blocks_are_used(s): used = {split(v[0])[0][8:] for v in V.values() if palace(v[0])}; s.assertEqual(set(pb.DEF)-used, set())
    def test_furniture_stands_or_hangs(s): s.assertEqual(k.hanging(C), [])
    def test_every_room_is_furnished(s):
        for r in m.ROOMS[:-1]: kinds = {split(C[p])[0] for p in C if r[2] <= p[0] < r[4] and r[3] <= p[2] < r[5] and 65 < p[1] < 70 and palace(C[p]) and not palace(C[p])['full']}; s.assertGreaterEqual(len(kinds), 7, r[0])
    def test_stairs_keep_their_corners(s): s.assertEqual(fix_stairs(dict(V)), 0)
    def test_mod_uses_this_blueprint(s):
        """The mod registers the whole family and takes files and resources from this folder, so there is no second copy that could differ."""
        j = (ROOT/'mod-java/src/main/java/empires/lostworld/registry/GlazedRoofBlocks.java').read_text(encoding='utf-8'); s.assertEqual(re.findall(r'FAMILY\.put\("(\w+)"', j), list(cb.SPEC)); g = (ROOT/'mod-java/build.gradle').read_text(encoding='utf-8'); s.assertIn('09_BLUEPRINTS/JINGREN_GONG', g); s.assertIn('$blueprint/custom_blocks', g); s.assertFalse(list((ROOT/'mod-java/src').rglob('yellow_glazed*')))
        s.assertIn('$blueprint/palace_blocks', g)
        for add in (json.loads((HERE/d/'LANG_ADDITIONS.json').read_text(encoding='utf-8')) for d in ('custom_blocks', 'palace_blocks')):
          for k in add: s.assertLessEqual(set(add[k].items()), set(json.loads((ROOT/f'mod-java/src/main/resources/assets/empires/lang/{k}.json').read_text(encoding='utf-8')).items()))
class Minecraft(unittest.TestCase):
    """The stored result of the real 1.21.1 classes must belong to this version of the blueprint."""
    def test_result(s):
        s.assertEqual((MC['palette_states_rejected'], MC['stairs_with_wrong_corner'], MC['blocks_that_would_break_off'], MC['blocks_not_checkable'], MC['notes']), (0, 0, 0, 0, [])); s.assertTrue(MC['matches_voxel_blueprint'] and MC['control_missing_support_is_detected'] and MC['control_wrong_corner_is_detected']); s.assertEqual((MC['palette_states'], MC['cells'], MC['structure_files_loaded'], MC['blueprint_sha256']), (len(BP['palette']), len(o.expected()), len(rd('BATCHES.csv')), BP['sha256_expected']))
    def test_monster_floor_rule_is_the_games(s): f = k.spawn_floors(C); s.assertEqual((len(f), hashlib.sha256(''.join(f'{x},{y},{z}\n' for x, y, z in f).encode()).hexdigest()), (MC['floors_where_monsters_can_stand'], MC['floors_sha256']))
    def test_palace_family_is_registered(s): s.assertEqual((MC['palace_blocks'], MC['palace_block_states']), (len(pb.DEF), sum(4*len(pb.combos(n)) for n in pb.DEF)))
    def test_custom_state_counts(s): import math; s.assertEqual(MC['custom_block_states'], {f'empires:yellow_glazed_{n}': math.prod(len(v) for v in q[3].values()) for n, q in cb.SPEC.items()})
class ToolReport(unittest.TestCase):
    """The figures in the tool report are those of the stored in-game results."""
    A = ROOT/'mod-java/QA/acceptance'; REP = (HERE/'JINGREN-GONG-CONSTRUCTION-TOOL-REPORT.md').read_text(encoding='utf-8'); R = json.loads((A/'construct/report.json').read_text(encoding='utf-8')); K = json.loads((A/'crash2/report.json').read_text(encoding='utf-8'))
    def test_results(s):
        s.assertEqual((s.R['models']['problems'], s.R['models']['roof_tile_states'], s.R['models']['states_checked']), ([], 192, 897)); s.assertEqual(s.R['models']['palace_blocks'], len(pb.DEF)); s.assertTrue(s.R['preview']['server_world_unchanged'] and s.R['after_reopening']['same_as_blueprint'] and s.R['rollback']['site_exactly_as_before']); s.assertTrue(s.K['resumed']['same_as_blueprint'] and s.K['site_exactly_as_before_the_crash'])
        s.assertEqual((s.R['placement']['tool']['blocks_changed'], s.K['found_after_crash']['units_in_journal'], s.K['resumed']['units_redone']), (40183, 367, 42)); [s.assertIn(t, s.REP) for t in ('40.183', '367 langkah', '42 di antaranya', dot(len(C)))]
    def test_every_piece_answers_a_real_player(s):
        """A survival player in the release jar clicked every kind that hangs within reach, slept, and saw themself in the mirror."""
        p = json.loads((s.A/'palace/report.json').read_text(encoding='utf-8')); u = p['one_click_on_every_kind']; s.assertNotIn('error', p); s.assertEqual((u['no_answer'], u['no_place_to_stand'], u['not_in_this_building'], u['too_high_for_a_hand']), ([], [], [], ['board_jing'])); s.assertEqual(set(u['answers']), {n for n in pb.DEF if pb.use(n)}-{'board_jing'}); s.assertTrue(u['building_still_as_in_the_blueprint'] and p['still_the_building_of_the_blueprint'])
        s.assertTrue(all(p['great_bed'][k] for k in ('by_day_sits', 'at_night_sleeps', 'spawn_point_at_the_bed')) and p['mirror']['people_in_the_mirror'] > 0); s.assertEqual((p['light_after_building']['different_on_the_screen'], p['light_at_night']['different_on_the_screen']), (0, 0)); s.assertIn(f"{round(p['fps_in_front_of_the_mirror']['fps'])} FPS di depan cermin", s.REP)
    def test_frame_rates(s):
        for v, n in (('air', 'Seluruh kompleks dari udara'), ('court', 'Halaman depan'), ('hall', 'Aula utama')): s.assertIn(f'| {n} | '+' | '.join(str(round(s.R[f'fps_{v}_{k}_npc']['fps'])) for k in (0, 8, 25))+' |', s.REP)
    def test_pictures_exist_and_place_is_not_in_the_mod(s): [s.assertTrue((HERE/p).exists(), p) for p in re.findall(r'\((\.\./[^)]+)\)', s.REP)]; s.assertFalse([p for p in (ROOT/'mod-java/src').rglob('*.java') if '24009' in p.read_text(encoding='utf-8') or '23970' in p.read_text(encoding='utf-8')])
class Papers(unittest.TestCase):
    def test_materials_add_up(s): r = rd('MATERIALS.csv'); s.assertEqual(sum(int(q['blocks']) for q in r), len(C)); s.assertTrue(all(sum(int(q[f'phase_{i}']) for i in m.PHASES) == int(q['blocks']) for q in r)); [s.assertIn(t, DOC) for t in (dot(len(C)), dot(sum(int(q['blocks']) for q in r if q['kind'] == 'kustom')), f'{len(r)} jenis')]
    def test_phases_in_document(s): c = collections.Counter(V[p][2] for p in C); [s.assertIn(f'| {i} | {m.PHASES[i]} | {dot(c[i])} |', DOC) for i in m.PHASES]
    def test_drawings_exist(s): [s.assertTrue((HERE/'drawings'/f).exists(), f) for f in re.findall(r'\(drawings/([^)]+)\)', DOC)]; s.assertGreaterEqual(len({f for f in re.findall(r'\(drawings/([^)]+)\)', DOC)}), 21)
    def test_facts_and_assumptions_are_kept_apart(s): e = rd('EVIDENCE.csv'); s.assertEqual({q['class'] for q in e}, {'SUMBER_SEKUNDER', 'DATA_PETA', 'KEPUTUSAN_PEMILIK', 'ASUMSI_DESAIN', 'BELUM_DIKETAHUI'}); s.assertTrue(all(q['basis'] for q in e)); s.assertFalse([q for q in e if q['class'] == 'SUMBER_SEKUNDER' and q['verified'] != 'belum']); s.assertIn('sumber primer', DOC); s.assertIn('dibangun di dunia produksi pada tanggal yang sama', DOC); s.assertEqual(json.loads((HERE.parents[1]/'17_MAIN_WORLD/WORLD-STATUS.json').read_text(encoding='utf-8'))['buildings'][0]['geometry_revision'], o.REV)
if __name__ == '__main__': unittest.main()
