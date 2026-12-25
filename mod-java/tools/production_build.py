"""Builds one approved building in the production world, beside those that already stand there.

  python tools/production_build.py check                      is everything ready? reads only
  python tools/production_build.py backup LABEL               a new numbered backup beside the older ones, restored once to prove it
  python tools/production_build.py build --out FOLDER         one attempt; refuses as long as anything of "check" is open
  python tools/production_build.py rollback BUILDING --out FOLDER   puts the ground of this one building back; needs no permit
  python tools/production_build.py lock                       takes away a permit that was left in the world
  python tools/production_build.py rehearse BUILDING --out FOLDER   all of this in copies that keep the name of the world; BUILDING may be the file of a trial

Which building is meant stands in the owner's decision, 17_MAIN_WORLD/CONSTRUCTION-PERMISSION.json; its place in FORBIDDEN_CITY_PLACEMENT_MANIFEST.json; what already stands, in WORLD-STATUS.json.
Two things open the lock, and both are needed: that decision, and a permit that this tool writes into the world for the one run of the game that it starts. The mod takes the permit away when the work begins, and a later run of the game finds it void. So the world is locked after a crash of the game, of this tool or of the computer, and nothing goes on by itself.
One permission is one attempt. Before it the place is checked against every building that stands or is planned. After it the files are compared with the world as it was, without Minecraft and without the mod: the new cells with the blueprint, everything else, the older buildings first of all, with the backup.
After a failure only the footprint of the new building is put back, and only if the files prove that this is safe. Whether it succeeded is decided by comparing the blocks, not by what the game says."""
import glob, hashlib, json, os, secrets, shutil, subprocess, sys, time
import numpy as np
import buildings as bd, compare_worlds as cw, rehearse as rh, site_check as sc, world_files as wf
load, MOD, ROOT, PACK, PLAN = bd.load, bd.MOD, bd.ROOT, bd.PACK, bd.PLAN; HOME = os.path.join(os.path.dirname(ROOT), "MAIN_WORLD_CANDIDATE"); FOLDER = load(os.path.join(PLAN, "WORLD-CONFIG.json"))["folder"]; NAME = load(os.path.join(PLAN, "WORLD-CONFIG.json"))["level_name"]; PERMISSION = os.path.join(PLAN, "CONSTRUCTION-PERMISSION.json"); PERMIT = "PRODUCTION_PERMIT.json"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest(); text = lambda s: hashlib.sha256(s.encode()).hexdigest(); opt = lambda n, d=None: sys.argv[sys.argv.index(n)+1] if n in sys.argv else d; jar = lambda: glob.glob(os.path.join(MOD, "build", "prod", "mods", "empires-lost-world-*.jar")); at = lambda home: os.path.join(home, "saves", FOLDER)
def save(f, d): json.dump(d, open(f, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
def folder_id(world): return text(os.path.realpath(world).replace("\\", "/").lower())
def newest(home):
    """The backup with the highest number, and the fingerprint of the world it restores."""
    z = sorted(glob.glob(os.path.join(home, "backups", FOLDER+"-[0-9][0-9][0-9][0-9]-*.zip")))
    if not z: return None, None
    trial = os.path.join(home, "restore-test"); shutil.rmtree(trial, ignore_errors=True)
    try: return z[-1], wf.restore(z[-1], trial)
    finally: shutil.rmtree(trial, ignore_errors=True)
def backup(home, label):
    z = glob.glob(os.path.join(home, "backups", FOLDER+"-[0-9][0-9][0-9][0-9]-*.zip")); n = max([int(os.path.basename(f)[len(FOLDER)+1:len(FOLDER)+5]) for f in z], default=0)+1; world = at(home)
    if wf.is_open(world): sys.exit("The world is open in Minecraft. Close it first.")
    os.makedirs(os.path.join(home, "backups"), exist_ok=True); k = wf.backup(world, os.path.join(home, "backups", f"{FOLDER}-{n:04d}-{label}.zip")); f, again = newest(home)
    if os.path.basename(f) != k["file"] or again != wf.fingerprint(world): sys.exit("The new backup does not restore the world")
    return dict(k, restores_the_same_world=True)
# ---------------------------------------------------------------- the lock
def lock(home):
    """No usable permit is left in the world. True when one had to be taken away."""
    f = os.path.join(at(home), "empires_construction", PERMIT)
    if not os.path.exists(f): return False
    os.remove(f); return True
def ready(home, permission, b, rehearsal, standing=None):
    """Everything that still stands in the way, in the order of the work."""
    world = at(home); bad = []; real = os.path.realpath(home) == os.path.realpath(HOME); standing = bd.standing() if standing is None else standing
    if not os.path.exists(os.path.join(world, "level.dat")): return ["there is no world"]
    if wf.is_open(world): return ["the world is open in Minecraft"]
    if rehearsal and real: return ["a rehearsal never runs in the production world"]
    if wf.nbt(os.path.join(world, "level.dat"))["Data"]["LevelName"] != NAME: bad.append("the world has another name")
    if os.path.exists(os.path.join(world, "empires_construction", PERMIT)): bad.append("an old permit lies in the world; take it away with lock")
    if b.status != "ACCEPTED" and not (rehearsal and b.status == "SIMULATION"): bad.append(f"the place of {b.name} is not approved: {b.status}")
    s = permission["scope"]; a = b.record["anchor"]
    if (s["structure_id"], s["x"], s["z"], s["blueprint_sha256"]) != (b.id, a["x"], a["z"], b.sha): bad.append("the permission is about another building or place")
    if not permission["granted"] or permission["status"] != "GRANTED" or not all(str(permission[k] or "").strip() for k in ("granted_by", "granted_on", "owner_words")): bad.append("the owner has not given permission to build")
    if len(jar()) != 1 or sha(jar()[0]) != s["mod_jar_sha256"]: bad.append("the mod is not the one that was rehearsed")
    f, again = newest(home)
    if not f: bad.append("there is no backup")
    elif again != wf.fingerprint(world): bad.append("the newest backup is older than the world")
    bad += bd.disagreement(world, standing)
    if b.id in {o.id for o in standing}: bad.append(f"{b.name} already stands")
    else: bad += sc.lines(sc.check(b, world, standing))
    if shutil.disk_usage(home).free < 2 << 30: bad.append("less than 2 GB free on the disk")
    return bad
def permit(home, permission, b, purpose):
    """Written only after ready() found nothing. It fits one run of the game, whose mark is returned and stored nowhere."""
    world = at(home); f, _ = newest(home); d = os.path.join(world, "empires_construction"); os.makedirs(d, exist_ok=True); mark = secrets.token_hex(16)
    p = dict(schema="empires.production_permit/2", purpose=purpose, world=NAME, folder=folder_id(world), session=text(mark), blueprint=b.blueprint, blueprint_sha256=b.sha, dimension="minecraft:overworld", x=str(b.x), court_y=str(b.y), z=str(b.z), rotation=b.rotation, approved_by=permission["granted_by"], approved_on=permission["granted_on"], owner_words=permission["owner_words"], backup_sha256=sha(f)); save(os.path.join(d, PERMIT), p); return p, mark
# ---------------------------------------------------------------- one run of the game
def client(home, b, phase, out, mark=None, **more):
    """Starts the game in the folder of the world. What the run leaves beside the world, and the statistics of its scripted player, are taken away again; crash reports go to build/prod/crash-reports and count for this run only."""
    world = at(home); beside, inside = set(os.listdir(home)), set(os.listdir(world)); order = os.path.join(MOD, "build", "prod", "order.json"); f = os.path.join(out, phase, "report.json"); os.path.exists(f) and os.remove(f); save(order, dict(world=FOLDER, blueprint=b.blueprint, x=b.x, z=b.z, **more)); t = time.time()
    subprocess.run([sys.executable, os.path.join(MOD, "tools", "run_prod.py"), "production", "--qa", phase, "--site", order, "--out", out, "--home", home, "--size", "1280x720", "--render", "10", "--seconds", "900", *(["--session", mark] if mark else [])]); log = os.path.join(MOD, "QA", "logs", f"prod-production-{phase}.log"); words = open(log, encoding="utf8", errors="replace").read(); crash = os.path.join(home, "crash-reports"); n = len(os.listdir(crash)) if os.path.isdir(crash) else 0
    r = dict(phase=phase, seconds=round(time.time()-t), warnings_and_errors=rh.log_summary(log), crash_reports=n, marks=rh.re.findall(r"QA_CRASH[^\r\n]*", words)); keep = os.environ.get("REHEARSAL_LOGS"); shutil.move(log, os.path.join(keep, f"production-{int(t)}-{phase}.log")) if keep else os.remove(log)
    if n: os.makedirs(os.path.join(MOD, "build", "prod", "crash-reports"), exist_ok=True); shutil.move(crash, os.path.join(MOD, "build", "prod", "crash-reports", str(int(t))))
    for q in set(os.listdir(home))-beside: p = os.path.join(home, q); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for q in {"playerdata", "stats", "advancements"} & set(os.listdir(world))-inside: shutil.rmtree(os.path.join(world, q))
    r["error"] = load(f).get("error") if os.path.exists(f) else "no report"; return r
PACKS = {"vanilla", "fabric", "empires", "fabric-convention-tags-v2"}; USUAL = {"Time", "DayTime", "LastPlayed", "Player", "clearWeatherTime", "rainTime", "raining", "thunderTime", "thundering", "ScheduledEvents", "DragonFight", "WanderingTraderSpawnChance", "WanderingTraderSpawnDelay", "ServerBrands", "WasModded"}
def level_changes(before, after):
    """Names of the settings that changed, and those among them that ordinary playing does not explain."""
    a, b = before["Data"], after["Data"]; all_ = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k)); odd = [k for k in all_ if k not in USUAL]
    if "DataPacks" in odd and set(b.get("DataPacks", {}).get("Enabled", [])) == PACKS: odd.remove("DataPacks")               # the game itself notes the installed mods when it opens a world
    p, q = a.get("Player", {}), b.get("Player", {}); return all_, odd+[f"Player.{k}" for k in ("Pos", "Rotation", "Dimension", "playerGameType", "Inventory", "SpawnX") if p.get(k) != q.get(k)]
def older(before, world):
    """Records of older buildings inside the world that are no longer what they were."""
    return [q["id"] for q in bd.projects(before) if not os.path.isdir(os.path.join(world, "empires_construction", q["folder"])) or bd.record_print(before, q["folder"]) != bd.record_print(world, q["folder"])]
def verify(before, home, b, standing=()):
    """The files after a run. With b its cells must hold the blueprint; everything else, the standing buildings among it, must be as before."""
    world = at(home); r = cw.compare(before, world, (b.cells, b.area) if b else None); r["older_records_changed"] = older(before, world); r["blocks_as_wanted"] = r["blocks_as_wanted"] and not r["older_records_changed"]; r["level_data_changed"], r["unusual_changes"] = level_changes(wf.nbt(os.path.join(before, "level.dat")), wf.nbt(os.path.join(world, "level.dat"))); r["as_wanted"] = r["blocks_as_wanted"] and r["same_as_original"] and not r["unusual_changes"]; r["standing_buildings"] = bd.reading(world, standing); return r
TOLD = ("chunks_compared", "different_blocks", "examples", "block_entities_changed", "building_cells_right", "building_cells_wrong", "building_cells_still_old", "entities_new", "older_records_changed", "standing_buildings", "unusual_changes", "blocks_as_wanted", "as_wanted")
def play(home, b, phase, out, before, built, standing=(), mark=None, **more):
    """One run of the game and the comparison of the files after it. "ok" needs both; "blocks_as_wanted" is the word of the files alone."""
    p = wf.nbt(os.path.join(before, "level.dat"))["Data"].get("Player", {}); stand = {"stand": p["Pos"]+p["Rotation"]} if p else {}; r = client(home, b, phase, out, mark, **stand, **more); print(json.dumps(r, indent=1), flush=True)
    try: r["files"] = verify(before, home, b if built else None, standing); r["blocks_as_wanted"] = r["files"]["blocks_as_wanted"]; r["ok"] = not r["error"] and r["files"]["as_wanted"] and not r["crash_reports"]; print({k: r["files"][k] for k in TOLD}, flush=True)
    except Exception as e: r["files"], r["ok"], r["blocks_as_wanted"] = dict(cannot_be_read=f"{type(e).__name__} {e}"), False, False
    return r
# ---------------------------------------------------------------- the way back
def unsafe(before, home, b):
    """Reasons why putting the footprint of b back could destroy something, found in the files alone. Empty means that it is safe."""
    world = at(home)
    try:
        if wf.is_open(world): return ["the world is still open"]
        old = {q["folder"] for q in bd.projects(before)}; mine = [q for q in bd.projects(world) if b.is_project(q)]; new = [q for q in bd.projects(world) if q["folder"] not in old and not b.is_project(q)]; bad = [f"an unknown building project lies in the world: {q['id']}" for q in new]
        if len(mine) != 1: return bad+[f"{len(mine)} projects of this building in the world instead of one"]
        bad += [f"the record of an older building changed: {q}" for q in older(before, world) if q != mine[0]["id"]]
        s = wf.nbt(os.path.join(world, "empires_construction", mine[0]["folder"], "backup.nbt")); x0, y0, z0, x1, y1, z1 = s["box"]; names = np.array([cw.number(p) for p in s["palette"]]); own = {(x, z) for x, z in b.columns}; there = {(x0+q["cell"] % (x1-x0+1), z0+q["cell"]//(x1-x0+1) % (z1-z0+1)) for q in s["block_entities"]}
        if (x0, z0, x1+1, z1+1) != b.area or len(s["states"]) != (x1-x0+1)*(y1-y0+1)*(z1-z0+1) or there & own or (names[np.array(s["states"])].reshape(y1-y0+1, z1-z0+1, x1-x0+1) != cw.window(before, *b.area, y0, y1+1)).any(): bad.append("the backup of the tool does not hold the old ground of the footprint")
        r = cw.compare(before, world, (b.cells, b.area)); foreign = r["building_cells_wrong"]-r["building_cells_still_old"]
        if foreign: bad.append(f"{foreign} cells hold neither the old ground nor the blueprint: "+"; ".join(r["foreign_examples"]))
        if r["different_blocks"]: bad.append(f"{r['different_blocks']} other blocks changed: "+"; ".join(r["examples"][:3]))
        if r["block_entities_changed"]: bad.append(f"the contents of {r['block_entities_changed']} other blocks changed: "+"; ".join(r["block_entity_examples"]))
        if r["chunks_lost"]: bad.append(f"{r['chunks_lost']} chunks are missing")
        if r["entities_new"] or r["entities_lost"]: bad.append(f"{r['entities_new']} new and {r['entities_lost']} lost creatures or things")
        return bad
    except Exception as e: return [f"the files cannot be judged: {type(e).__name__} {e}"]
def restore(home, b, out, before, standing, **more):
    """One rollback of this building. The blocks decide: RESTORED when every one of them, and every older building, is as before; what the game said is kept beside it."""
    r = play(home, b, "rollback", out, before, False, standing, **more); f = r["files"]; good = r["blocks_as_wanted"]
    return dict(rollback=r, outcome="RESTORED" if good else "ROLLBACK_FAILED", rollback_judged_by=dict(blocks_compared=f.get("blocks_compared", 0), different_blocks=f.get("different_blocks"), examples=f.get("examples", []), standing_buildings=f.get("standing_buildings"), the_game_said=r["error"] or "restored", game_and_blocks_agree=good == (not r["error"]), settings_to_look_at=f.get("unusual_changes", []), crash_reports=r["crash_reports"]))
def attempt(home, b, out, permission, rehearsal, before, standing=None, started=lambda: None, stopped=lambda: None, **more):
    """One attempt: BUILT, or stopped as RESTORED, NOTHING_PLACED, UNTOUCHED (a rollback would not be safe) or ROLLBACK_FAILED. It never tries again."""
    standing = bd.standing() if standing is None else standing; bad = ready(home, permission, b, rehearsal, standing); trial = dict(rehearsal=True) if rehearsal else {}
    if bad: sys.exit("REFUSED: "+"; ".join(bad))
    r = dict(building=b.id, standing_before=[o.id for o in standing], world_before=wf.fingerprint(at(home)), site=sc.check(b, at(home), standing)); started(); p, mark = permit(home, permission, b, "REHEARSAL" if rehearsal else "PRODUCTION"); r["permit"] = {k: v for k, v in p.items() if k not in ("folder", "session")}
    views = {"views": b.record["views"]} if "views" in b.record else {}
    try: r["build"] = play(home, b, "production", out, before, True, standing, mark, **trial, **views, **more)
    finally: r["permit_left_behind"] = lock(home)
    if r["build"]["ok"]: return dict(r, outcome="BUILT")
    print("STOPPED. Nothing is continued.", flush=True); world = at(home); stopped()
    if not wf.is_open(world) and not any(b.is_project(q) for q in bd.projects(world)) and "cannot_be_read" not in r["build"]["files"] and cw.compare(before, world)["blocks_as_wanted"]: return dict(r, outcome="NOTHING_PLACED")
    r["rollback_unsafe_because"] = unsafe(before, home, b)
    if r["rollback_unsafe_because"]: return dict(r, outcome="UNTOUCHED")
    return dict(r, **restore(home, b, out, before, standing, **trial))
# ---------------------------------------------------------------- rehearsal
def bad_places(b, standing):
    """Places and drawings that must be refused, made from the building itself."""
    def other(name, dx=0, dz=0, **k):
        q = json.loads(json.dumps(b.record)); a, r = q["area"], q["anchor"]; a.update(x_min=a["x_min"]+dx, x_max_exclusive=a["x_max_exclusive"]+dx, z_min=a["z_min"]+dz, z_max_exclusive=a["z_max_exclusive"]+dz); r.update(x=r["x"]+dx, z=r["z"]+dz); r.pop("capital_local", None); q.update(k); return name, bd.Building(q)
    o = standing[0]; bx, ox = b.box, o.box; onto = ox[0]-bx[0]; front = ox[3]-bx[1]
    out = [other("on top of a standing building", onto, 0), other("one column into a standing building", ox[2]-1-bx[0], 0), other("a lane of only two blocks", ox[2]+2-bx[0], 0), other("in front of the gate of a standing building", onto, front+1, approved_gaps={o.id: 1}), other("its own gate against a standing building", onto, ox[1]-1-bx[3], approved_gaps={o.id: 1}), other("the court one block higher", court_y=65), other("outside the palace", 2000, 0), other("turned by a quarter", rotation="CLOCKWISE_90")]
    q = other("an area of another size"); q[1].record["area"].update(x_max_exclusive=q[1].area[2]-1, width_x=78); out.append((q[0], bd.Building(q[1].record))); return out
def rehearse(b, out):
    """The way of the production world from beginning to end, in copies with the same name, the same folder names and all buildings that stand."""
    home = os.path.join(MOD, "build", "prod", "production_home"); world = at(HOME); first = wf.fingerprint(world); standing = bd.standing(); copy = at(home); there = {o.id for o in standing}
    def fresh():
        shutil.rmtree(home, ignore_errors=True); shutil.copytree(world, copy, ignore=shutil.ignore_patterns("session.lock"))
        if wf.fingerprint(copy) != first: sys.exit("The copy differs from the world")
    a = b.record["anchor"]; yes = dict(status="GRANTED", granted=True, granted_by="nobody, this is a rehearsal", granted_on="rehearsal", owner_words="REHEARSAL ONLY, in a copy", scope=dict(structure_id=b.id, x=a["x"], z=a["z"], blueprint_sha256=b.sha, mod_jar_sha256=sha(jar()[0]))); real = ready(HOME, dict(load(PERMISSION)), b, False, standing)
    # a lamp that somebody lit or a door that is shut in an older building is no fault: it has to be afterwards what it was before
    r = dict(building=b.id, is_a_trial=b.status == "SIMULATION", world_before=first, standing=bd.reading(world, standing), site=sc.check(b, world, standing), refused_places=[dict(place=n, because=sc.lines(sc.check(q, world, standing))) for n, q in bad_places(b, standing)], the_real_world_says=real); fresh(); f = os.path.join(copy, "empires_construction", PERMIT); level = os.path.join(copy, "level.dat")
    r["refused_without_backup"] = ready(home, yes, b, True); r["backup"] = backup(home, "rehearsal"); r["refused_without_permission"] = ready(home, dict(yes, granted=False), b, True); r["refused_in_the_real_world"] = ready(HOME, yes, b, True); old = open(level, "rb").read(); open(level, "ab").write(b"\0"); r["refused_when_the_world_is_newer"] = ready(home, yes, b, True); open(level, "wb").write(old)
    open(f, "w").write("{}"); r["refused_with_an_old_permit"] = ready(home, yes, b, True); lock(home); r["refused_when_a_building_is_not_on_record"] = ready(home, yes, b, True, []); r["ready"] = ready(home, yes, b, True); print(json.dumps(r, indent=1), flush=True)
    if r["ready"]: sys.exit("not ready")
    o = standing[0]; hits = [dict(name="one column over "+o.name, x=o.area[2]-1, z=o.area[1]), dict(name="in the middle of "+o.name, x=o.x+20, z=o.z+27)]
    r["success"] = attempt(home, b, os.path.join(out, "built"), yes, True, world, standing, refusals=True, collisions=hits); r["second_attempt"] = ready(home, yes, b, True); r["rollback_unsafe_because"] = unsafe(world, home, b); r["rollback_without_permit"] = restore(home, b, os.path.join(out, "rollback"), world, standing, rehearsal=True, at_once=True)
    def afterwards():                                                          # the tool died as well and left its permit: the next run of the game must find it void
        permit(home, yes, b, "REHEARSAL"); r["after_the_crash"] = client(home, b, "locked", os.path.join(out, "killed"), rehearsal=True); lock(home)
    fresh(); backup(home, "rehearsal"); print("===== killed", flush=True); r["killed"] = attempt(home, b, os.path.join(out, "killed"), yes, True, world, standing, stopped=afterwards, kill_at=50); r["after_the_crash"]["report"] = load(os.path.join(out, "killed", "locked", "report.json"))
    x, y, z = max((p for p, q in o.cells.items() if q[0] != "minecraft:air"), key=lambda p: (p[1], p[0])); fresh(); backup(home, "rehearsal"); print("===== an older building is hurt", flush=True); r["older_building_hurt"] = attempt(home, b, os.path.join(out, "older_building_hurt"), yes, True, world, standing, spoil=dict(at=40, x=x, y=y, z=z, block="minecraft:diamond_block"))
    z0, _ = newest(home); shutil.rmtree(copy); r["restored_from_the_backup"] = wf.restore(z0, copy) == first; r["standing_after_restoring"] = bd.reading(copy, standing); r["world_unchanged"] = wf.fingerprint(world) == first; r["mod_jar_sha256"] = sha(jar()[0]); r["outcomes"] = {k: r[k]["outcome"] for k in ("success", "rollback_without_permit", "killed", "older_building_hurt")}
    whole = lambda q: set(q) == there and q == r["standing"]; runs = [r["success"]["build"], r["rollback_without_permit"]["rollback"], r["killed"]["build"], r["killed"].get("rollback", {})]
    r["passed"] = r["outcomes"] == dict(success="BUILT", rollback_without_permit="RESTORED", killed="RESTORED", older_building_hurt="UNTOUCHED") and r["rollback_unsafe_because"] == [] and all(q["because"] for q in r["refused_places"]) and all(whole(q["files"]["standing_buildings"]) for q in runs) and whole(r["standing_after_restoring"]) and not r["after_the_crash"]["error"] and r["restored_from_the_backup"] and r["world_unchanged"] and any("not given permission" in q for q in real) and all(r[k] for k in ("second_attempt", "refused_without_backup", "refused_without_permission", "refused_in_the_real_world", "refused_when_the_world_is_newer", "refused_with_an_old_permit", "refused_when_a_building_is_not_on_record"))
    save(os.path.join(out, "rehearsal.json"), r); print(r["outcomes"]); print("LULUS" if r["passed"] else "GAGAL"); return r["passed"]
def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ""; world = at(HOME); arg = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else None
    if what == "check": p = load(PERMISSION); bad = ready(HOME, p, bd.find(p["scope"]["structure_id"]), False); print("\n".join("OPEN: "+b for b in bad) or "READY"); sys.exit(1 if bad else 0)
    if what == "backup" and arg: print(json.dumps(backup(HOME, arg), indent=1)); return
    if what == "lock": print("A permit was taken away." if lock(HOME) else "No permit lay in the world."); return
    if what == "rehearse" and arg: out = os.path.abspath(opt("--out", os.path.join(MOD, "QA", "acceptance", "second_building"))); os.makedirs(out, exist_ok=True); sys.exit(0 if rehearse(bd.find(arg), out) else 1)
    if not (what == "build" or what == "rollback" and arg): sys.exit(__doc__)
    b = bd.find(load(PERMISSION)["scope"]["structure_id"] if what == "build" else arg); standing = [o for o in bd.standing() if o.id != b.id]
    if what == "build" and (bad := ready(HOME, load(PERMISSION), b, False)): sys.exit("REFUSED: "+"; ".join(bad))
    out = os.path.abspath(opt("--out", os.path.join(MOD, "QA", "acceptance", "construction_"+b.blueprint))); before = os.path.join(MOD, "build", "prod", "before"); shutil.rmtree(before, ignore_errors=True); os.makedirs(out, exist_ok=True); r = dict(started=time.strftime("%Y-%m-%d %H:%M"))
    if what == "build":
        z, _ = newest(HOME); wf.restore(z, before); r["backup"] = os.path.basename(z)
        def used(): p = dict(load(PERMISSION), status="USED", used_on=r["started"]); open(PERMISSION, "w", encoding="utf-8", newline="\n").write(json.dumps(p, ensure_ascii=False, indent=1)+"\n")
        r.update(attempt(HOME, b, out, load(PERMISSION), False, before, standing, used)); good = r["outcome"] == "BUILT"
    else:                                                                      # the measure is the newest backup in which this building does not stand yet
        r["world_before"] = wf.fingerprint(world)
        for z in sorted(glob.glob(os.path.join(HOME, "backups", "*.zip")), reverse=True):
            shutil.rmtree(before, ignore_errors=True); wf.restore(z, before)
            if not any(b.is_project(q) and q["state"] != "ROLLED_BACK" for q in bd.projects(before)): break
        else: sys.exit("NOT SAFE: no backup shows the ground without this building")
        r["backup"] = os.path.basename(z); r["rollback_unsafe_because"] = unsafe(before, HOME, b)
        if r["rollback_unsafe_because"]: sys.exit("NOT SAFE: "+"; ".join(r["rollback_unsafe_because"]))
        r.update(restore(HOME, b, out, before, standing)); good = r["outcome"] == "RESTORED"
    r["world_after"] = wf.fingerprint(world); save(os.path.join(out, what+".json"), r); print(r["outcome"]); sys.exit(0 if good else 1)
if __name__ == "__main__": main()
