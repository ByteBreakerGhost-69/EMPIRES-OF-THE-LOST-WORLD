"""Surveys the building site of Jingren Gong in a COPY of a world. The world itself is only read; nothing is built, not even in the copy.

  python tools/survey_site.py "D:/path/to/saves/My World" [--x 23970] [--z -2407] [--name survey]
        --more FILE.json      also survey a large area: {"area": [x0, z0, x1, z1], "layers": {block: height}, "lines": FILE, "views": [{"name", "camera"}]}
  python tools/survey_site.py flat | normal [--seed 1]          a new, empty world, to check the instrument

--x and --z are the north-west corner of the 79 x 95 work area; the candidate (24009, -2359) is the centre of its main hall. It is not canonical and is not stored in the mod.
Close Minecraft first: a world that is open is refused. Results: QA/acceptance/site/ (report.json and pictures), and copy.json with the fingerprint of the original before and after.
The game must be prepared once with gradlew build prodMods remapQaJar and run_prod.py --learn."""
import json, os, shutil, subprocess, sys
from world_files import fingerprint, is_open
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(MOD, "build", "prod"); OUT = os.path.join(MOD, "QA", "acceptance", "site"); COPY = "site_copy"
def opt(n, d=None): return sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"): sys.exit(__doc__)
    source, name = sys.argv[1], opt("--name", "survey"); game = os.path.join(P, name); new = source in ("flat", "normal"); before = None
    if not new:
        source = os.path.abspath(source)
        if not os.path.exists(os.path.join(source, "level.dat")): sys.exit("No level.dat there: "+source)
        if os.path.commonpath([source, game]) in (source, game) if os.path.splitdrive(source)[0].lower() == os.path.splitdrive(game)[0].lower() else False: sys.exit("The world and the copy must not lie inside each other")
        if is_open(source): sys.exit("This world is open in Minecraft. Close it first.")
        before = fingerprint(source); free = shutil.disk_usage(P).free
        if free < before["bytes"]*2+(1 << 30): sys.exit(f"Not enough free space for a copy: {before['bytes'] >> 20} MB needed twice")
    shutil.rmtree(os.path.join(game, "saves"), ignore_errors=True); os.makedirs(os.path.join(game, "saves")); shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    if not new:
        copy = os.path.join(game, "saves", COPY); shutil.copytree(source, copy, ignore=shutil.ignore_patterns("session.lock"))
        if fingerprint(copy) != before: sys.exit("The copy differs from the world; stopped before opening it")
    job = dict(world=source if new else COPY, x=int(opt("--x", 23970)), z=int(opt("--z", -2407)), seed=int(opt("--seed", 1)))
    if opt("--overlay"): job["overlay"] = os.path.abspath(opt("--overlay"))
    if opt("--more"): job.update(json.load(open(opt("--more"), encoding="utf-8")))
    order = os.path.join(game, "site.json"); json.dump(job, open(order, "w", encoding="utf-8"))
    subprocess.run([sys.executable, os.path.join(MOD, "tools", "run_prod.py"), name, "--qa", "site", "--site", order, "--size", "1280x720", "--render", opt("--render", "10"), "--seconds", opt("--seconds", "600")])
    if not new:
        after = fingerprint(source); json.dump(dict(original_before=before, original_after=after, original_unchanged=before == after), open(os.path.join(OUT, "copy.json"), "w"), indent=2); print("original world unchanged:", before == after)
if __name__ == "__main__": main()
