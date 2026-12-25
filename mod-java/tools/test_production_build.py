#!/usr/bin/env python3
"""The construction tool in a world where something already stands: it finds every kind of mistake, protects the older building, and nothing opens the lock without the owner.
Uses small worlds made here, with a small house of 24 x 24 as blueprint; never a real world."""
import copy, gzip, io, json, os, struct, sys, tempfile, unittest, zlib
from contextlib import redirect_stdout
from unittest import mock
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import buildings as bd, compare_worlds as cw, production_build as pb, recheck_building as rc, site_check as sc, world_files as wf
# ---------------------------------------------------------------- a small house: three rows are left to the neighbour, a paved court, walls, a chest and a roof
def house():
    c = {}
    for x in range(24):
        for z in range(3, 24):
            c[x, 64, z] = "minecraft:stone_bricks"
            if x in (0, 23) or z in (5, 23) and not (z == 23 and 10 <= x <= 13): [c.__setitem__((x, y, z), "minecraft:red_terracotta") for y in (65, 66)]
            if z >= 5: c[x, 67, z] = "minecraft:dark_oak_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]"
    c[5, 65, 10] = "minecraft:chest[facing=south,type=single,waterlogged=false]"; return c
CELLS = house(); PAL = sorted(set(CELLS.values())); LAYERS = {}
for (x, y, z), s in sorted(CELLS.items()): LAYERS.setdefault(str(y), []).append([z, x, 1, PAL.index(s), 0, 1])
HOUSE = dict(structure_id="test:house", geometry_revision=1, sha256_expected="5"*64, block_count=len(CELLS), bounds=dict(x=[0, 24], y=[62, 70], z=[0, 24]), rules=dict(reserved_cells="z 0..2"), palette=PAL, layers=LAYERS)
def place(id_, x, z, status="ACCEPTED", **k): return bd.Building(dict(structure_id=id_, name=id_, status=status, blueprint=id_, geometry_revision=1, blueprint_sha256="5"*64, anchor=dict(x=x+12, z=z+12, in_blueprint=[12, 12]), area=dict(x_min=x, x_max_exclusive=x+24, z_min=z, z_max_exclusive=z+24, width_x=24, length_z=24), court_y=64, rotation="NONE", entrances=[dict(in_blueprint=[12, 24], faces="south")], **k))
OLD, NEW = place("test:old", 24000, -2400), place("test:new", 24029, -2400)          # five blocks apart, and in one chunk with each other
# ---------------------------------------------------------------- small worlds
def tag(v):
    if isinstance(v, bool): return 1, struct.pack(">b", v)
    if isinstance(v, int): return 3, struct.pack(">i", v)
    if isinstance(v, float): return 6, struct.pack(">d", v)
    if isinstance(v, str): b = v.encode(); return 8, struct.pack(">H", len(b))+b
    if isinstance(v, np.ndarray): t, f = {"uint64": (12, ">u8"), "int32": (11, ">i4")}[str(v.dtype)]; return t, struct.pack(">i", len(v))+v.astype(f).tobytes()
    if isinstance(v, list): q = [tag(e) for e in v]; return 9, struct.pack(">bi", q[0][0] if q else 0, len(q))+b"".join(e[1] for e in q)
    return 10, b"".join(struct.pack(">bH", t, len(k))+k.encode()+b for k, e in v.items() for t, b in [tag(e)])+b"\0"
def root(v): return b"\x0a\0\0"+tag(v)[1]
def full(s): n, _, p = s.partition("["); return {"Name": n, **({"Properties": dict(q.split("=") for q in p[:-1].split(","))} if p else {})}
def text(q): return q[0]+("["+",".join(f"{k}={v}" for k, v in q[1].items())+"]" if q[1] else "")
def column(y): return "minecraft:grass_block[snowy=false]" if y == 64 else "minecraft:dirt" if y > 54 else "minecraft:stone" if y >= 0 else "minecraft:deepslate[axis=y]" if y > -64 else "minecraft:bedrock"
def region(folder, kind, data):
    os.makedirs(os.path.join(folder, kind), exist_ok=True); files = {}
    for (cx, cz), d in data.items(): files.setdefault((cx >> 5, cz >> 5), []).append((cx & 31, cz & 31, zlib.compress(root(d), 1)))
    for (rx, rz), cs in files.items():
        head, body = bytearray(8192), b""
        for x, z, d in cs: d = struct.pack(">IB", len(d)+1, 2)+d; d += b"\0"*(-len(d) % 4096); struct.pack_into(">I", head, (z*32+x)*4, (2+len(body)//4096) << 8 | len(d)//4096); body += d
        open(os.path.join(folder, kind, f"r.{rx}.{rz}.mca"), "wb").write(bytes(head)+body)
CHUNKS = [(x, z) for x in range(1499, 1505) for z in range(-151, -147)]; EMPTY = [np.array([column(sy*16+y) if sy*16+y <= 64 else "minecraft:air" for y in range(16)], object).repeat(256) for sy in range(-4, 6)]
def world(folder, cells, chests=(), places=CHUNKS, rules=None, creatures=(), records=(), time=1, spawn=0):
    """A flat world with the given blocks. chests are (place, what is in it); records are buildings the world itself knows."""
    by = {}; data = {}
    for (x, y, z), s in cells.items(): by.setdefault((x >> 4, z >> 4, y >> 4), []).append(((y & 15) << 8 | (z & 15) << 4 | x & 15, s))
    for c in places:
        sections = []
        for sy, b in zip(range(-4, 6), EMPTY):
            if (*c, sy) in by: b = b.copy(); [b.__setitem__(i, s) for i, s in by[(*c, sy)]]
            pal, n = np.unique(b.astype(str), return_inverse=True); q = {"palette": [full(str(s)) for s in pal]}
            if len(pal) > 1: bits = max(4, int(np.ceil(np.log2(len(pal))))); per = 64//bits; n = np.concatenate([n, np.zeros(-4096 % per, int)]).reshape(-1, per).astype(np.uint64); q["data"] = np.bitwise_or.reduce(n << (np.arange(per, dtype=np.uint64)*np.uint64(bits)), axis=1)
            sections.append({"Y": sy, "block_states": q})
        data[c] = {"Status": "minecraft:full", "sections": sections, "block_entities": [dict(id="minecraft:chest", x=x, y=y, z=z, Items=inside) for (x, y, z), inside in chests if (x >> 4, z >> 4) == c]}
    region(folder, "region", data); region(folder, "entities", {(int(x) >> 4, int(z) >> 4): {"Entities": [{"UUID": np.array([n, 0, 0, 0], np.int32), "Pos": [float(x), 65.0, float(z)]}]} for n, x, z in creatures})
    layers = [dict(block=b, height=h) for b, h in (("minecraft:bedrock", 1), ("minecraft:deepslate", 63), ("minecraft:stone", 55), ("minecraft:dirt", 9), ("minecraft:grass_block", 1))]
    open(os.path.join(folder, "level.dat"), "wb").write(gzip.compress(root({"Data": {"LevelName": pb.NAME, "Time": time, "SpawnX": spawn, "GameRules": rules or {"doDaylightCycle": "true"}, "WorldGenSettings": {"dimensions": {"minecraft:overworld": {"generator": {"type": "minecraft:flat", "settings": {"layers": layers}}}}}}})))
    for b, state in records: record(folder, b, state)
def record(folder, b, state, damage=False):
    d = os.path.join(folder, "empires_construction", b.id.replace(":", "_")); os.makedirs(d, exist_ok=True); json.dump(dict(id=b.id, state=state, blueprint=b.blueprint, sha256=b.sha, x=b.x, z=b.z, court_y=64, rotation="NONE", dimension="minecraft:overworld"), open(os.path.join(d, "project.json"), "w"))
    names = [column(y) if y <= 64 else "minecraft:air" for y in range(62, 70)]; names[1] = "minecraft:stone" if damage else names[1]; pal = sorted(set(names)); open(os.path.join(d, "backup.nbt"), "wb").write(gzip.compress(root(dict(box=np.array([b.x, 62, b.z, b.x+23, 69, b.z+23], np.int32), palette=[full(s) for s in pal], states=np.array([pal.index(n) for n in names], np.int32).repeat(576), block_entities=[]))))
def built(*bs): return {p: text(q) for b in bs for p, q in b.cells.items()}
def chest(b, *inside): return (b.x+5, 65, b.z+10), [dict(id=i, count=1) for i in inside]
class Small(unittest.TestCase):
    """The records of the project know the old house and nothing else."""
    def setUp(s):
        s.t = tempfile.TemporaryDirectory(); s.addCleanup(s.t.cleanup); real, shape = bd.blueprint, {p: (n["Name"], n.get("Properties", {})) for p, n in ((p, full(q)) for p, q in CELLS.items())}
        for o, n, v in ((bd, "blueprint", lambda q: dict(HOUSE, structure_id=q) if q.startswith("test:") else real(q)), (bd, "shape", lambda q: shape), (bd, "standing", lambda: [OLD]), (bd, "planned", lambda: [OLD, NEW])): m = mock.patch.object(o, n, v); m.start(); s.addCleanup(m.stop)
    def path(s, n): p = os.path.join(s.t.name, n); os.makedirs(p, exist_ok=True); return p
class Comparison(Small):
    def setUp(s): super().setUp(); s.a = s.path("before"); world(s.a, built(OLD), [chest(OLD, "gold")], creatures=[(7, 24010, -2380)], records=[(OLD, "COMPLETE")])
    def look(s, n, change={}, new=True, **k): p = s.path(n); world(p, {**built(OLD, *([NEW] if new else [])), **change}, **{**dict(chests=[chest(OLD, "gold")]+([chest(NEW)] if new else []), creatures=[(7, 24012, -2381)], records=[(OLD, "COMPLETE")]), **k}); return cw.compare(s.a, p, (NEW.cells, NEW.area) if new else None)
    def test_a_world_with_a_building_is_no_mistake(s): r = cw.compare(s.a, s.a); s.assertTrue(r["same_as_original"], r); s.assertEqual((r["block_entities"], r["entities"], r["original_chunks"]), (1, 1, len(CHUNKS)))
    def test_a_second_building_beside_it_is_right(s): r = s.look("good"); s.assertTrue(r["same_as_original"], r); s.assertEqual((r["building_cells_right"], r["building_cells_wrong"], r["different_blocks"]), (len(CELLS), 0, 0)); s.assertEqual({k: v["wrong"] for k, v in bd.reading(s.path("good"), [OLD, NEW]).items()}, {"test:old": 0, "test:new": 0})
    def test_every_mistake_is_found(s):
        x, z = NEW.x, NEW.z; roof = (x+3, 67, z+9)
        for n, c in dict(missing={roof: "minecraft:air"}, turned={roof: "minecraft:dark_oak_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]"}, foreign={roof: "minecraft:stone"}, outside={(x-1, 70, z+9): "minecraft:dirt"}, rows_of_the_neighbour={(x+5, 66, z+1): "minecraft:stone"}, hole={(x-2, 64, z): "minecraft:air"}, dead_grass={(x-1, 64, z+5): "minecraft:dirt"}, old_roof={(OLD.x+3, 67, OLD.z+9): "minecraft:air"}, old_wall={(OLD.x+23, 65, OLD.z+9): "minecraft:stone_bricks"}, old_court={(OLD.x+20, 64, OLD.z+3): "minecraft:grass_block[snowy=false]"}).items(): r = s.look(n, c); s.assertFalse(r["same_as_original"], n); s.assertEqual(r["building_cells_wrong"]+r["different_blocks"], 1, n); s.assertEqual(r["surroundings_as_before"], n in ("missing", "turned", "foreign"), n)
        r = bd.reading(s.path("old_roof"), [OLD, NEW]); s.assertEqual((r["test:old"]["wrong"], r["test:new"]["wrong"]), (1, 0))
    def test_things_creatures_chunks_and_rules_count_as_well(s):
        for n, k in dict(emptied=dict(chests=[chest(OLD), chest(NEW)]), gone=dict(chests=[chest(NEW)]), killed=dict(creatures=[]), another=dict(creatures=[(7, 24012, -2381), (8, 24100, -2381)]), lost=dict(places=CHUNKS[1:])).items(): r = s.look(n, **k); s.assertFalse(r["surroundings_as_before"], n)
        r = s.look("rules", rules={"doDaylightCycle": "false"}); s.assertTrue(r["blocks_as_wanted"]); s.assertEqual((r["world_settings_changed"], r["same_as_original"]), (["GameRules"], False)); r = s.look("more", places=CHUNKS+[(1520, -150)]); s.assertTrue(r["same_as_original"]); s.assertEqual(r["chunks_new"], 1); r = s.look("odd", {(1520*16, 65, -2400): "minecraft:stone"}, places=CHUNKS+[(1520, -150)]); s.assertEqual(r["different_blocks"], 1)
    def test_the_second_reading_counts_every_building(s):
        s.look("two"); r = rc.read(s.path("two"), [OLD, NEW]); s.assertEqual([(q["blocks_right"], q["cells_wrong"]) for q in r["buildings"].values()], [(len(CELLS), 0)]*2); s.assertEqual(r["changed_but_in_no_building"], 0); r = rc.read(s.path("two"), [OLD]); s.assertEqual(r["changed_but_in_no_building"], len(CELLS)); s.look("spoilt", {(OLD.x+3, 67, OLD.z+9): "minecraft:air", (23990, 65, -2390): "minecraft:stone"}); r = rc.read(s.path("spoilt"), [OLD, NEW]); s.assertEqual((r["buildings"]["test:old"]["blocks_right"], r["changed_but_in_no_building"]), (len(CELLS)-1, 1))
class Places(Small):
    def setUp(s): super().setUp(); s.w = s.path("w"); world(s.w, built(OLD), [chest(OLD)])
    def open(s, b, **k): return sc.lines(sc.check(b, s.w, **{**dict(others=[OLD], plans=[]), **k}))
    def test_the_good_place(s): r = sc.check(NEW, s.w, [OLD], []); s.assertEqual((r["ok"], r["lanes"], r["standing"]), (True, {"test:old": 5}, ["test:old"]), r)
    def test_every_bad_place_is_refused_for_its_own_reason(s):
        said = {n: " | ".join(s.open(b)) for n, b in pb.bad_places(place(NEW.id, NEW.x, NEW.z, "SIMULATION"), [OLD])}; s.assertEqual(len(said), 9); s.assertTrue(all(said.values()), said)
        for n, w in {"on top of a standing building": "covers test:old", "one column into a standing building": "in 21 columns", "a lane of only two blocks": "only 2 blocks from test:old", "in front of the gate of a standing building": "south gate of test:old", "its own gate against a standing building": "south gate of test:new", "the court one block higher": "at 65 instead of 64", "outside the palace": "outside the walls", "turned by a quarter": "rotation", "an area of another size": "the blueprint 24 x 24"}.items(): s.assertIn(w, said[n], n)
    def test_rows_left_to_a_neighbour_may_be_used(s): b = place("test:north", OLD.x, OLD.z-21, approved_gaps={"test:old": 0}); s.assertEqual(sorted({z for _, z in b.columns})[-1], OLD.z+2); s.assertEqual([q for q in s.open(b) if "gate" not in q], []); b = place("test:north", OLD.x, OLD.z-20, approved_gaps={"test:old": 0}); s.assertIn("covers test:old", " ".join(s.open(b)))
    def test_a_smaller_lane_needs_a_decision(s): x = OLD.x+24+4; s.assertIn("only 4 blocks", s.open(place("test:new", x, OLD.z))[0]); s.assertEqual(s.open(place("test:new", x, OLD.z, approved_gaps={"test:old": 4})), [])
    def test_planned_buildings_count(s): s.assertIn("which is planned", " ".join(s.open(NEW, plans=[place("test:plan", NEW.x+20, NEW.z)])))
    def test_what_nobody_wrote_down_is_seen(s):
        world(s.w, {**built(OLD), (NEW.x+4, 66, NEW.z+8): "minecraft:oak_planks"}); s.assertIn("1 blocks are in the way", " ".join(s.open(NEW))); world(s.w, {**built(OLD), (NEW.x-1, 64, NEW.z+8): "minecraft:water[level=0]"}); s.assertIn("1 columns are too low", " ".join(s.open(NEW))); world(s.w, {**built(OLD), (NEW.x+2, 65, NEW.z+8): "minecraft:dirt"}); s.assertIn("too high", " ".join(s.open(NEW))); world(s.w, built(OLD), creatures=[(5, NEW.x+3, NEW.z+4)]); s.assertIn("creatures", " ".join(s.open(NEW))); s.assertIn("blocks are in the way", " ".join(s.open(OLD, others=[])))
    def test_the_real_records(s): mock.patch.stopall(); b, = bd.standing(); s.assertEqual((b.id, b.box, len(b.columns), b.entrances()), ("qing:forbidden_city/inner/jingrengong", (23970, -2404, 24049, -2312), 79*92, [(24009, -2312, "south")])); s.assertEqual(sum(q[0] != "minecraft:air" for q in b.cells.values()), 40197); s.assertEqual(sc.coordinates(b), [])
class Permitted(Small):
    def setUp(s):
        super().setUp(); s.home = s.path("home"); s.w = pb.at(s.home); os.makedirs(s.w); s.base = dict(chests=[chest(OLD, "gold")], records=[(OLD, "COMPLETE")]); world(s.w, built(OLD), **s.base); s.jar = os.path.join(s.home, "mod.jar"); open(s.jar, "wb").write(b"mod"); m = mock.patch.object(pb, "jar", lambda: [s.jar]); m.start(); s.addCleanup(m.stop)
        s.yes = dict(status="GRANTED", granted=True, granted_by="owner", granted_on="day", owner_words="yes", scope=dict(structure_id=NEW.id, x=NEW.x+12, z=NEW.z+12, blueprint_sha256=NEW.sha, mod_jar_sha256=pb.sha(s.jar))); s.file = os.path.join(s.w, "empires_construction", pb.PERMIT)
    def ready(s, p=None, b=NEW, rehearsal=False, **k): return pb.ready(s.home, p or s.yes, b, rehearsal, **k)
class Lock(Permitted):
    def test_only_a_complete_permission_opens(s):
        s.assertEqual(s.ready(), ["there is no backup"]); pb.backup(s.home, "one"); s.assertEqual(s.ready(), [])
        for k, v in dict(granted=False, status="USED", granted_by=None, granted_on="", owner_words=" ").items(): s.assertEqual(s.ready(dict(s.yes, **{k: v})), ["the owner has not given permission to build"], k)
        for k, v in dict(x=1, z=1, structure_id=OLD.id, blueprint_sha256="x").items(): s.assertEqual(s.ready(dict(s.yes, scope=dict(s.yes["scope"], **{k: v}))), ["the permission is about another building or place"], k)
        s.assertEqual(s.ready(dict(s.yes, scope=dict(s.yes["scope"], mod_jar_sha256="x"))), ["the mod is not the one that was rehearsed"])
    def test_an_old_backup_does_not_count(s): pb.backup(s.home, "one"); open(os.path.join(s.w, "new"), "w").close(); s.assertEqual(s.ready(), ["the newest backup is older than the world"]); s.assertIn("-0002-two", pb.backup(s.home, "two")["file"]); s.assertEqual(s.ready(), []); s.assertEqual(len([f for f in os.listdir(os.path.join(s.home, "backups")) if f.endswith(".zip")]), 2)
    def test_a_trial_is_never_built_for_real(s): t = place(NEW.id, NEW.x, NEW.z, "SIMULATION"); pb.backup(s.home, "one"); s.assertEqual(s.ready(b=t), ["the place of test:new is not approved: SIMULATION"]); s.assertEqual(s.ready(b=t, rehearsal=True), [])
    def test_what_stands_and_what_is_on_record_must_agree(s):
        pb.backup(s.home, "one"); s.assertIn("not on record as built: test:old", " ".join(s.ready(standing=[]))); s.assertIn("test:old already stands", " ".join(s.ready(b=OLD, p=dict(s.yes, scope=dict(s.yes["scope"], structure_id=OLD.id, x=OLD.x+12, z=OLD.z+12)))))
        record(s.w, OLD, "PAUSED"); pb.backup(s.home, "two"); s.assertIn("the world says PAUSED", " ".join(s.ready())); pb.shutil.rmtree(os.path.join(s.w, "empires_construction")); pb.backup(s.home, "three"); s.assertEqual(s.ready(), ["test:old is on record as built, but the world does not know it"])
    def test_a_permit_belongs_to_one_folder_and_one_run(s):
        pb.backup(s.home, "one"); p, mark = pb.permit(s.home, s.yes, NEW, "PRODUCTION"); s.assertEqual((p["x"], p["z"], p["court_y"], p["folder"], p["session"]), (str(NEW.x), str(NEW.z), "64", pb.folder_id(s.w), pb.text(mark))); s.assertNotIn(mark, open(s.file, encoding="utf-8").read()); s.assertNotEqual(pb.permit(s.home, s.yes, NEW, "PRODUCTION")[1], mark); s.assertNotEqual(p["folder"], pb.folder_id(pb.at(pb.HOME)))
        s.assertIn("an old permit lies in the world; take it away with lock", s.ready()); s.assertTrue(pb.lock(s.home)); s.assertFalse(pb.lock(s.home)); s.assertEqual(s.ready(), [])
class WholeCommand(Permitted):
    """The very commands for the production world, with a small world in its place and a stand-in for the game."""
    def command(s, *what, share=1.0, error=None, change={}, chests=None, damage=False, left={}, after=None, reports=0, dies=None, takes_permit=True):
        """share: part of the building that gets finished; change: other blocks it leaves; left: blocks that differ after the rollback; after: what the game says after the rollback."""
        s.played, s.saw = [], []; f = os.path.join(s.home, "permission.json"); json.dump(getattr(s, "now", s.yes), open(f, "w"))
        def game(home, b, phase, out, mark=None, **more):
            s.played.append(phase); s.saw.append((os.path.exists(s.file), bool(mark))); there = phase == "production"; part = dict(sorted(built(NEW).items(), key=lambda q: q[0][1])[:int(len(CELLS)*share)]) if there else {}; pb.shutil.rmtree(os.path.join(s.w, "region"))
            if there and takes_permit and os.path.exists(s.file): os.remove(s.file)
            world(s.w, {**built(OLD), **part, **(change if there else left)}, chests=(chests if there and chests is not None else s.base["chests"])+([chest(NEW)] if there and share == 1 else []), time=5)
            if share: record(s.w, NEW, "COMPLETE" if there else "ROLLED_BACK", damage)
            if there and dies: raise dies
            return dict(phase=phase, error=error if there else after, crash_reports=0 if there else reports, marks=[])
        with mock.patch.object(pb, "HOME", s.home), mock.patch.object(pb, "MOD", s.path("mod")), mock.patch.object(pb, "PERMISSION", f), mock.patch.object(pb, "client", game), mock.patch.object(bd, "find", lambda w: {NEW.id: NEW, OLD.id: OLD}[w]), mock.patch.object(sys, "argv", ["x", *what, "--out", os.path.join(s.home, "out")]), redirect_stdout(io.StringIO()): 
            try: pb.main(); code = None
            except SystemExit as e: code = e.code
            except KeyboardInterrupt: code = "died"
        s.left = pb.load(f); s.assertFalse(os.path.exists(s.file), "not locked"); return code
    def result(s, n="build"): return pb.load(os.path.join(s.home, "out", n+".json"))
    def old_is_whole(s): b = s.path("again"); pb.shutil.rmtree(b); wf.restore(os.path.join(s.home, "backups", pb.FOLDER+"-0001-one.zip"), b); s.assertEqual(bd.reading(s.w, [OLD])["test:old"]["wrong"], 0); s.assertEqual(pb.older(b, s.w), [])
    def test_one_attempt_beside_the_old_building_and_the_way_back(s):
        pb.backup(s.home, "one"); s.assertEqual(s.command("build"), 0); r = s.result(); s.assertEqual((s.played, s.saw, r["outcome"], r["standing_before"], s.left["status"], r["permit_left_behind"]), (["production"], [(True, True)], "BUILT", ["test:old"], "USED", False)); s.assertEqual({k: v["wrong"] for k, v in r["build"]["files"]["standing_buildings"].items()}, {"test:old": 0}); s.assertEqual(bd.reading(s.w, [NEW])["test:new"]["wrong"], 0)
        s.now = s.left; s.assertIn("not given permission", s.command("build")); s.assertEqual(s.played, []); s.now = s.yes; pb.backup(s.home, "two"); s.assertIn("not on record as built: test:new", s.command("build")); s.assertEqual(s.command("rollback", NEW.id), 0); r = s.result("rollback"); s.assertEqual((s.played, s.saw, r["outcome"], r["backup"]), (["rollback"], [(False, False)], "RESTORED", pb.FOLDER+"-0001-one.zip")); s.old_is_whole()
    def test_an_older_building_in_use_stays_in_use(s):
        lamp = {(OLD.x+0, 65, OLD.z+9): "minecraft:lantern[hanging=false,waterlogged=false]"}; world(s.w, {**built(OLD), **lamp}, **s.base); pb.backup(s.home, "one"); s.assertEqual(bd.reading(s.w, [OLD])["test:old"]["wrong"], 1); s.assertEqual(s.command("build", change=lamp), 0); s.assertEqual(s.result()["build"]["files"]["different_blocks"], 0); s.setUp(); world(s.w, {**built(OLD), **lamp}, **s.base); pb.backup(s.home, "one"); s.assertEqual(s.command("build"), 1); s.assertEqual(s.result()["outcome"], "UNTOUCHED")          # put out by somebody else: noticed
    def test_a_failure_restores_the_new_footprint_only(s): pb.backup(s.home, "one"); s.assertEqual(s.command("build", share=.5, error="stopped"), 1); r = s.result(); s.assertEqual((s.played, r["outcome"], s.left["status"], r["rollback_judged_by"]["game_and_blocks_agree"]), (["production", "rollback"], "RESTORED", "USED", True)); s.old_is_whole()
    def test_the_blocks_decide_about_a_rollback(s):
        pb.backup(s.home, "one"); s.assertEqual(s.command("build", share=.5, error="stopped", left={(NEW.x+4, 64, NEW.z+6): "minecraft:stone_bricks"}), 1); j = s.result()["rollback_judged_by"]; s.assertEqual((s.result()["outcome"], j["the_game_said"], j["different_blocks"], j["game_and_blocks_agree"]), ("ROLLBACK_FAILED", "restored", 1, False)); s.assertIn("stone_bricks", j["examples"][0])
        s.setUp(); pb.backup(s.home, "one"); s.assertEqual(s.command("build", share=.5, error="stopped", after="the game crashed while closing", reports=1), 1); j = s.result()["rollback_judged_by"]; s.assertEqual((s.result()["outcome"], j["the_game_said"], j["different_blocks"], j["game_and_blocks_agree"], j["crash_reports"]), ("RESTORED", "the game crashed while closing", 0, False, 1))
    def untouched(s, words, **k): pb.backup(s.home, "one"); s.assertEqual(s.command("build", **k), 1); s.assertEqual((s.played, s.result()["outcome"]), (["production"], "UNTOUCHED")); s.assertIn(words, " ".join(s.result()["rollback_unsafe_because"]))
    def test_a_foreign_block_inside_is_not_touched(s): s.untouched("neither the old ground nor the blueprint", share=.5, error="stopped", change={(NEW.x+5, 67, NEW.z+9): "minecraft:stone"})
    def test_a_block_of_the_old_building_is_missed_at_once(s): s.untouched("other blocks changed", change={(OLD.x+5, 67, OLD.z+9): "minecraft:air"})
    def test_the_chests_of_the_old_building_are_missed_at_once(s): s.untouched("contents of 1 other blocks", chests=[chest(OLD)])
    def test_a_damaged_backup_of_the_tool_is_not_used(s): s.untouched("backup of the tool", share=.5, error="stopped", damage=True)
    def test_nothing_placed_means_nothing_to_restore(s): pb.backup(s.home, "one"); s.assertEqual(s.command("build", share=0, error="did not open", takes_permit=False), 1); s.assertEqual((s.played, s.result()["outcome"], s.result()["permit_left_behind"]), (["production"], "NOTHING_PLACED", True))
    def test_the_tool_dies_and_the_world_is_locked(s): pb.backup(s.home, "one"); s.assertEqual(s.command("build", share=.5, dies=KeyboardInterrupt(), takes_permit=False), "died"); s.assertEqual((s.played, s.left["status"]), (["production"], "USED")); s.now = s.yes; r = s.command("build"); s.assertEqual(s.played, []); s.assertIn("test:new, COMPLETE; it is not continued", r)
    def test_without_permission_the_game_never_starts(s): pb.backup(s.home, "one"); s.now = dict(s.yes, status="REQUESTED", granted=False, owner_words=None); s.assertIn("REFUSED: the owner has not given permission", s.command("build")); s.assertEqual(s.played, []); s.assertEqual(os.listdir(os.path.join(s.w, "empires_construction")), ["test_old"])
    def test_a_bad_place_never_starts_the_game(s): pb.backup(s.home, "one"); world(s.w, {**built(OLD), (NEW.x+4, 66, NEW.z+8): "minecraft:oak_planks"}, **s.base); pb.backup(s.home, "two"); s.assertIn("1 blocks are in the way", s.command("build")); s.assertEqual((s.played, s.left["status"]), ([], "GRANTED"))
class Settings(unittest.TestCase):
    def test_only_ordinary_changes_are_accepted(s):
        a = {"Data": {"Time": 1, "GameRules": {"x": "1"}, "Player": {"Pos": [0, 65, 0], "Rotation": [0, 0]}}}; look = lambda **k: pb.level_changes(a, {"Data": {**a["Data"], **k}})[1]
        s.assertEqual(look(Time=9, DayTime=9, DataPacks={"Enabled": sorted(pb.PACKS)}), []); s.assertEqual(look(DataPacks={"Enabled": ["vanilla", "other"]}), ["DataPacks"]); s.assertEqual(look(GameRules={"x": "2"}), ["GameRules"]); s.assertEqual(look(SpawnX=5), ["SpawnX"]); s.assertEqual(look(Player={"Pos": [1, 65, 0], "Rotation": [0, 0]}), ["Player.Pos"])
if __name__ == "__main__": unittest.main()
