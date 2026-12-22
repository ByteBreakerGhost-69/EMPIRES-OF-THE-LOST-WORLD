"""python registry.py : rebuild every registry and progress file from roster.py, the files on disk, qa.json and VISUAL_QA.json.
A character is FINALIZED only if its .blend, GLB, atlas and all renders exist, qa.json has no issues, and VISUAL_QA.json records that its renders were inspected and passed."""
import os, json, csv, hashlib, datetime, collections
from roster import R, BY, FIELDS, distinct
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, "..", "..")); PACK = os.path.dirname(ROOT)
BB = "Forbidden_City_Blender_Production_Bible/Forbidden_City_Blender_Production_Bible"; MR = os.path.join(ROOT, "MASTER_REGISTRY")
SRC = {x["n"]: x for x in json.load(open(os.path.join(MR, "source_index.json"), encoding="utf8"))}
VQ = os.path.join(MR, "VISUAL_QA.json"); V = json.load(open(VQ, encoding="utf8")) if os.path.exists(VQ) else {}
NOW = datetime.datetime.now().strftime("%Y-%m-%d %H:%M"); w = lambda p, t: open(p, "w", encoding="utf8", newline="\n").write(t)
VIEWS = ["front", "back", "left", "right", "threequarter", "head"]
ID = {"cap": {"court": "topi istana bertepi biru tua terlipat ke atas dengan kubah sutra merah", "summer": "topi musim panas kerucut jerami dengan rumbai merah", "fur": "topi musim dingin bertepi bulu", "helmet": "helm logam dengan jambul dan pelindung leher", "turban": "ikat kepala kain", "skull": "kopiah enam panel", "straw": "caping jerami lebar", "cloth": "topi kain", "scholar": "topi tinggi cendekiawan", "scarf": "kain kepala", "bun": "rambut disanggul", "liangbatou": "hiasan rambut lebar gaya Manchu", "bare": "tanpa penutup kepala"},
 "beard": {"none": "bersih", "stubble": "janggut tipis", "circle": "kumis dan jenggot melingkar", "thin": "kumis tipis", "mou": "kumis", "goatee_s": "kumis tipis dan jenggot kecil", "goatee": "kumis dan jenggot", "goatee_l": "kumis dan jenggot panjang", "square": "kumis dan jenggot persegi", "droop": "kumis menjuntai dan jenggot panjang", "fu": "kumis panjang menurun dan jenggot runcing", "full": "jenggot penuh"}}
nm = lambda v: v if isinstance(v, str) else v[0] if v else None
def path(r): return os.path.join(ROOT, "CHARACTERS", r["cat"], r["id"])
def state(r):
    d = path(r); ex = lambda *p: os.path.exists(os.path.join(d, *p)); q = json.load(open(os.path.join(d, "qa.json"))) if ex("qa.json") else None
    if q is not None and "issues" not in q: q["issues"] = []
    s = dict(design=True, model=ex(r["id"]+".blend"), texture=ex("textures", r["id"]+"_atlas.png"), rig=bool(q and not q["missing_bones"] and q["actions"]), render=all(ex("renders", v+".png") for v in VIEWS), glb=ex("exports", r["id"]+".glb"), qa=q)
    vis = V.get(r["id"], {}); s["visual"] = vis.get("result")
    if not s["model"]: st = "DESIGN READY"
    elif not s["texture"]: st = "TEXTURING"
    elif not s["rig"]: st = "RIGGING"
    elif not s["render"]: st = "RENDERING"
    elif q["issues"] or s["visual"] == "FAIL": st = "NEEDS REVISION"
    elif s["visual"] == "PASS" and s["glb"]: st = "FINALIZED"
    else: st = "NEEDS REVISION"
    s["status"] = st; return s
def spec_md(r, s):
    zh = r["zh"]; L = [f"# {r['id']}: {r['name']} ({zh}, {r['pinyin']})", "", f"**Status: {s['status']}** · {r['role']} · {r['cat']} · sekitar 1790", ""]
    if r["kind"] != "NAMED": L += ["**NPC GENERIK (fiktif).** Tidak mewakili tokoh sejarah. Production Bible tidak punya gambar untuk slot ini, jadi seluruh kostum adalah interpretasi artistik.", f"Memenuhi: {r['miss']}", ""]
    else:
        L += ["## Sumber", ""]+[f"- `{SRC[n]['rel']}`" for n in r["src"]]+[""]
        if r.get("dup"): L += [f"Gambar sumbernya identik byte demi byte atau visual dengan lembar nomor {r['dup']}, jadi pembeda wajah, manset, dan properti adalah **interpretasi**, bukan bukti kemiripan tokoh.", ""]
    if r.get("variant_of"): L += [f"Varian kostum dari tokoh yang sama: `{r['variant_of']}`.", ""]
    for k, t in (("conflict", "Konflik metadata"), ("history", "Catatan periode")): 
        if r.get(k): L += [f"**{t}:** {r[k]}", ""]
    if not r.get("prebuilt"):
        L += ["## Desain", "", f"- Kepala: {ID['cap'][r.get('cap','court')]}" + (f", puncak {r['finial'].lower()}" if r.get("finial") else "") + (", bulu merak" if r.get("feather") else ""),
              f"- Wajah: {'perempuan, alis tipis, bibir merah' if r.get('female') else ID['beard'][r.get('beard','none')]}, rambut {r.get('hair','HAIR').replace('HAIR','').lower() or 'hitam'}"+(f", kacamata {r['glasses']}" if r.get("glasses") else ""),
              f"- Pakaian: {r['robe'].lower()}, "+("jubah panjang" if r.get("length", "long") == "long" else "jaket pendek dan celana")+(f", kerah {r['collar']}" if r.get("collar") else "")+(f", lambang dada {r['chest']}" if r.get("chest") else "")+(f", rompi {r['vest'].lower()}" if r.get("vest") else ""),
              f"- Properti: "+(", ".join(x for x in [nm(r.get("right")), nm(r.get("left")), *[i[0] for i in r.get("waist", ())], *[i[0] for i in r.get("back", ())]] if x) or "tidak ada")]
        L += ["- Pandangan: `renders/front.png`, `back.png`, `left.png`, `right.png`, `threequarter.png`, `head.png`", "- Nilai lengkap desain: `scripts/spec.json`", ""]
        if r.get("interp") or r["kind"] == "NAMED": L += ["## Interpretasi artistik", "", (f"- {r['interp']}: tambahan saya agar tokoh mudah dibedakan." if r.get("interp") else "- Mengikuti lembar referensi; detail pola disederhanakan ke piksel."), "- Lembar referensi sendiri adalah gambar konsep, bukan bukti sejarah kemiripan wajah atau pangkat.", ""]
    return "\n".join(L)
def qa_md(r, s):
    q = s["qa"]; v = V.get(r["id"], {}); L = [f"# QA {r['id']} {r['name']}", "", f"Hasil: **{s['status']}**", ""]
    if q:
        L += ["| Pemeriksaan | Hasil |", "|---|---|", f"| Blender | {q['blender']} |", f"| Mesh / tulang | {q['meshes']} / {q['bones']} |", f"| Segitiga | {q['tris']} |", f"| Tulang wajib hilang | {len(q['missing_bones'])} |", f"| Muka luas nol / bobot salah / muka halus | {q['zero_area_faces']} / {q['bad_weights']} / {q['smooth_faces']} |", f"| Gambar hilang / jalur absolut | {len(q['missing_images'])} / {len(q['absolute_paths'])} |"]
        L += [f"| {n.split('_',2)[-1]} | berulang: {'ya' if a['loops'] else 'tidak'}, titik terendah {a['lowest_point_u'][0]}..{a['lowest_point_u'][1]} u |" for n, a in q["actions"].items()]
        L += [f"| Ekspor GLB lalu impor ulang | mesh {q['glb']['meshes_match']}, segitiga {q['glb']['tris_match']}, selisih ukuran {q['glb']['max_bounds_error_u']} u |", f"| Masalah otomatis | {', '.join(q['issues']) or 'tidak ada'} |"]
    L += ["", f"Pemeriksaan visual: {v.get('result', 'BELUM')} {v.get('date', '')} {v.get('note', '')}", ""]
    return "\n".join(L)
def main():
    rows = []
    for r in R:
        s = state(r); d = path(r); q = s["qa"]; y = lambda b: "DONE" if b else "PENDING"
        rows.append({"character_id": r["id"], "name": r["name"], "chinese_name": r["zh"], "pinyin": r["pinyin"], "identity": r["kind"], "position": r["role"], "category": r["cat"], "period": "Qing, sekitar 1790", "variant_of": r.get("variant_of", ""),
          "bible_ids": ";".join(sorted({SRC[n]["id"] for n in r["src"]})), "reference_documents": r.get("miss") or ";".join(f"SRC-{n:03d}" for n in r["src"]), "reference_images": ";".join(SRC[n]["rel"] for n in r["src"]),
          "design_status": y(s["design"]), "model_status": y(s["model"]), "texture_status": y(s["texture"]), "rig_status": y(s["rig"]), "render_status": y(s["render"]), "technical_qa": "PENDING" if not q else "ISSUES" if q["issues"] else "PASS", "visual_qa": s["visual"] or "PENDING", "status": s["status"],
          "notes": "; ".join(x for x in (r.get("conflict"), r.get("history"), f"gambar sama dengan lembar {r['dup']}" if r.get("dup") else None) if x), "output_path": os.path.relpath(d, PACK).replace("\\", "/")+f"/{r['id']}.blend" if s["model"] else ""})
        if s["model"]:
            if not r.get("prebuilt"): w(os.path.join(d, "CHARACTER_NOTES.md"), spec_md(r, s))
            w(os.path.join(d, "QA_REPORT.md"), qa_md(r, s))
            m = {"character_id": r["id"], "display_name": r["name"], "mandarin_name": r["zh"], "pinyin": r["pinyin"], "role": r["role"], "category": r["cat"], "historical_status": "GENERIC_FICTIONAL" if r["kind"] != "NAMED" else "OUT_OF_PERIOD_SUSPECTED" if r.get("history") else "NEEDS_VERIFICATION", "source_images": [SRC[n]["rel"] for n in r["src"]], "variant_of": r.get("variant_of"), "rig_version": "qing_voxel-1", "actions": sorted(q["actions"]) if q else [], "blend_file": r["id"]+".blend", "glb_file": f"exports/{r['id']}.glb", "approval": s["status"], "prd": r.get("miss") or [f"SRC-{n:03d}" for n in r["src"]], "blender_version": q["blender"] if q else None, "verification_sources": []}
            json.dump(m, open(os.path.join(d, "metadata.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    with open(os.path.join(MR, "CHARACTER_MASTER_REGISTRY.csv"), "w", encoding="utf-8-sig", newline="") as f: c = csv.DictWriter(f, rows[0].keys()); c.writeheader(); c.writerows(rows)
    n = lambda k, v="DONE": sum(x[k] == v for x in rows); fin = n("status", "FINALIZED")
    used = {k for r in R for k in r["src"]}; assert used == set(SRC), set(SRC)-used
    json.dump({"generated": NOW, "counts": {"characters": len(R), "unique_named_people": sum(r["kind"] == "NAMED" and not r.get("variant_of") for r in R), "costume_variants": sum(bool(r.get("variant_of")) for r in R), "generic_roles": sum(r["kind"] != "NAMED" for r in R), "finalized": fin}, "characters": rows}, open(os.path.join(MR, "CHARACTER_MASTER_REGISTRY.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    with open(os.path.join(MR, "SOURCE_INDEX.csv"), "w", encoding="utf-8-sig", newline="") as f:
        c = csv.writer(f); c.writerow(["sheet", "bible_id", "path", "md5", "used_by"]); [c.writerow([k, x["id"], x["rel"], x["md5"], ";".join(r["id"] for r in R if k in r["src"])]) for k, x in sorted(SRC.items())]
    cat = collections.OrderedDict()
    for r, x in zip(R, rows): cat.setdefault(r["cat"], []).append(x)
    left = [x for x in rows if x["status"] != "FINALIZED"]
    P = ["# PRODUCTION_PROGRESS", "", f"Diperbarui otomatis {NOW} oleh `SHARED_ASSETS/SCRIPTS/registry.py`.", "", "| Tahap | Jumlah |", "|---|---|", f"| Dibutuhkan | {len(R)} |", f"| Diteliti dan didesain | {n('design_status')} |", f"| Dimodelkan | {n('model_status')} |", f"| Bertekstur | {n('texture_status')} |", f"| Di-rig | {n('rig_status')} |", f"| Dirender | {n('render_status')} |", f"| FINALIZED | {fin} |", f"| Perlu revisi | {n('status', 'NEEDS REVISION')} |", f"| Tersisa | {len(R)-fin} |", "",
         "| Kategori | Total | FINALIZED |", "|---|---|---|"]+[f"| {k} | {len(v)} | {sum(x['status'] == 'FINALIZED' for x in v)} |" for k, v in cat.items()]+["", f"Berikutnya: {left[0]['character_id']+' '+left[0]['name'] if left else 'tidak ada karakter tersisa; lihat BLOCKERS_AND_ISSUES.md untuk slot yang sengaja tidak dibuat'}.", "",
         "Melanjutkan di sesi baru (dari `CHARACTER_PRODUCTION/SHARED_ASSETS/SCRIPTS`):", "", "```", "blender -b --python produce.py -- ID [ID ...] [--skip-done]", "python registry.py", "```", "", "Setelah membuat ulang karakter, periksa rendernya dan catat hasilnya di `MASTER_REGISTRY/VISUAL_QA.json` sebelum menjalankan `registry.py`.", "", "| ID | Nama | Peran | Status |", "|---|---|---|---|"]+[f"| {x['character_id']} | {x['name']} ({x['chinese_name']}) | {x['position']} | {x['status']} |" for x in rows]
    w(os.path.join(ROOT, "PRODUCTION_PROGRESS.md"), "\n".join(P)+"\n")
    bad = distinct(); print("characters", len(R), "modeled", n("model_status"), "finalized", fin, "tech issues", [x["character_id"] for x in rows if x["technical_qa"] == "ISSUES"], "too similar", bad)
if __name__ == "__main__": main()
