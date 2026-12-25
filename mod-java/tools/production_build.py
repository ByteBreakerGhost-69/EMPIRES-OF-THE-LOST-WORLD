"""Builds one approved building in the production world, or in a rehearsal copy that keeps its name.

  python tools/production_build.py check                      is everything ready? reads only
  python tools/production_build.py backup LABEL               a new numbered backup beside the older ones, restored once to prove it
  python tools/production_build.py build --out FOLDER         one attempt; refuses as long as anything of "check" is open
  python tools/production_build.py rollback --out FOLDER      puts the old ground back; needs no permit
  python tools/production_build.py rehearse --out FOLDER      all of this in a copy that keeps the name of the world

Two things open the lock, and both are needed: the owner's decision in 17_MAIN_WORLD/CONSTRUCTION-PERMISSION.json, and the permit file that this tool then writes into the world. The mod reads the permit again before every piece of work.
One permission is one attempt. Afterwards the world is locked again, whatever happened, and nothing is ever continued by itself. After a failure the footprint of the building is put back, but only if the files prove that this is safe: every cell holds either the old ground or the blueprint, nothing around it changed, and the backup of the tool is whole. Otherwise nothing more is touched.
The place comes from FORBIDDEN_CITY_PLACEMENT_MANIFEST.json. After the game has closed, the files of the world are compared with the blueprint and with the flat ground around it, without Minecraft and without the mod."""
import glob, hashlib, json, os, shutil, subprocess, sys, time
import compare_worlds as cw, rehearse as rh, world_files as wf
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(MOD); PACK = os.path.join(ROOT, *["QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK"]*2); HOME = os.path.join(os.path.dirname(ROOT), "MAIN_WORLD_CANDIDATE"); PLAN = os.path.join(PACK, "17_MAIN_WORLD")
load = lambda p: json.load(open(p, encoding="utf-8")); PLACE = load(os.path.join(PACK, "08_DATA", "FORBIDDEN_CITY_PLACEMENT_MANIFEST.json"))["placements"][0]; FOLDER = load(os.path.join(PLAN, "WORLD-CONFIG.json"))["folder"]; NAME = load(os.path.join(PLAN, "WORLD-CONFIG.json"))["level_name"]; BLUE = os.path.join(PACK, "09_BLUEPRINTS", "JINGREN_GONG", "jingren_gong.voxels.json"); PERMISSION = os.path.join(PLAN, "CONSTRUCTION-PERMISSION.json")
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest(); opt = lambda n, d=None: sys.argv[sys.argv.index(n)+1] if n in sys.argv else d; jar = lambda: glob.glob(os.path.join(MOD, "build", "prod", "mods", "empires-lost-world-*.jar"))
def folder_id(world): return hashlib.sha256(os.path.realpath(world).replace("\\", "/").lower().encode()).hexdigest()
def newest(home):
    """The backup with the highest number, and the fingerprint of the world it restores."""
    z = sorted(glob.glob(os.path.join(home, "backups", FOLDER+"-[0-9][0-9][0-9][0-9]-*.zip")))
    if not z: return None, None
    trial = os.path.join(home, "restore-test"); shutil.rmtree(trial, ignore_errors=True)
    try: return z[-1], wf.restore(z[-1], trial)
    finally: shutil.rmtree(trial, ignore_errors=True)
def backup(home, label):
    z = glob.glob(os.path.join(home, "backups", FOLDER+"-[0-9][0-9][0-9][0-9]-*.zip")); n = max([int(os.path.basename(f)[len(FOLDER)+1:len(FOLDER)+5]) for f in z], default=0)+1; world = os.path.join(home, "saves", FOLDER)
    if wf.is_open(world): sys.exit("The world is open in Minecraft. Close it first.")
    os.makedirs(os.path.join(home, "backups"), exist_ok=True); k = wf.backup(world, os.path.join(home, "backups", f"{FOLDER}-{n:04d}-{label}.zip")); f, again = newest(home)
    if os.path.basename(f) != k["file"] or again != wf.fingerprint(world): sys.exit("The new backup does not restore the world")
    return dict(k, restores_the_same_world=True)
def projects(world):
    d = os.path.join(world, "empires_construction"); return [dict(load(os.path.join(d, n, "project.json")), folder=n) for n in sorted(os.listdir(d)) if ".old" not in n and os.path.exists(os.path.join(d, n, "project.json"))] if os.path.isdir(d) else []
def lock(home):
    """Takes the permit out of the world and returns what it said."""
    f = os.path.join(home, "saves", FOLDER, "empires_construction", "PRODUCTION_PERMIT.json")
    if not os.path.exists(f): return None
    p = {k: v for k, v in load(f).items() if k != "folder"}; os.remove(f); return p
def ready(home, permission, rehearsal):
    """Everything that still stands in the way, in the order of the work."""
    world = os.path.join(home, "saves", FOLDER); bad = []; b = load(BLUE); real = os.path.realpath(home) == os.path.realpath(HOME)
    if not os.path.exists(os.path.join(world, "level.dat")): return ["there is no world"]
    if wf.is_open(world): return ["the world is open in Minecraft"]
    if rehearsal and real: return ["a rehearsal never runs in the production world"]
    if wf.nbt(os.path.join(world, "level.dat"))["Data"]["LevelName"] != NAME: bad.append("the world has another name")
    if PLACE["status"] != "ACCEPTED" or (PLACE["blueprint_sha256"], PLACE["geometry_revision"]) != (b["sha256_expected"], b["geometry_revision"]): bad.append("the approved place does not belong to this blueprint")
    s = permission["scope"]; a = PLACE["anchor"]
    if (s["structure_id"], s["x"], s["z"], s["blueprint_sha256"]) != (PLACE["structure_id"], a["x"], a["z"], PLACE["blueprint_sha256"]): bad.append("the permission is about another building or place")
    if not permission["granted"] or permission["status"] != "GRANTED" or not all(str(permission[k] or "").strip() for k in ("granted_by", "granted_on", "owner_words")): bad.append("the owner has not given permission to build")
    if len(jar()) != 1 or sha(jar()[0]) != s["mod_jar_sha256"]: bad.append("the mod is not the one that was rehearsed")
    f, again = newest(home)
    if not f: bad.append("there is no backup")
    elif again != wf.fingerprint(world): bad.append("the newest backup is older than the world")
    if [q for q in projects(world) if q["state"] != "ROLLED_BACK"]: bad.append("a building project is already in the world; it is not continued")
    if shutil.disk_usage(home).free < 2 << 30: bad.append("less than 2 GB free on the disk")
    return bad
def permit(home, permission, purpose):
    """Written only after ready() found nothing. The place is that of the corner, as the tool in the game takes it."""
    world = os.path.join(home, "saves", FOLDER); f, _ = newest(home); d = os.path.join(world, "empires_construction"); os.makedirs(d, exist_ok=True); a = PLACE["area"]
    p = dict(schema="empires.production_permit/1", purpose=purpose, world=NAME, folder=folder_id(world), blueprint=PLACE["blueprint"], blueprint_sha256=PLACE["blueprint_sha256"], dimension="minecraft:overworld", x=str(a["x_min"]), court_y=str(PLACE["court_y"]), z=str(a["z_min"]), rotation=PLACE["rotation"], approved_by=permission["granted_by"], approved_on=permission["granted_on"], owner_words=permission["owner_words"], backup_sha256=sha(f))
    json.dump(p, open(os.path.join(d, "PRODUCTION_PERMIT.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); return p
def client(home, phase, out, **more):
    """One run of the game in the folder of the world. What the run itself leaves beside the world, and the statistics of its scripted player, are taken away again."""
    world = os.path.join(home, "saves", FOLDER); beside, inside = set(os.listdir(home)), set(os.listdir(world)); order = os.path.join(MOD, "build", "prod", "order.json"); a = PLACE["area"]; f = os.path.join(out, phase, "report.json"); os.path.exists(f) and os.remove(f); json.dump(dict(world=FOLDER, x=a["x_min"], z=a["z_min"], **more), open(order, "w", encoding="utf-8")); t = time.time()
    subprocess.run([sys.executable, os.path.join(MOD, "tools", "run_prod.py"), "production", "--qa", phase, "--site", order, "--out", out, "--home", home, "--size", "1280x720", "--render", "10", "--seconds", "900"]); log = os.path.join(MOD, "QA", "logs", f"prod-production-{phase}.log"); text = open(log, encoding="utf8", errors="replace").read(); crash = os.path.join(home, "crash-reports")
    r = dict(phase=phase, seconds=round(time.time()-t), warnings_and_errors=rh.log_summary(log), crash_reports=len(os.listdir(crash)) if os.path.isdir(crash) else 0, marks=rh.re.findall(r"QA_CRASH[^\r\n]*", text)); keep = os.environ.get("REHEARSAL_LOGS"); shutil.move(log, os.path.join(keep, f"production-{int(t)}-{phase}.log")) if keep else os.remove(log)
    for f in set(os.listdir(home))-beside-{"crash-reports"}: p = os.path.join(home, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for f in {"playerdata", "stats", "advancements"} & set(os.listdir(world))-inside: shutil.rmtree(os.path.join(world, f))
    f = os.path.join(out, phase, "report.json"); r["error"] = load(f).get("error") if os.path.exists(f) else "no report"; return r
def building():
    """The blueprint as world cells, read here on its own: {(x, y, z): (name, properties)}, and the area it controls."""
    d = load(BLUE); a = PLACE["area"]; x0, z0, up = a["x_min"], a["z_min"], PLACE["court_y"]-64; cells = {}
    parse = lambda s: (s.split("[")[0], dict(q.split("=") for q in s[s.index("[")+1:-1].split(",")) if "[" in s else {}); pal = [parse(s) for s in d["palette"]]
    for y, runs in d["layers"].items():
        for z, x, n, k, *_ in runs:
            for i in range(n): cells[x0+x+i, int(y)+up, z0+z] = pal[k]
    return cells, (x0, z0, a["x_max_exclusive"], a["z_max_exclusive"]), d
PACKS = {"vanilla", "fabric", "empires", "fabric-convention-tags-v2"}
def level_changes(before, after):
    """Names of the settings that changed, and those among them that ordinary playing does not explain."""
    a, b = before["Data"], after["Data"]; all_ = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k)); odd = [k for k in all_ if k not in USUAL]
    if "DataPacks" in odd and set(b.get("DataPacks", {}).get("Enabled", [])) == PACKS: odd.remove("DataPacks")               # the game itself notes the installed mods when it opens a world
    p, q = a.get("Player", {}), b.get("Player", {}); return all_, odd+[f"Player.{k}" for k in ("Pos", "Rotation", "Dimension", "playerGameType", "Inventory", "SpawnX") if p.get(k) != q.get(k)]
USUAL = {"Time", "DayTime", "LastPlayed", "Player", "clearWeatherTime", "rainTime", "raining", "thunderTime", "thundering", "ScheduledEvents", "DragonFight", "WanderingTraderSpawnChance", "WanderingTraderSpawnDelay", "ServerBrands", "WasModded"}
def verify(before, home, built):
    """Reads every stored chunk of the world: outside the building the flat ground of the backup, inside exactly the blueprint."""
    world = os.path.join(home, "saves", FOLDER); r = cw.compare(before, world, building()[:2] if built else None); r["level_data_changed"], r["unusual_changes"] = level_changes(wf.nbt(os.path.join(before, "level.dat")), wf.nbt(os.path.join(world, "level.dat"))); r["as_wanted"] = r["same_as_original"] and not r["unusual_changes"]; return r
def unsafe(before, home):
    """Reasons why putting the footprint back could destroy something, found in the files alone. Empty means that it is safe."""
    world = os.path.join(home, "saves", FOLDER); a = PLACE["area"]
    try:
        if wf.is_open(world): return ["the world is still open"]
        q = projects(world)
        if len(q) != 1: return [f"{len(q)} building projects in the world instead of one"]
        q, bad = q[0], []
        if (q["blueprint"], q["sha256"], q["x"], q["z"], q["court_y"], q["rotation"], q["dimension"]) != (PLACE["blueprint"], PLACE["blueprint_sha256"], a["x_min"], a["z_min"], PLACE["court_y"], PLACE["rotation"], "minecraft:overworld"): bad.append("the project is not this building at this place")
        s = wf.nbt(os.path.join(world, "empires_construction", q["folder"], "backup.nbt")); x0, y0, z0, x1, y1, z1 = s["box"]; n = (x1-x0+1)*(z1-z0+1); old = cw.blocks(next(c for _, _, c in cw.chunks(before) if c["Status"] == "minecraft:full")); back = {v: k for k, v in cw.NAMES.items()}; ground = {sy*16+y: back[int(v[y*256])] for sy, v in old.items() for y in range(16)}
        names = [p["Name"]+("["+",".join(f"{k}={v}" for k, v in sorted(p["Properties"].items()))+"]" if "Properties" in p else "") for p in s["palette"]]
        if (x0, z0, x1+1, z1+1) != building()[1] or len(s["states"]) != n*(y1-y0+1) or s["block_entities"] or any({names[k] for k in s["states"][i*n:i*n+n]} != {ground.get(y0+i, "minecraft:air")} for i in range(y1-y0+1)): bad.append("the backup of the tool does not hold the old ground of the footprint")
        r = cw.compare(before, world, building()[:2]); foreign = r["building_cells_wrong"]-r["building_cells_still_old"]
        if foreign: bad.append(f"{foreign} cells hold neither the old ground nor the blueprint: "+"; ".join(r["foreign_examples"]))
        if r["different_blocks"]: bad.append(f"{r['different_blocks']} other blocks changed: "+"; ".join(r["examples"][:3]))
        if r["entities"]: bad.append(f"{r['entities']} creatures or things lie in the world")
        return bad
    except Exception as e: return [f"the files cannot be judged: {type(e).__name__} {e}"]
def play(home, phase, out, before, built, **more):
    """One run of the game and the comparison of the files after it."""
    p = wf.nbt(os.path.join(before, "level.dat"))["Data"].get("Player", {}); stand = {"stand": p["Pos"]+p["Rotation"]} if p else {}; r = client(home, phase, out, **stand, **more); print(json.dumps(r, indent=1), flush=True)
    try: r["files"] = verify(before, home, built); r["ok"] = not r["error"] and r["files"]["as_wanted"] and not r["crash_reports"]; print({k: r["files"][k] for k in ("chunks_compared", "different_blocks", "examples", "building_cells_right", "building_cells_wrong", "building_cells_still_old", "entities", "unusual_changes", "as_wanted")}, flush=True)
    except Exception as e: r["files"], r["ok"] = dict(cannot_be_read=f"{type(e).__name__} {e}"), False
    return r
def attempt(home, out, permission, rehearsal, before, started=lambda: None, **more):
    """One attempt: BUILT, or stopped as RESTORED, NOTHING_PLACED, UNTOUCHED (a rollback would not be safe) or ROLLBACK_FAILED. It never tries again."""
    bad = ready(home, permission, rehearsal); trial = dict(rehearsal=True) if rehearsal else {}
    if bad: sys.exit("REFUSED: "+"; ".join(bad))
    started(); permit(home, permission, "REHEARSAL" if rehearsal else "PRODUCTION"); r = {}
    try: r["build"] = play(home, "production", out, before, True, **trial, **more)
    finally: r["permit"] = lock(home)
    if r["build"]["ok"]: return dict(r, outcome="BUILT")
    print("STOPPED. Nothing is continued.", flush=True); world = os.path.join(home, "saves", FOLDER)
    if not wf.is_open(world) and not projects(world) and "cannot_be_read" not in r["build"]["files"] and cw.compare(before, world)["different_blocks"] == 0: return dict(r, outcome="NOTHING_PLACED")
    r["rollback_unsafe_because"] = unsafe(before, home)
    if r["rollback_unsafe_because"]: return dict(r, outcome="UNTOUCHED")
    r["rollback"] = play(home, "rollback", out, before, False, **trial); return dict(r, outcome="RESTORED" if r["rollback"]["ok"] else "ROLLBACK_FAILED")
def rehearse(out):
    """The way of the production world from beginning to end, in a copy with the same name and the same folder names."""
    global_home = os.path.join(MOD, "build", "prod", "production_home"); world = os.path.join(HOME, "saves", FOLDER); first = wf.fingerprint(world); r = dict(world=first)
    def fresh():
        shutil.rmtree(global_home, ignore_errors=True); shutil.copytree(world, os.path.join(global_home, "saves", FOLDER), ignore=shutil.ignore_patterns("session.lock")); os.makedirs(os.path.join(global_home, "backups"))
        if wf.fingerprint(os.path.join(global_home, "saves", FOLDER)) != first: sys.exit("The copy differs from the world")
    pretend = lambda **k: dict(load(PERMISSION), status="GRANTED", granted=True, granted_by="nobody, this is a rehearsal", granted_on="rehearsal", owner_words="REHEARSAL ONLY, in a copy", scope=dict(load(PERMISSION)["scope"], mod_jar_sha256=sha(jar()[0])), **k); fresh(); copy = os.path.join(global_home, "saves", FOLDER)
    r["refused_without_backup"] = ready(global_home, pretend(), True); r["backup"] = backup(global_home, "rehearsal"); r["refused_without_permission"] = ready(global_home, dict(pretend(), granted=False), True); r["refused_in_the_real_world"] = ready(HOME, pretend(), True); level = os.path.join(copy, "level.dat"); old = open(level, "rb").read(); open(level, "ab").write(b"\0"); r["refused_when_the_world_is_newer"] = ready(global_home, pretend(), True); open(level, "wb").write(old); r["ready"] = ready(global_home, pretend(), True); print(json.dumps(r, indent=1), flush=True)
    if r["ready"]: sys.exit("not ready")
    r["success"] = attempt(global_home, os.path.join(out, "built"), pretend(), True, world, refusals=True); r["second_attempt"] = ready(global_home, pretend(), True); r["rollback_unsafe_because"] = unsafe(world, global_home); r["rollback_without_permit"] = play(global_home, "rollback", os.path.join(out, "rollback"), world, False, rehearsal=True)
    for name, how in (("killed", dict(kill_at=50)), ("foreign_block", dict(foreign_at=40)), ("wrong_result", dict(break_at_end=True))): fresh(); backup(global_home, "rehearsal"); print("=====", name, flush=True); r[name] = attempt(global_home, os.path.join(out, name), pretend(), True, world, **how); r[name]["locked_again"] = not os.path.exists(os.path.join(copy, "empires_construction", "PRODUCTION_PERMIT.json"))
    r["restored_from_the_backup"] = newest(global_home)[1] == first; r["world_unchanged"] = wf.fingerprint(world) == first; r["mod_jar_sha256"] = sha(jar()[0]); r["outcomes"] = {k: r[k]["outcome"] for k in ("success", "killed", "foreign_block", "wrong_result")}
    r["passed"] = r["outcomes"] == dict(success="BUILT", killed="RESTORED", foreign_block="UNTOUCHED", wrong_result="RESTORED") and r["rollback_unsafe_because"] == [] and r["rollback_without_permit"]["ok"] and all(r[k]["locked_again"] for k in ("killed", "foreign_block", "wrong_result")) and r["restored_from_the_backup"] and r["world_unchanged"] and all(r[k] for k in ("second_attempt", "refused_without_backup", "refused_without_permission", "refused_in_the_real_world", "refused_when_the_world_is_newer"))
    json.dump(r, open(os.path.join(out, "rehearsal.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(r["outcomes"]); print("LULUS" if r["passed"] else "GAGAL"); return r["passed"]
def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ""; out = os.path.abspath(opt("--out", os.path.join(MOD, "QA", "acceptance", "production"))); world = os.path.join(HOME, "saves", FOLDER)
    if what == "check": bad = ready(HOME, load(PERMISSION), False); print("\n".join("OPEN: "+b for b in bad) or "READY"); sys.exit(1 if bad else 0)
    if what == "backup": print(json.dumps(backup(HOME, sys.argv[2]), indent=1)); return
    if what == "rehearse": os.makedirs(out, exist_ok=True); sys.exit(0 if rehearse(out) else 1)
    if what not in ("build", "rollback"): sys.exit(__doc__)
    if what == "build" and (bad := ready(HOME, load(PERMISSION), False)): sys.exit("REFUSED: "+"; ".join(bad))
    out = os.path.abspath(opt("--out", os.path.join(MOD, "QA", "acceptance", "first_construction"))); before = os.path.join(MOD, "build", "prod", "before"); shutil.rmtree(before, ignore_errors=True); os.makedirs(out, exist_ok=True); r = dict(started=time.strftime("%Y-%m-%d %H:%M"), backup=os.path.basename(newest(HOME)[0]), world_before=wf.fingerprint(world)); wf.restore(newest(HOME)[0] if what == "build" else sorted(glob.glob(os.path.join(HOME, "backups", "*-0001-*.zip")))[0], before)
    if what == "build":
        def used(): p = dict(load(PERMISSION), status="USED", used_on=r["started"]); open(PERMISSION, "w", encoding="utf-8", newline="\n").write(json.dumps(p, ensure_ascii=False, indent=1)+"\n")
        r.update(attempt(HOME, out, load(PERMISSION), False, before, used)); good = r["outcome"] == "BUILT"
    else:
        r["rollback_unsafe_because"] = unsafe(before, HOME)
        if r["rollback_unsafe_because"]: sys.exit("NOT SAFE: "+"; ".join(r["rollback_unsafe_because"]))
        r["rollback"] = play(HOME, "rollback", out, before, False); good = r["rollback"]["ok"]; r["outcome"] = "RESTORED" if good else "ROLLBACK_FAILED"
    r["world_after"] = wf.fingerprint(world); json.dump(r, open(os.path.join(out, what+".json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(r["outcome"]); sys.exit(0 if good else 1)
if __name__ == "__main__": main()
