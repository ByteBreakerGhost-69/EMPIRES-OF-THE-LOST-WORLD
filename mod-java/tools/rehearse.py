"""The full rehearsal of a building on copies of the production world. The production world and its backups are only read.

  python tools/rehearse.py WORLD OUT [--stage survey,terrain,construct,palace,crash] [--building ID_OR_FILE] [--overlay FILE]

Every stage gets its own fresh copy, checked against the world by fingerprint. The survey keeps the name of the world, to prove that the tool refuses it; for all other stages the copy is renamed, because the tool never builds in a world with the name of the production world.
Afterwards tools/compare_worlds.py compares the copy with the world, block by block, from the files. The scripted player of these stages holds the time and the weather still, so the game rules of its copies differ; nothing else may. The place is that of a building in the manifest, or of a trial; without --building it is the trial QA/simulation/SECOND-BUILDING.json. It is given here and never stored in the mod. Buildings that already stand in the world stay in the copy, and must be the same afterwards.
OUT/<stage> keeps report.json, compare.json, pictures and a summary of the log."""
import gzip, json, os, re, shutil, struct, subprocess, sys, time
import buildings as bd, compare_worlds as cw, site_check as sc, world_files as wf
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GAME = os.path.join(MOD, "build", "prod", "rehearsal"); COPY = os.path.join(GAME, "saves", "site_copy"); NAME = " - REHEARSAL COPY"
def opt(n, d=None): return sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
def rename(world):
    """Gives the copy another name in level.dat; nothing else in the file changes."""
    for f in ("level.dat", "level.dat_old"):
        p = os.path.join(world, f)
        if not os.path.exists(p): continue
        b = gzip.decompress(open(p, "rb").read()); key = b"\x08\x00\x09LevelName"; i = b.index(key)+len(key); n = struct.unpack(">H", b[i:i+2])[0]; new = (b[i+2:i+2+n].decode()+NAME).encode(); open(p, "wb").write(gzip.compress(b[:i]+struct.pack(">H", len(new))+new+b[i+2+n:]))
    return wf.nbt(os.path.join(world, "level.dat"))["Data"]["LevelName"]
def log_summary(path):
    """Counts of warnings and errors, each kind once, without personal paths."""
    kinds = {}
    for line in open(path, encoding="utf8", errors="replace"):
        m = re.match(r"\[[\d:]+\] \[([^\]]*)/(WARN|ERROR|FATAL)\](?: \(([^)]*)\))?:? ?(.*)", line)
        if m: k = m[2]+" "+re.sub(r"[A-Za-z]:[\\/][^\s'\"]+", "<path>", re.sub(r"\d+", "#", m[4]))[:170]; kinds[k] = kinds.get(k, 0)+1
    return dict(sorted(kinds.items(), key=lambda q: -q[1]))
def client(phase, out, order, seconds):
    t = time.time(); subprocess.run([sys.executable, os.path.join(MOD, "tools", "run_prod.py"), "rehearsal", "--qa", phase, "--site", order, "--out", out, "--size", "1280x720", "--render", opt("--render", "10"), "--seconds", str(seconds)]); log = os.path.join(MOD, "QA", "logs", f"prod-rehearsal-{phase}.log"); s = log_summary(log); text = open(log, encoding="utf8", errors="replace").read(); keep = os.environ.get("REHEARSAL_LOGS")
    if keep: shutil.move(log, os.path.join(keep, os.path.basename(log)))
    else: os.remove(log)
    return dict(phase=phase, seconds=round(time.time()-t), warnings_and_errors=s, crash_reports=len(os.listdir(os.path.join(GAME, "crash-reports"))) if os.path.isdir(os.path.join(GAME, "crash-reports")) else 0, marks=re.findall(r"QA_(?:PAUSED|CRASH)[^\r\n]*", text))
def stage(name, world, out, first):
    if os.path.exists(GAME): shutil.rmtree(GAME)
    os.makedirs(os.path.dirname(COPY)); shutil.copytree(world, COPY, ignore=shutil.ignore_patterns("session.lock")); r = dict(stage=name, copy_equals_world=wf.fingerprint(COPY) == first)
    if not r["copy_equals_world"]: sys.exit("The copy differs from the world")
    r["name_of_the_copy"] = wf.nbt(os.path.join(COPY, "level.dat"))["Data"]["LevelName"] if name == "survey" else rename(COPY); order = os.path.join(GAME, "order.json"); job = dict(world="site_copy", blueprint=PLACE.blueprint, x=PLACE.x, z=PLACE.z)
    if opt("--overlay"): job["overlay"] = os.path.abspath(opt("--overlay"))
    json.dump(job, open(order, "w", encoding="utf-8")); phases = dict(survey=["site"], terrain=["terrain"], construct=["construct"], palace=["palace"], crash=["crash1", "crash2"])[name]
    for p in phases: shutil.rmtree(os.path.join(out, p), ignore_errors=True)
    r["runs"] = [client(p, out, order, 1200) for p in phases]; last = os.path.join(out, phases[-1]); r["error"] = json.load(open(os.path.join(last, "report.json"), encoding="utf-8")).get("error") if os.path.exists(os.path.join(last, "report.json")) else "no report"
    if name != "terrain" or True: c = cw.compare(world, COPY); r["copy_after"] = c
    r["world_unchanged"] = wf.fingerprint(world) == first; json.dump(r, open(os.path.join(last, "stage.json"), "w", encoding="utf-8", newline="\n"), indent=1); print(json.dumps({k: v for k, v in r.items() if k != "copy_after"}, indent=1)); print({k: c[k] for k in ("chunks_compared", "unfinished_chunks", "different_blocks", "examples", "block_entities_changed", "entities", "world_settings_changed", "same_as_original", "left_by_the_tool")}); return not r["error"] and c["blocks_as_wanted"] and set(c["world_settings_changed"]) <= {"GameRules"} and r["world_unchanged"]
def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    world, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    if wf.is_open(world): sys.exit("This world is open in Minecraft. Close it first.")
    global PLACE; PLACE = bd.find(opt("--building", os.path.join(MOD, "QA", "simulation", "SECOND-BUILDING.json"))); open_ = sc.lines(sc.check(PLACE, world))
    if open_: sys.exit("This building cannot stand there: "+"; ".join(open_))
    first = wf.fingerprint(world); os.makedirs(out, exist_ok=True); ok = True
    for s in opt("--stage", "survey,terrain,construct,palace,crash").split(","): print("=====", s, time.strftime("%H:%M:%S"), flush=True); good = stage(s, world, out, first); print("LULUS" if good else "GAGAL", s, flush=True); ok &= good
    print("SEMUA LULUS" if ok else "ADA YANG GAGAL"); sys.exit(0 if ok else 1)
if __name__ == "__main__": main()
