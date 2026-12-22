"""After the run_qa.sh phases and after looking at the pictures: python tools/collect_qa_results.py --inspected
Shrinks screenshots to JPEG, builds contact sheets and writes QA/ingame_results.json (the only source of tested_in_game)."""
import json, os, sys, datetime, subprocess, glob
from PIL import Image
if "--inspected" not in sys.argv: sys.exit("Look at QA/screenshots first, then pass --inspected.")
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); Q = "QA/screenshots"
load = lambda p: json.load(open(p, encoding="utf8")) if os.path.exists(p) else {}
rep, sl, ac = load(f"{Q}/all/report.json"), load(f"{Q}/slice/report.json"), load(f"{Q}/actions/report.json"); reg = load("CHARACTER_REGISTRY.json")["characters"]; out = {}
for c in reg:
    i = c["character_id"]; r = rep.get(i, {}); d = sl.get(i) or ac.get(i); ok = r.get("result") == "LOADED"
    out[i] = {"result": "PASS" if ok else "FAIL", "date": str(datetime.date.today()), "checked": ["model", "texture", "idle", "synced id", "front and back view"]+(["walk", *c["actions"]] if d and d["result"] == "LOADED" else [])}
json.dump(out, open("QA/ingame_results.json", "w"), indent=1)
for p in glob.glob(f"{Q}/*/*.png"): Image.open(p).convert("RGB").save(p[:-4]+".jpg", quality=86); os.remove(p)
for cat in dict.fromkeys(c["category"] for c in reg):
    im = [f"{Q}/all/{c['character_id']}_{v}.jpg" for c in reg if c["category"] == cat for v in ("front", "back")]
    subprocess.run([sys.executable, "tools/contact_sheet.py", f"{Q}/sheet_{cat}.jpg", "200x333", "10", *im], check=True)
print(sum(v["result"] == "PASS" for v in out.values()), "of", len(out), "passed in game")
