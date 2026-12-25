#!/usr/bin/env python3
"""The production tool and its comparison: they find every kind of mistake, and nothing opens the lock without the owner. Uses small worlds made here; never a real one."""
import json, math, os, struct, sys, tempfile, unittest, zlib, gzip
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import compare_worlds as cw, production_build as pb, world_files as wf
def tag(v):
    if isinstance(v, bool): return 1, struct.pack(">b", v)
    if isinstance(v, int): return 3, struct.pack(">i", v)
    if isinstance(v, str): b = v.encode(); return 8, struct.pack(">H", len(b))+b
    if isinstance(v, tuple): return 12, struct.pack(">i", len(v))+b"".join(struct.pack(">Q", q) for q in v)
    if isinstance(v, list): q = [tag(e) for e in v]; return 9, struct.pack(">bi", q[0][0] if q else 0, len(q))+b"".join(e[1] for e in q)
    return 10, b"".join(struct.pack(">bH", t, len(k))+k.encode()+b for k, e in v.items() for t, b in [tag(e)])+b"\0"
def root(v): return b"\x0a\0\0"+tag(v)[1]
def full(s): n, _, p = s.partition("["); return {"Name": n, **({"Properties": dict(q.split("=") for q in p[:-1].split(","))} if p else {})}
def column(y): return "minecraft:grass_block[snowy=false]" if y == 64 else "minecraft:dirt" if y > 54 else "minecraft:stone" if y >= 0 else "minecraft:deepslate[axis=y]" if y > -64 else "minecraft:bedrock"
def world(folder, places, cells={}, rules=None, name=pb.NAME):
    """A flat world with the given chunks and the given blocks in it."""
    os.makedirs(os.path.join(folder, "region"), exist_ok=True); by = {}; regions = {}
    for (x, y, z), s in cells.items(): by.setdefault((x >> 4, z >> 4, y >> 4), {})[(y & 15) << 8 | (z & 15) << 4 | x & 15] = s
    for cx, cz in places:
        sections = []
        for sy in range(-4, 7):
            b = [column(sy*16+i//256) if sy*16+i//256 <= 64 else "minecraft:air" for i in range(4096)]
            for i, s in by.get((cx, cz, sy), {}).items(): b[i] = s
            pal = sorted(set(b)); q = {"palette": [full(s) for s in pal]}
            if len(pal) > 1:
                bits = max(4, math.ceil(math.log2(len(pal)))); per = 64//bits; n = {s: i for i, s in enumerate(pal)}; q["data"] = tuple(sum(n[s] << bits*k for k, s in enumerate(b[i:i+per])) for i in range(0, 4096, per))
            sections.append({"Y": sy, "block_states": q})
        regions.setdefault((cx >> 5, cz >> 5), []).append((cx & 31, cz & 31, zlib.compress(root({"Status": "minecraft:full", "sections": sections}))))
    for (rx, rz), cs in regions.items():
        head, body = bytearray(8192), b""
        for x, z, d in cs: d = struct.pack(">IB", len(d)+1, 2)+d; d += b"\0"*(-len(d) % 4096); struct.pack_into(">I", head, (z*32+x)*4, (2+len(body)//4096) << 8 | len(d)//4096); body += d
        open(os.path.join(folder, "region", f"r.{rx}.{rz}.mca"), "wb").write(bytes(head)+body)
    open(os.path.join(folder, "level.dat"), "wb").write(gzip.compress(root({"Data": {"LevelName": name, "Time": len(cells), "GameRules": rules or {"doDaylightCycle": "true"}}})))
text = lambda s: s[0]+("["+",".join(f"{k}={v}" for k, v in s[1].items())+"]" if s[1] else "")
class Comparison(unittest.TestCase):
    @classmethod
    def setUpClass(c):
        c.t = tempfile.TemporaryDirectory(); c.cells, c.area, c.d = pb.building(); c.chunks = sorted({(x >> 4, z >> 4) for x in range(c.area[0]-16, c.area[2]+16) for z in range(c.area[1]-16, c.area[3]+16)}); c.good = {p: text(s) for p, s in c.cells.items()}; c.flat = os.path.join(c.t.name, "flat"); world(c.flat, [(0, 0), (0, 1)])
    @classmethod
    def tearDownClass(c): c.t.cleanup()
    def look(s, name, **change): f = os.path.join(s.t.name, name); world(f, s.chunks, {**s.good, **change.pop("cells", {})}, **change); return cw.compare(s.flat, f, (s.cells, s.area))
    def test_the_blueprint_is_read_completely(s): s.assertEqual(sum(q[0] != "minecraft:air" for q in s.cells.values()), s.d["block_count"]); s.assertEqual((min(x for x, _, _ in s.cells), max(x for x, _, _ in s.cells), max(z for _, _, z in s.cells)), (s.area[0], s.area[2]-1, s.area[3]-1)); s.assertFalse([p for p in s.cells if p[2] < s.area[1]+3])
    def test_the_right_building_passes(s): r = s.look("good"); s.assertTrue(r["same_as_original"], r); s.assertEqual((r["building_cells_right"], r["different_blocks"]), (len(s.cells), 0))
    def test_every_mistake_is_found(s):
        x0, z0, x1, z1 = s.area; roof = next(p for p, q in s.cells.items() if "stairs" in q[0] and "facing" in q[1]); turned = text((s.cells[roof][0], {**s.cells[roof][1], "facing": "north" if s.cells[roof][1]["facing"] != "north" else "south"}))
        for n, c in dict(missing={roof: "minecraft:air"}, turned={roof: turned}, outside={(x1, 70, z0+9): "minecraft:dirt"}, neighbour={(x0+5, 66, z0+1): "minecraft:stone"}, hole={(x0-2, 64, z0): "minecraft:air"}, floating={(x0+2, 87, z0+4): "minecraft:stone"}, grass_outside={(x0-1, 64, z0+5): "minecraft:dirt"}).items(): r = s.look(n, cells=c); s.assertFalse(r["same_as_original"], n); s.assertEqual(r["building_cells_wrong"]+r["different_blocks"], 1, n)
    def test_a_changed_rule_and_a_missing_chunk_are_found(s):
        r = s.look("rules", rules={"doDaylightCycle": "false"}); s.assertEqual(r["world_settings_changed"], ["GameRules"]); s.assertFalse(r["same_as_original"]); f = os.path.join(s.t.name, "part"); world(f, s.chunks[:-20], {p: q for p, q in s.good.items() if (p[0] >> 4, p[2] >> 4) in set(s.chunks[:-20])}); r = cw.compare(s.flat, f, (s.cells, s.area)); s.assertGreater(r["building_cells_wrong"], 0); s.assertFalse(r["same_as_original"])
class Permitted(unittest.TestCase):
    def setUp(s): s.t = tempfile.TemporaryDirectory(); s.home = s.t.name; world(os.path.join(s.home, "saves", pb.FOLDER), [(0, 0)]); s.p = pb.load(pb.PERMISSION); s.jar = os.path.join(s.home, "mod.jar"); open(s.jar, "wb").write(b"mod"); s.p["scope"]["mod_jar_sha256"] = pb.sha(s.jar); s.m = mock.patch.object(pb, "jar", lambda: [s.jar]); s.m.start(); s.yes = dict(s.p, status="GRANTED", granted=True, granted_by="owner", granted_on="day", owner_words="yes")
    def tearDown(s): s.m.stop(); s.t.cleanup()
class Lock(Permitted):
    def test_only_a_complete_permission_opens(s):
        s.assertEqual(pb.ready(s.home, s.yes, False), ["there is no backup"]); pb.backup(s.home, "one"); s.assertEqual(pb.ready(s.home, s.yes, False), [])
        for k in ("granted", "status", "granted_by", "granted_on", "owner_words"): s.assertEqual(pb.ready(s.home, dict(s.yes, **{k: s.p[k] if k in ("granted", "status") and not s.p["granted"] else None}), False), ["the owner has not given permission to build"], k)
        for k, v in dict(x=1, z=1, structure_id="x", blueprint_sha256="x").items(): s.assertIn("the permission is about another building or place", pb.ready(s.home, dict(s.yes, scope=dict(s.yes["scope"], **{k: v})), False))
        s.assertIn("the mod is not the one that was rehearsed", pb.ready(s.home, dict(s.yes, scope=dict(s.yes["scope"], mod_jar_sha256="x")), False))
    def test_an_old_backup_does_not_count(s): pb.backup(s.home, "one"); open(os.path.join(s.home, "saves", pb.FOLDER, "new"), "w").close(); s.assertEqual(pb.ready(s.home, s.yes, False), ["the newest backup is older than the world"]); k = pb.backup(s.home, "two"); s.assertIn("-0002-two", k["file"]); s.assertEqual(pb.ready(s.home, s.yes, False), []); s.assertEqual(len([f for f in os.listdir(os.path.join(s.home, "backups")) if f.endswith(".zip")]), 2)
    def test_a_permit_belongs_to_one_folder(s): pb.backup(s.home, "one"); p = pb.permit(s.home, s.yes, "PRODUCTION"); a = pb.PLACE["area"]; s.assertEqual((p["x"], p["z"], p["court_y"], p["folder"]), (str(a["x_min"]), str(a["z_min"]), "64", pb.folder_id(os.path.join(s.home, "saves", pb.FOLDER)))); s.assertNotEqual(p["folder"], pb.folder_id(os.path.join(pb.HOME, "saves", pb.FOLDER)))
class WholeCommand(Permitted):
    """The very command for the production world, with a small world in its place and a stand-in for the game."""
    def command(s, what, permission, change={}, share=1.0, error=None, damage=None):
        """share is the part of the building that the stand-in finishes, change are blocks it leaves besides, damage spoils one layer of the tool's own backup."""
        cells, area, _ = pb.building(); near = sorted({(x >> 4, z >> 4) for x in range(area[0], area[2]) for z in range(area[1], area[3])}); s.played = []; f = os.path.join(s.home, "permission.json"); json.dump(permission, open(f, "w")); here = os.path.join(s.home, "saves", pb.FOLDER); tool = os.path.join(here, "empires_construction", "jingren_gong-1"); lock = os.path.join(here, "empires_construction", "PRODUCTION_PERMIT.json")
        def game(home, phase, out, **more):
            s.played.append((phase, os.path.exists(lock))); building = phase == "production"; done = dict(sorted(cells.items(), key=lambda q: q[0][1])[:int(len(cells)*share)]) if building else {}; pb.shutil.rmtree(os.path.join(here, "region")); world(here, near, {**{p: text(q) for p, q in done.items()}, **(change if building else {})})
            if share:
                os.makedirs(tool, exist_ok=True); lo, hi, ground = 57, 87, lambda y: damage if damage and y == 60 else column(y) if y <= 64 else "minecraft:air"; pal = sorted({ground(y) for y in range(lo, hi+1)}); json.dump(dict(state="COMPLETE" if building else "ROLLED_BACK", blueprint=pb.PLACE["blueprint"], sha256=pb.PLACE["blueprint_sha256"], x=area[0], z=area[1], court_y=64, rotation="NONE", dimension="minecraft:overworld"), open(os.path.join(tool, "project.json"), "w"))
                open(os.path.join(tool, "backup.nbt"), "wb").write(gzip.compress(b"\x0a\0\0"+b"".join(struct.pack(">bH", t, len(k))+k.encode()+b for k, t, b in (("box", 11, struct.pack(">7i", 6, area[0], lo, area[1], area[2]-1, hi, area[3]-1)), ("palette", *tag([full(q) for q in pal])), ("states", 11, struct.pack(">i", 79*95*(hi-lo+1))+b"".join(struct.pack(">i", pal.index(ground(y)))*79*95 for y in range(lo, hi+1))), ("block_entities", *tag([]))))+b"\0"))
            return dict(phase=phase, error=error if building else None, crash_reports=0)
        with mock.patch.object(pb, "HOME", s.home), mock.patch.object(pb, "MOD", os.path.join(s.home, "mod")), mock.patch.object(pb, "PERMISSION", f), mock.patch.object(pb, "client", game), mock.patch.object(sys, "argv", ["x", what, "--out", os.path.join(s.home, "out")]), mock.patch("builtins.print"), s.assertRaises(SystemExit) as e: os.makedirs(os.path.join(s.home, "mod", "build", "prod"), exist_ok=True); pb.main()
        s.assertFalse(os.path.exists(lock), "not locked again"); s.left = pb.load(f); return e.exception.code
    def result(s): return pb.load(os.path.join(s.home, "out", "build.json"))
    def test_build_is_one_attempt_and_can_be_taken_back(s):
        pb.backup(s.home, "one"); s.assertEqual(s.command("build", s.yes), 0); s.assertEqual((s.played, s.result()["outcome"], s.left["status"]), ([("production", True)], "BUILT", "USED")); s.assertIn("not given permission", s.command("build", s.left)); pb.backup(s.home, "two"); s.assertIn("already in the world", s.command("build", s.yes)); s.assertEqual(s.played, []); s.assertEqual(s.command("rollback", s.left), 0); s.assertEqual(s.played, [("rollback", False)])
    def test_a_failure_stops_and_restores_the_footprint(s): pb.backup(s.home, "one"); s.assertEqual(s.command("build", s.yes, share=.5, error="stopped"), 1); s.assertEqual((s.played, s.result()["outcome"], s.left["status"]), ([("production", True), ("rollback", False)], "RESTORED", "USED"))
    def unsafe(s, words, **k): pb.backup(s.home, "one"); s.assertEqual(s.command("build", s.yes, **k), 1); s.assertEqual((s.played, s.result()["outcome"]), ([("production", True)], "UNTOUCHED")); s.assertIn(words, " ".join(s.result()["rollback_unsafe_because"]))
    def test_a_foreign_block_inside_is_not_touched(s): a = pb.PLACE["area"]; s.unsafe("neither the old ground nor the blueprint", share=.5, error="stopped", change={(a["x_min"]+39, 84, a["z_min"]+48): "minecraft:stone"})
    def test_a_change_outside_is_not_touched(s): s.unsafe("other blocks changed", change={(pb.PLACE["area"]["x_min"]-1, 70, pb.PLACE["area"]["z_min"]): "minecraft:stone"})
    def test_a_damaged_backup_of_the_tool_is_not_used(s): s.unsafe("backup of the tool", share=.5, error="stopped", damage="minecraft:air")
    def test_nothing_placed_means_nothing_to_restore(s): pb.backup(s.home, "one"); s.assertEqual(s.command("build", s.yes, share=0, error="did not open"), 1); s.assertEqual((s.played, s.result()["outcome"]), ([("production", True)], "NOTHING_PLACED"))
    def test_without_permission_the_game_never_starts(s):
        pb.backup(s.home, "one"); no = dict(s.p, status="REQUESTED", granted=False, owner_words=None); s.assertIn("REFUSED: the owner has not given permission", s.command("build", no)); s.assertEqual(s.played, []); s.assertFalse(os.path.exists(os.path.join(s.home, "saves", pb.FOLDER, "empires_construction")))
class Settings(unittest.TestCase):
    def test_only_ordinary_changes_are_accepted(s):
        a = {"Data": {"Time": 1, "GameRules": {"x": "1"}, "Player": {"Pos": [0, 65, 0], "Rotation": [0, 0]}}}; look = lambda **k: pb.level_changes(a, {"Data": {**a["Data"], **k}})[1]
        s.assertEqual(look(Time=9, DayTime=9, DataPacks={"Enabled": sorted(pb.PACKS)}), []); s.assertEqual(look(DataPacks={"Enabled": ["vanilla", "other"]}), ["DataPacks"]); s.assertEqual(look(GameRules={"x": "2"}), ["GameRules"]); s.assertEqual(look(SpawnX=5), ["SpawnX"]); s.assertEqual(look(Player={"Pos": [1, 65, 0], "Rotation": [0, 0]}), ["Player.Pos"])
if __name__ == "__main__": unittest.main()
