"""Builds one approved building in the production world, or in a rehearsal copy that keeps its name.

  python tools/production_build.py check                      is everything ready? reads only
  python tools/production_build.py backup LABEL               a new numbered backup beside the older ones, restored once to prove it
  python tools/production_build.py build --out FOLDER         builds; refuses as long as anything of "check" is open
  python tools/production_build.py rollback --out FOLDER      puts the old ground back; needs no permit
  python tools/production_build.py rehearse --out FOLDER      all of this in a copy that keeps the name of the world

Two things open the lock, and both are needed: the owner's decision in 17_MAIN_WORLD/CONSTRUCTION-PERMISSION.json, and the permit file that this tool then writes into the world. The mod reads the permit again before every piece of work.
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
    if shutil.disk_usage(home).free < 2 << 30: bad.append("less than 2 GB free on the disk")
    return bad
def permit(home, permission, purpose):
    """Written only after ready() found nothing. The place is that of the corner, as the tool in the game takes it."""
    world = os.path.join(home, "saves", FOLDER); f, _ = newest(home); d = os.path.join(world, "empires_construction"); os.makedirs(d, exist_ok=True); a = PLACE["area"]
    p = dict(schema="empires.production_permit/1", purpose=purpose, world=NAME, folder=folder_id(world), blueprint=PLACE["blueprint"], blueprint_sha256=PLACE["blueprint_sha256"], dimension="minecraft:overworld", x=str(a["x_min"]), court_y=str(PLACE["court_y"]), z=str(a["z_min"]), rotation=PLACE["rotation"], approved_by=permission["granted_by"], approved_on=permission["granted_on"], owner_words=permission["owner_words"], backup_sha256=sha(f))
    json.dump(p, open(os.path.join(d, "PRODUCTION_PERMIT.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); return p
def client(home, phase, out, **more):
    """One run of the game in the folder of the world. What the run itself leaves beside the world, and the statistics of its scripted player, are taken away again."""
    world = os.path.join(home, "saves", FOLDER); beside, inside = set(os.listdir(home)), set(os.listdir(world)); order = os.path.join(MOD, "build", "prod", "order.json"); a = PLACE["area"]; json.dump(dict(world=FOLDER, x=a["x_min"], z=a["z_min"], **more), open(order, "w", encoding="utf-8")); t = time.time()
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
def run(home, phase, out, permission, rehearsal, built, before, **more):
    if phase == "production":
        bad = ready(home, permission, rehearsal) if not more.pop("resume", False) else []
        if bad: sys.exit("REFUSED: "+"; ".join(bad))
        if not os.path.exists(os.path.join(home, "saves", FOLDER, "empires_construction", "PRODUCTION_PERMIT.json")): permit(home, permission, "REHEARSAL" if rehearsal else "PRODUCTION")
    if rehearsal: more["rehearsal"] = True
    r = client(home, phase, out, **more); print(json.dumps(r, indent=1), flush=True)
    if "kill_at" in more: return r
    r["files"] = verify(before, home, built); print({k: r["files"][k] for k in ("chunks_compared", "different_blocks", "examples", "building_cells_right", "building_cells_wrong", "block_entities", "entities", "level_data_changed", "unusual_changes", "as_wanted")}, flush=True); r["ok"] = not r["error"] and r["files"]["as_wanted"] and not r["crash_reports"]; return r
def rehearse(out):
    """The way of the production world from beginning to end, in a copy with the same name and the same folder names."""
    global_home = os.path.join(MOD, "build", "prod", "production_home"); world = os.path.join(HOME, "saves", FOLDER); first = wf.fingerprint(world); r = dict(world=first)
    def fresh():
        shutil.rmtree(global_home, ignore_errors=True); shutil.copytree(world, os.path.join(global_home, "saves", FOLDER), ignore=shutil.ignore_patterns("session.lock")); os.makedirs(os.path.join(global_home, "backups"))
        if wf.fingerprint(os.path.join(global_home, "saves", FOLDER)) != first: sys.exit("The copy differs from the world")
    pretend = lambda **k: dict(load(PERMISSION), status="GRANTED", granted=True, granted_by="nobody, this is a rehearsal", granted_on="rehearsal", owner_words="REHEARSAL ONLY, in a copy", scope=dict(load(PERMISSION)["scope"], mod_jar_sha256=sha(jar()[0])), **k); fresh(); copy = os.path.join(global_home, "saves", FOLDER)
    r["refused_without_backup"] = ready(global_home, pretend(), True); r["backup"] = backup(global_home, "rehearsal"); r["refused_without_permission"] = ready(global_home, dict(pretend(), granted=False), True); r["refused_in_the_real_world"] = ready(HOME, pretend(), True); level = os.path.join(copy, "level.dat"); old = open(level, "rb").read(); open(level, "ab").write(b"\0"); r["refused_when_the_world_is_newer"] = ready(global_home, pretend(), True); open(level, "wb").write(old); r["ready"] = ready(global_home, pretend(), True); print(json.dumps(r, indent=1), flush=True)
    if r["ready"]: sys.exit("not ready")
    r["build"] = run(global_home, "production", os.path.join(out, "build"), pretend(), True, True, world, refusals=True); pf = os.path.join(copy, "empires_construction", "PRODUCTION_PERMIT.json"); r["permit"] = {k: v for k, v in load(pf).items() if k != "folder"}; os.remove(pf); r["rollback_without_permit"] = run(global_home, "rollback", os.path.join(out, "rollback"), None, True, False, world)
    fresh(); backup(global_home, "rehearsal"); r["killed"] = run(global_home, "production", os.path.join(out, "killed"), pretend(), True, True, world, kill_at=50); r["resumed"] = run(global_home, "production", os.path.join(out, "resumed"), pretend(), True, True, world, resume=True)
    r["restored_from_the_backup"] = newest(global_home)[1] == first; r["world_unchanged"] = wf.fingerprint(world) == first; r["mod_jar_sha256"] = sha(jar()[0]); r["passed"] = all(r[k].get("ok") for k in ("build", "rollback_without_permit", "resumed")) and r["killed"]["marks"] != [] and r["restored_from_the_backup"] and r["world_unchanged"] and all(r[k] for k in ("refused_without_backup", "refused_without_permission", "refused_in_the_real_world", "refused_when_the_world_is_newer")); json.dump(r, open(os.path.join(out, "rehearsal.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("LULUS" if r["passed"] else "GAGAL"); return r["passed"]
def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ""; out = os.path.abspath(opt("--out", os.path.join(MOD, "QA", "acceptance", "production"))); world = os.path.join(HOME, "saves", FOLDER)
    if what == "check": bad = ready(HOME, load(PERMISSION), False); print("\n".join("OPEN: "+b for b in bad) or "READY"); sys.exit(1 if bad else 0)
    if what == "backup": print(json.dumps(backup(HOME, sys.argv[2]), indent=1)); return
    if what == "rehearse": os.makedirs(out, exist_ok=True); sys.exit(0 if rehearse(out) else 1)
    if what not in ("build", "rollback"): sys.exit(__doc__)
    if what == "build" and (bad := ready(HOME, load(PERMISSION), False)): sys.exit("REFUSED: "+"; ".join(bad))
    before = os.path.join(MOD, "build", "prod", "before"); shutil.rmtree(before, ignore_errors=True); os.makedirs(out, exist_ok=True); r = dict(started=time.strftime("%Y-%m-%d %H:%M"), backup=os.path.basename(newest(HOME)[0]), world_before=wf.fingerprint(world)); wf.restore(newest(HOME)[0] if what == "build" else sorted(glob.glob(os.path.join(HOME, "backups", "*-0001-*.zip")))[0], before)
    r["run"] = run(HOME, "production" if what == "build" else "rollback", out, load(PERMISSION), False, what == "build", before); r["world_after"] = wf.fingerprint(world); json.dump(r, open(os.path.join(out, what+".json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("DONE" if r["run"]["ok"] else "FAILED"); sys.exit(0 if r["run"]["ok"] else 1)
if __name__ == "__main__": main()
