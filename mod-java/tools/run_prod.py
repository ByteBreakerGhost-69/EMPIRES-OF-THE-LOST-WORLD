"""Starts the released jar in an ordinary Minecraft 1.21.1 with Fabric Loader: no Gradle, no development classes.

  python tools/run_prod.py --learn                      let Loom start Minecraft once and remember how it is started
  python tools/run_prod.py NAME [--fresh] [--qa PHASE] [--ids A,B] [--xmx 2G] [--size 1920x974] [--render 6] [--site FILE.json] [--out FOLDER] [--home FOLDER] [--session MARK] [--seconds N] [-- extra game args]

Every NAME is its own game folder, build/prod/NAME, with a mods folder that holds exactly what a player installs
(--qa adds the development-only test driver). --home plays in another folder that has its own saves; the mods still come from build/prod/NAME. --seconds stops the game after that time; it only ever stops the process it started."""
import json, os, re, shutil, subprocess, sys, time, glob
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(MOD, "build", "prod"); ARGS = os.path.join(P, "args.json")
OPTIONS = """version:3955
onboardAccessibility:false
skipMultiplayerWarning:true
pauseOnLostFocus:false
tutorialStep:none
joinedFirstServer:true
narrator:0
soundCategory_master:0.0
simulationDistance:5
graphicsMode:1
guiScale:2
maxFps:60
lang:en_us
renderDistance:%d
"""
def opt(name, default=None):
    a = sys.argv[1:sys.argv.index("--")] if "--" in sys.argv else sys.argv[1:]
    return a[a.index(name)+1] if name in a else default
def learn():
    os.makedirs(P, exist_ok=True); g = subprocess.Popen([os.path.join(MOD, "gradlew.bat"), "prodClient", "--console=plain"], cwd=MOD, stdout=open(os.path.join(P, "learn.log"), "w"), stderr=subprocess.STDOUT)
    q = "Get-CimInstance Win32_Process -Filter \"name='java.exe'\" | Where-Object { $_.CommandLine -match 'KnotClient' -or $_.CommandLine -match 'argfile|java-exec|@' } | ForEach-Object { ConvertTo-Json @($_.ProcessId, $_.CommandLine) -Compress }"
    while g.poll() is None:
        out = subprocess.run(["powershell", "-NoProfile", "-Command", q], capture_output=True, text=True).stdout
        for line in out.splitlines():
            pid, cmd = json.loads(line)
            if "GradleDaemon" in cmd or "gradle-wrapper" in cmd: continue
            json.dump({"pid": pid, "command": cmd}, open(ARGS, "w"), indent=1); f = re.search(r'"?@([^"\s]+)', cmd)
            if f: shutil.copy(f[1], os.path.join(P, "args.txt"))
            print("learned from process", pid, len(cmd)); time.sleep(45); subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True); g.wait(); return
        time.sleep(2)
    print("Minecraft did not start; see build/prod/learn.log")
def tokens():
    text = open(os.path.join(P, "args.txt"), encoding="utf8").read() if os.path.exists(os.path.join(P, "args.txt")) else json.load(open(ARGS))["command"]
    return [a.replace("\\\\", "\\").replace('\\"', '"') if t else b for a, b, t in ((m[1] or "", m[2] or "", m[1] is not None) for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|(\S+)', text))]
def prepare(name):
    d = os.path.join(P, name)
    if "--fresh" in sys.argv: shutil.rmtree(d, ignore_errors=True)
    shutil.rmtree(os.path.join(d, "mods"), ignore_errors=True); shutil.copytree(os.path.join(P, "mods"), os.path.join(d, "mods"))
    if opt("--qa"): shutil.copy(max(glob.glob(os.path.join(P, "empires-qa-*.jar")), key=os.path.getmtime), os.path.join(d, "mods"))
    open(os.path.join(opt("--home", d), "options.txt"), "w").write(OPTIONS % int(opt("--render", 6))); return d
def command(name, d):
    t = tokens(); java = json.load(open(ARGS))["command"]; java = re.match(r'"([^"]+)"|(\S+)', java); java = java[1] or java[2]
    t = [a for a in t if a not in (java, java+".exe") and not a.startswith(("-Dfabric.addMods", "-Dfabric.development", "-Xmx", "@"))]; main = next(i for i, a in enumerate(t) if a.endswith("KnotClient"))
    game = t[main+1:]
    for k in ("--gameDir", "--username", "--width", "--height"):
        while k in game: i = game.index(k); del game[i:i+2]
    w, h = opt("--size", "1920x974").split("x"); qa = opt("--qa"); shared = os.path.abspath(opt("--out", os.path.join(MOD, "QA", "acceptance")))
    props = [f"-Dempires.qa.phase={qa}", f"-Dempires.qa.out={shared}", f"-Dempires.qa.ids={opt('--ids', '')}", f"-Dempires.qa.shared={os.path.join(P, 'shared')}", f"-Dempires.qa.site={opt('--site', '')}"] if qa else []
    if opt("--session"): props.append("-Dempires.construction.session="+opt("--session"))
    if opt("--home"): props.append("-Dfabric.modsFolder="+os.path.join(d, "mods"))
    return [java, "-Xmx"+opt("--xmx", "2G"), *props, *t[:main+1], *game, "--gameDir", opt("--home", d), "--username", "Tester_"+name[:8], "--width", w, "--height", h, *(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])]
if __name__ == "__main__":
    if "--learn" in sys.argv: learn(); sys.exit()
    name = sys.argv[1]; d = prepare(name); log = os.path.join(MOD, "QA", "logs", "prod-"+name+(("-"+opt("--qa")) if opt("--qa") else "")+".log"); started = time.time()
    p = subprocess.Popen(command(name, d), cwd=opt("--home", d), stdout=open(log, "w", encoding="utf8"), stderr=subprocess.STDOUT)
    try: p.wait(float(opt("--seconds", 1500))); end = f"exit code {p.returncode}"
    except subprocess.TimeoutExpired: p.kill(); end = "stopped by this script after the set time"
    text = open(log, encoding="utf8", errors="replace").read(); print(name, end, f"{time.time()-started:.0f} s"); crash = glob.glob(os.path.join(opt("--home", d), "crash-reports", "*")); print("crash reports:", crash or "none")
    for line in text.splitlines():
        if re.search(r"QA_CRASH|Loading Minecraft|Loading \d+ mods|- (empires|geckolib|fabric-api) |Loaded \d+ characters|QA_FINISHED|joined the game|Exception|/ERROR\]|empires.*WARN", line): print("  ", line[:200])
