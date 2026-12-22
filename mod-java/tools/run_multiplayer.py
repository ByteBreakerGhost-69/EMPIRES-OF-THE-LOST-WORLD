"""Two ordinary Minecraft clients with the released jar on one PC. The host's integrated server listens on 127.0.0.1 only.
Compares what the two sides recorded and writes QA/acceptance/multiplayer.json."""
import json, os, shutil, subprocess, sys, time
import numpy as np
T = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.dirname(T); S = os.path.join(MOD, "build", "prod", "shared"); A = os.path.join(MOD, "QA", "acceptance")
if "--compare" not in sys.argv:
    shutil.rmtree(S, ignore_errors=True); os.makedirs(S)
    for d in ("host", "guest"): shutil.rmtree(os.path.join(A, d), ignore_errors=True)
    run = lambda n: subprocess.Popen([sys.executable, os.path.join(T, "run_prod.py"), n, "--fresh", "--qa", n, "--xmx", "1100M", "--size", "854x480", "--render", "5", "--seconds", "900"])
    h = run("host"); t = time.time()
    while h.poll() is None and not os.path.exists(os.path.join(S, "published")) and time.time()-t < 400: time.sleep(2)     # start the guest only when the host is up: memory is tight
    if not os.path.exists(os.path.join(S, "published")): h.wait(); sys.exit("host did not come up")
    g = run("guest"); g.wait(); h.wait()
load = lambda *p: json.load(open(os.path.join(*p))); host, guest = load(A, "host", "report.json"), load(A, "guest", "report.json"); out = {"host": host, "guest": guest}
if os.path.exists(os.path.join(S, "track_client")):
    c, s = {}, {}
    for d, f in ((c, "track_client"), (s, "track_server")):
        for t, i, x, z in load(S, f)["rows"]: d.setdefault(i, {})[t] = (x, z)
    m = {}
    for i in c:                                                         # the client shows movement a few ticks late, as every Minecraft client does: find that delay
        a = np.array([(t, *p) for t, p in sorted(c[i].items())]); b = np.array([(t, *p) for t, p in sorted(s[i].items())]); best = None
        for lag in range(0, 16):
            t = a[:, 0]-lag; k = (t >= b[0, 0]) & (t <= b[-1, 0])
            if k.sum() < 10: continue
            e = np.hypot(np.interp(t[k], b[:, 0], b[:, 1])-a[k, 1], np.interp(t[k], b[:, 0], b[:, 2])-a[k, 2]); best = min(best or (9, 0, 0), (float(e.mean()), lag, float(e.max())))
        m[i] = {"walked_blocks_on_server": round(float(np.hypot(*(b[-1, 1:]-b[0, 1:]))), 2), "delay_ticks": best[1], "mean_difference_blocks": round(best[0], 3), "largest_difference_blocks": round(best[2], 3), "samples": len(a)}
    out["movement"] = m
json.dump(out, open(os.path.join(A, "multiplayer.json"), "w"), indent=1); print(json.dumps(out, indent=1))
