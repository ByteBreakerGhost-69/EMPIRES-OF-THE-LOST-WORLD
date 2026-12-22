"""Builds mod-java/CHARACTER_REGISTRY.json from the production registry and the conversion records. Run after converting."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.dirname(HERE); PACK = os.path.dirname(MOD)
rid = lambda i: i.lower().replace("-", "_"); load = lambda p: json.load(open(p, encoding="utf8"))
src = load(os.path.join(PACK, "CHARACTER_PRODUCTION", "MASTER_REGISTRY", "CHARACTER_MASTER_REGISTRY.json"))["characters"]
tested = load(p) if os.path.exists(p := os.path.join(MOD, "QA", "ingame_results.json")) else {}
approved = set(load(p)["characters"]) if os.path.exists(p := os.path.join(MOD, "QA", "owner_approval.json")) else set()
GREET = ("salute_kneel", "curtsy", "bow", "court_audience"); out, missing = [], []
for c in src:
    i, r = c["character_id"], rid(c["character_id"]); f = os.path.join(MOD, "QA", "conversion", r+".json")
    if not os.path.exists(f): missing.append(i); continue
    q = load(f); actions = [a for a in sorted(q["actions"]) if a not in ("idle", "walk")]; blend = q["source_blend"]
    out.append({"character_id": i, "name": c["name"], "name_zh": c["chinese_name"], "pinyin": c["pinyin"], "identity": c["identity"], "category": c["category"].lower(), "role": c["position"], "variant_of": c["variant_of"] or None,
        "model": f"empires:geo/{r}.geo.json", "texture": f"empires:textures/entity/{r}.png", "animation": f"empires:animations/{r}.animation.json", "scale": 1.0,
        "actions": actions, "action_seconds": {a: q["actions"][a]["seconds"] for a in actions}, "greeting": next(g for g in GREET if g in actions),
        "status": {"audited": True, "converted": True, "integrated": True, "tested_in_game": tested.get(i, {}).get("result", "NOT_TESTED"), "owner_approved": i in approved},
        "source": {"blend": blend, "glb": blend.rsplit("/", 1)[0]+f"/exports/{i}.glb", "texture": blend.rsplit("/", 1)[0]+f"/textures/{i}_atlas.png", "references": [x for x in c["reference_images"].split(";") if x]}})
json.dump({"schema": 1, "generated_by": "tools/build_character_registry.py", "characters": out}, open(os.path.join(MOD, "CHARACTER_REGISTRY.json"), "w", encoding="utf8", newline="\n"), ensure_ascii=False, indent=1)
print("registry:", len(out), "characters; not converted:", len(missing), missing[:5])
