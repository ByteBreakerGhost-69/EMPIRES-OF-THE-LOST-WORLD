"""Creates the world of the project from WORLD-CONFIG.json, backs it up and proves that the backup restores. It builds nothing.

  python tools/create_main_world.py [--home FOLDER]

FOLDER holds saves/ and backups/ and lies outside this repository; the default is MAIN_WORLD_CANDIDATE beside it. An existing world is never replaced: the tool stops.
Afterwards the world is a CANDIDATE. Nobody builds in it before the owner approves it as the production world."""
import json, os, shutil, subprocess, sys
import world_files as wf
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(MOD); P = os.path.join(MOD, "build", "prod"); OUT = os.path.join(MOD, "QA", "acceptance", "mainworld"); PLAN = os.path.join(ROOT, "QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK", "QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK", "17_MAIN_WORLD")
def saved(folder):
    """What level.dat itself says, read without Minecraft."""
    d = wf.nbt(os.path.join(folder, "level.dat"))["Data"]; g = d["WorldGenSettings"]; o = g["dimensions"]["minecraft:overworld"]["generator"]
    return dict(level_name=d["LevelName"], minecraft=d["Version"]["Name"], data_version=d["DataVersion"], seed=g["seed"], generate_structures=bool(g["generate_features"]), generator=o["type"], biome=o["settings"]["biome"], layers=[[q["block"], q["height"]] for q in o["settings"]["layers"]], features=bool(o["settings"].get("features", 0)), lakes=bool(o["settings"].get("lakes", 0)), spawn=[d["SpawnX"], d["SpawnY"], d["SpawnZ"]], game_type=d["GameType"], difficulty=d["Difficulty"], commands=bool(d["allowCommands"]), rules=d["GameRules"])
def check(s, c):
    """Differences between the wish and the saved world."""
    g = c["generator"]; want = dict(level_name=c["level_name"], minecraft=c["minecraft"], seed=c["seed"], generate_structures=g["structures"], generator=g["type"], biome=g["biome"], layers=[[q["block"], q["height"]] for q in g["layers_bottom_to_top"]], features=g["features"], lakes=g["lakes"], spawn=[c["spawn"][k] for k in "xyz"], commands=c["commands_allowed"]); bad = [f"{k}: wanted {v}, saved {s[k]}" for k, v in want.items() if s[k] != v]
    bad += [f"rule {k}: wanted {v}, saved {s['rules'].get(k)}" for k, v in c["game_rules"].items() if s["rules"].get(k) != v]; top = g["world_bottom_y"]+sum(h for _, h in want["layers"])-1
    return bad+([f"surface at {top}, wanted {g['surface_block_y']}"] if top != g["surface_block_y"] else [])
def main():
    if "--help" in sys.argv: sys.exit(__doc__)
    home = os.path.abspath(sys.argv[sys.argv.index("--home")+1]) if "--home" in sys.argv else os.path.join(os.path.dirname(ROOT), "MAIN_WORLD_CANDIDATE"); c = json.load(open(os.path.join(PLAN, "WORLD-CONFIG.json"), encoding="utf-8")); world = os.path.join(home, "saves", c["folder"])
    if os.path.commonpath([home, ROOT]) == ROOT: sys.exit("The world must lie outside the repository")
    if os.path.exists(world): sys.exit("There is already a world; nothing was changed: "+world)
    subprocess.run([sys.executable, os.path.join(MOD, "tools", "run_prod.py"), "mainworld", "--fresh", "--qa", "mainworld", "--site", os.path.join(PLAN, "WORLD-CONFIG.json"), "--size", "1280x720", "--render", "4", "--seconds", "300"]); made = os.path.join(P, "mainworld", "saves", c["folder"]); r = json.load(open(os.path.join(OUT, "report.json"), encoding="utf-8"))
    if "error" in r or not os.path.exists(os.path.join(made, "level.dat")): sys.exit("The world was not made: "+str(r.get("error")))
    for d in ("playerdata", "stats", "advancements"): shutil.rmtree(os.path.join(made, d), ignore_errors=True)          # traces of the scripted player in the new, still unused world
    bad = check(saved(made), c)
    if bad: sys.exit("The saved world is not the wanted one: "+"; ".join(bad))
    os.makedirs(os.path.join(home, "backups"), exist_ok=True); shutil.copytree(made, world, ignore=shutil.ignore_patterns("session.lock")); a = wf.fingerprint(made); b = wf.fingerprint(world)
    if a != b: sys.exit("The world changed while it was moved")
    k = wf.backup(world, os.path.join(home, "backups", c["folder"]+"-0001-pristine.zip")); trial = os.path.join(home, "restore-test"); shutil.rmtree(trial, ignore_errors=True); again = wf.restore(os.path.join(home, "backups", k["file"]), trial)
    if again != b: sys.exit("The backup does not restore the same world")
    shutil.rmtree(trial); regions = sorted(f for d, _, q in os.walk(os.path.join(world, "region")) for f in q)
    record = dict(status=c["status"], saved_world=saved(world), fingerprint=b, regions_generated=regions, backup=k, backup_restores_the_same_world=True); json.dump(record, open(os.path.join(PLAN, "WORLD-RECORD.json"), "w", encoding="utf-8", newline="\n"), indent=1); json.dump(dict(status=c["status"], note="Candidate. No construction before the owner approves it as the production world.", fingerprint=b, backup=k), open(os.path.join(home, "WORLD-STATUS.json"), "w", encoding="utf-8", newline="\n"), indent=1); print(json.dumps({x: record[x] for x in ("fingerprint", "regions_generated", "backup")}, indent=1))
if __name__ == "__main__": main()
