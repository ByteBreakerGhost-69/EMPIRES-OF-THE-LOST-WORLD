"""blender -b --python produce.py -- ID... [--quick]   build -> save -> reopen and check -> GLB round trip -> renders, one character after another.
--quick: build and render front/back/threequarter only, into the scratch folder given by QUICK_DIR."""
import sys, os, json, time, traceback
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); ROOT = os.path.abspath(os.path.join(H, "..", ".."))
import bpy, factory, qa_export, importlib
from roster import BY
a = sys.argv[sys.argv.index("--")+1:]; quick = "--quick" in a; ids = [x for x in a if not x.startswith("--")]
from produce_lib import shoot
PEAK = {"PRESENT": 25, "WORK": 13, "GUARD": 20, "STRIKE": 9, "DRAW": 29, "AIM": 25, "POINT": 20, "GREET": 20, "RIDE": 13}
for i in ids:
    s = BY[i]; t = time.time(); out = os.path.join(ROOT, "CHARACTERS", s["cat"], i)
    if "--skip-done" in a and os.path.exists(os.path.join(out, "qa.json")): continue
    try:
        greet = ("CURTSY", 20) if s.get("female") else ("SALUTE_KNEEL", 25) if s.get("greet") == "one_knee" else ("KOWTOW", 47)
        acts = [f"threequarter:WALK@7", f"threequarter:{s.get('act','PRESENT')}@{PEAK[s.get('act','PRESENT')]}", f"threequarter:{greet[0]}@{greet[1]}"]
        if quick:
            q = os.path.join(os.environ["QUICK_DIR"], i); os.makedirs(q, exist_ok=True); factory.build(s, q); shoot(q, ["front", "back", "threequarter"]+(acts if "--acts" in a else [])); print("QUICK", i, round(time.time()-t, 1), flush=True); continue
        C = factory.build(s, out); json.dump({k: v for k, v in s.items() if not k.startswith("_")}, open(os.path.join(out, "scripts", "spec.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
        t1 = time.time(); f = os.path.join(out, i+".blend"); bpy.ops.wm.open_mainfile(filepath=f); shoot(os.path.join(out, "renders"), ["front", "back", "left", "right", "threequarter", "head"]); shoot(os.path.join(out, "renders"), acts, zoom=1.3 if any((x if isinstance(x, str) else x[0]) in factory.LONG for x in (s.get("right"), s.get("left")) if x) else 1)
        bpy.ops.wm.open_mainfile(filepath=f); t2 = time.time(); r = qa_export.check(out); print("DONE", i, round(t1-t, 1), round(t2-t1, 1), round(time.time()-t2, 1), "ISSUES" if r["issues"] else "ok", r["issues"], flush=True)
    except Exception: print("FAILED", i, traceback.format_exc()[-900:], flush=True)
sys.stdout.flush(); os._exit(0)      # skip Blender's EEVEE teardown, which crashes in background mode on this PC
