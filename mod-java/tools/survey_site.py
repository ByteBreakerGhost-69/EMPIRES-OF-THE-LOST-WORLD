"""Surveys the building site of Jingren Gong in a COPY of a world. The world itself is only read; nothing is built, not even in the copy.

  python tools/survey_site.py "D:/path/to/saves/My World" [--x 23970] [--z -2407] [--name survey]
  python tools/survey_site.py flat | normal [--seed 1]          a new, empty world, to check the instrument

--x and --z are the north-west corner of the 79 x 95 work area; the candidate (24009, -2359) is the centre of its main hall. It is not canonical and is not stored in the mod.
Close Minecraft first: a world that is open is refused. Results: QA/acceptance/site/ (report.json and pictures), and copy.json with the fingerprint of the original before and after.
The game must be prepared once with gradlew build prodMods remapQaJar and run_prod.py --learn."""
import hashlib, json, os, shutil, subprocess, sys
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(MOD, "build", "prod"); OUT = os.path.join(MOD, "QA", "acceptance", "site"); COPY = "site_copy"
def opt(n, d=None): return sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
def fingerprint(folder):
    """SHA-256 over the name and content of every file except the lock."""
    h, n, size = hashlib.sha256(), 0, 0
    for d, sub, files in os.walk(folder):
        sub.sort()
        for f in sorted(files):
            if f == "session.lock": continue
            p = os.path.join(d, f); h.update(os.path.relpath(p, folder).replace("\\", "/").encode()+b"\0")
            with open(p, "rb") as q:
                while b := q.read(1 << 20): h.update(b); size += len(b)
            n += 1
    return dict(sha256=h.hexdigest(), files=n, bytes=size)
def is_open(folder):
    """Minecraft holds a lock on session.lock as long as the world is open."""
    f = os.path.join(folder, "session.lock")
    if not os.path.exists(f): return False
    import msvcrt
    try:
        with open(f, "rb") as q: msvcrt.locking(q.fileno(), msvcrt.LK_NBLCK, 1); q.seek(0); msvcrt.locking(q.fileno(), msvcrt.LK_UNLCK, 1)
        return False
    except OSError: return True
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
    order = os.path.join(game, "site.json"); json.dump(job, open(order, "w", encoding="utf-8"))
    subprocess.run([sys.executable, os.path.join(MOD, "tools", "run_prod.py"), name, "--qa", "site", "--site", order, "--size", "1280x720", "--render", "10", "--seconds", opt("--seconds", "600")])
    if not new:
        after = fingerprint(source); json.dump(dict(original_before=before, original_after=after, original_unchanged=before == after), open(os.path.join(OUT, "copy.json"), "w"), indent=2); print("original world unchanged:", before == after)
if __name__ == "__main__": main()
