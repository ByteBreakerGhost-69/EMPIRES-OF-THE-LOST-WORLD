"""Validates every link  .blend -> GLB -> geo -> texture -> animation -> registry. Exit code 1 on any error."""
from PIL import Image
import json, os, re, struct, sys, zlib, collections, datetime, hashlib
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PACK = os.path.dirname(MOD); A = os.path.join(MOD, "src", "main", "resources", "assets"); QA = os.path.join(MOD, "QA")
load = lambda p: json.load(open(p, encoding="utf8")); RES = re.compile(r"^[a-z0-9_.-]+:[a-z0-9_./-]+$"); path = lambda r: os.path.join(A, *r.replace(":", "/").split("/"))
chars = load(os.path.join(MOD, "CHARACTER_REGISTRY.json"))["characters"]; master = {c["character_id"]: c for c in load(os.path.join(PACK, "CHARACTER_PRODUCTION", "MASTER_REGISTRY", "CHARACTER_MASTER_REGISTRY.json"))["characters"]}
rep, used, hashes = [], collections.Counter(), {}
def png(p):
    b = open(p, "rb").read(); w, h, d, t = struct.unpack(">IIBB", b[16:26]); i, idat = 8, b""
    while i < len(b): n, k = struct.unpack(">I4s", b[i:i+8]); idat += b[i+8:i+8+n] if k == b"IDAT" else b""; i += 12+n
    raw = zlib.decompress(idat); assert len(raw) == h*(1+w*{2: 3, 6: 4}[t]); return w, h, len(set(raw[k:k+3] for k in range(1, len(raw), 997)))
def same_pixels(converted, source):
    """The converted texture must be the untouched top part of the production atlas."""
    a, b = Image.open(converted).convert("RGB"), Image.open(source).convert("RGB"); return a.width == b.width and a.tobytes() == b.crop((0, 0, *a.size)).tobytes()
for c in chars:
    i, e = c["character_id"], []; r = i.lower().replace("-", "_"); fact = {}
    def bad(x): e.append(x)
    if i not in master: bad("id not in master registry")
    elif (master[i]["name"], master[i]["chinese_name"]) != (c["name"], c["name_zh"]): bad("name differs from master registry")
    for k in ("model", "texture", "animation"):
        used[c[k]] += 1
        if not RES.match(c[k]): bad(f"invalid {k} identifier")
        if r not in c[k]: bad(f"{k} belongs to another character")
        if not os.path.exists(path(c[k])): bad(f"missing {k} file")
    for k in ("blend", "glb", "texture"):
        if not os.path.exists(os.path.join(PACK, c["source"][k])): bad(f"missing source {k}")
    if not e:
        try:
            g = load(path(c["model"]))["minecraft:geometry"][0]; W, H = g["description"]["texture_width"], g["description"]["texture_height"]; bones = {b["name"]: b for b in g["bones"]}; w, h, colours = png(path(c["texture"]))
            if g["description"]["identifier"] != "geometry.empires."+r: bad("geometry identifier mismatch")
            if (w, h) != (W, H): bad(f"texture is {w}x{h}, geometry expects {W}x{H}")
            if w > 1024 or h > 1024 or h % 16: bad("invalid texture dimensions")
            if colours < 6: bad("texture looks like a placeholder")
            if len(bones) != len(g["bones"]): bad("duplicate bone")
            cubes = [q for b in g["bones"] for q in b.get("cubes", [])]; seen = set()
            for b in g["bones"]:
                if b.get("parent") and b["parent"] not in seen: bad(f"bone {b['name']} listed before its parent")
                seen.add(b["name"])
            for q in cubes:
                if min(q["size"]) < 0 or not all(map(lambda v: abs(v) < 64, q["origin"]+q["size"])): bad("unsupported cube size"); break
                if sum(s == 0 for s in q["size"]) > 1 or not q["uv"]: bad("degenerate cube"); break
                for f in q["uv"].values():
                    if f["uv"][0] < -.01 or f["uv"][1] < -.01 or f["uv"][0]+f["uv_size"][0] > W+.01 or f["uv"][1]+f["uv_size"][1] > H+.01: bad("uv outside texture"); break
            if len(cubes) < 40: bad("too few cubes")
            for b in ("root", "head", "chest", "upper_arm_L", "upper_arm_R", "thigh_L", "thigh_R"):
                if b not in bones: bad("missing bone "+b)
            an = load(path(c["animation"]))["animations"]
            for need in ["idle", "walk", *c["actions"]]:
                if need not in an: bad("missing animation "+need); continue
                for b, ch in an[need]["bones"].items():
                    if b not in bones: bad(f"{need} moves unknown bone {b}")
                    for k in ch.values():
                        t = [float(x) for x in k]
                        if t != sorted(t) or t[0] != 0 or t[-1] > an[need]["animation_length"]+1e-3: bad(f"{need}/{b} bad key times")
                if need in ("idle", "walk") and not an[need].get("loop"): bad(need+" does not loop")
            if set(an)-{"idle", "walk", *c["actions"]}: bad("animation not listed in registry")
            q = load(os.path.join(QA, "conversion", r+".json")); fact = {k: q[k] for k in ("cubes", "faces", "tapered", "slices", "max_step_u", "corner_max_error_u", "bounds_error_u", "animation_max_error_u", "texture")}
            if q["corner_max_error_u"] > .01 or q["bounds_error_u"] > .25: bad("geometry deviates from Blender")
            if q["animation_max_error_u"] > .25: bad("animation deviates from Blender")
            if not same_pixels(path(c["texture"]), os.path.join(PACK, c["source"]["texture"])): bad("texture differs from the production atlas")
            if q["cubes"] != len(cubes): bad("geo file is not the one described by its conversion record")
            for k in ("model", "texture"):
                hs = hashlib.md5(open(path(c[k]), "rb").read().replace(r.encode(), b"")).hexdigest()
                if hs in hashes: bad(f"{k} is identical to {hashes[hs]}")
                hashes[hs] = i
        except Exception as x: bad(f"{type(x).__name__}: {x}")
    rep.append({"character_id": i, "result": "FAIL" if e else "PASS", "errors": e, "trace": [c["source"]["blend"], c["source"]["glb"], c["model"], c["texture"], c["animation"]], **fact})
glob = [f"duplicate id {k}" for k, n in collections.Counter(c["character_id"] for c in chars).items() if n > 1]+[f"shared resource {k}" for k, n in used.items() if n > 1]
want = {path(c[k]) for c in chars for k in ("model", "texture", "animation")}
for d in ("geo", "animations", "textures/entity"):
    for f in os.listdir(os.path.join(A, "empires", d)):
        if os.path.join(A, "empires", *d.split("/"), f) not in want: glob.append(f"orphan file {d}/{f}")
missing = sorted(set(master)-{c["character_id"] for c in chars}); fails = [r for r in rep if r["errors"]]; ok = [r for r in rep if not r["errors"]]
size = lambda d: sum(os.path.getsize(os.path.join(A, "empires", d, f)) for f in os.listdir(os.path.join(A, "empires", d)))
S = {"generated": str(datetime.datetime.now())[:16], "source_characters": len(master), "converted": len(chars), "passed": len(ok), "failed": len(fails), "not_converted": missing, "global_errors": glob, "bytes": {d: size(d) for d in ("geo", "animations", "textures/entity")}}
json.dump({"summary": S, "characters": rep}, open(os.path.join(QA, "asset_validation_report.json"), "w"), indent=1)
m = lambda k: max(r[k] for r in ok) if ok else "-"
open(os.path.join(QA, "ASSET_VALIDATION_REPORT.md"), "w", encoding="utf8", newline="\n").write(f"""# ASSET_VALIDATION_REPORT

Dibuat oleh `tools/validate_gecko_resources.py`, {S['generated']}. Detail per karakter: `asset_validation_report.json`.
Ini pemeriksaan berkas. Hasil di dalam game ada di `INTEGRATION_TEST_REPORT.md`.

| Ukuran | Nilai |
|---|---|
| Karakter sumber | {len(master)} |
| Dikonversi | {len(chars)} |
| Lolos / gagal | {len(ok)} / {len(fails)} |
| Belum dikonversi | {len(missing)} |
| Kesalahan global (ID ganda, berkas yatim, sumber daya dipakai bersama) | {len(glob)} |
| Selisih sudut geometri terbesar terhadap Blender | {m('corner_max_error_u')} px |
| Selisih batas luar terbesar | {m('bounds_error_u')} px |
| Selisih gerakan terbesar | {m('animation_max_error_u')} px |
| Undakan terbesar pada bagian meruncing | {m('max_step_u')} px |
| Kubus per karakter | {min((r['cubes'] for r in ok), default='-')} sampai {m('cubes')} |
| Ukuran geo / animasi / tekstur | {S['bytes']['geo']>>10} / {S['bytes']['animations']>>10} / {S['bytes']['textures/entity']>>10} KB |

1 px = 1/16 balok sebelum skala 0,9375.

## Kegagalan

"""+("\n".join(f"- {r['character_id']}: {'; '.join(r['errors'])}" for r in fails) or "Tidak ada.")+"\n"+("\n".join("- "+g for g in glob)+"\n" if glob else ""))
print(json.dumps({k: v if k != "not_converted" else len(v) for k, v in S.items()})); [print("FAIL", r["character_id"], r["errors"]) for r in fails[:10]]; sys.exit(bool(fails or glob))
