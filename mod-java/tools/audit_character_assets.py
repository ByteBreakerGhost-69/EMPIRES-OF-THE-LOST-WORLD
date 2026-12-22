"""Inventory of the production collection, read from the files themselves. Writes QA/ASSET_AUDIT_REPORT.md and QA/asset_audit.json."""
import json, os, struct, collections, subprocess, datetime
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PACK = os.path.dirname(MOD); CP = os.path.join(PACK, "CHARACTER_PRODUCTION"); load = lambda p: json.load(open(p, encoding="utf8"))
reg = {c["character_id"]: c for c in load(os.path.join(CP, "MASTER_REGISTRY", "CHARACTER_MASTER_REGISTRY.json"))["characters"]}
def glb(p):
    with open(p, "rb") as f:
        magic, _, size = struct.unpack("<4sII", f.read(12)); n, _ = struct.unpack("<I4s", f.read(8)); j = json.loads(f.read(n)); assert magic == b"glTF" and size == os.path.getsize(p)
    return {"meshes": len(j["meshes"]), "joints": max(len(s["joints"]) for s in j["skins"]), "animations": sorted(a["name"] for a in j["animations"])}
rows, issues, folders = [], [], []
for cat in sorted(os.listdir(os.path.join(CP, "CHARACTERS"))):
    for i in sorted(os.listdir(os.path.join(CP, "CHARACTERS", cat))):
        d = os.path.join(CP, "CHARACTERS", cat, i); folders.append(i); h = lambda *a: os.path.join(d, *a); bad = []
        need = {"blend": h(i+".blend"), "glb": h("exports", i+".glb"), "atlas": h("textures", i+"_atlas.png"), "metadata": h("metadata.json"), "qa": h("qa.json")}; bad += [k for k, p in need.items() if not os.path.exists(p)]
        q = load(need["qa"]) if "qa" not in bad else {}; g = glb(need["glb"]) if "glb" not in bad else {}
        if open(need["blend"], "rb").read(4) not in (b"BLEN", b"\x28\xb5\x2f\xfd"): bad.append("blend header")
        if sorted(q["actions"]) != g["animations"]: bad.append("actions differ between .blend check and GLB")
        if q.get("issues"): bad.append("open QA issues")
        if i not in reg: bad.append("not in master registry")
        rows.append({"id": i, "category": cat, "meshes": q["meshes"], "bones": q["bones"], "tris": q["tris"], "actions": [a.split(i+"_")[1] for a in sorted(q["actions"])], "atlas_png": struct.unpack(">II", open(need["atlas"], "rb").read(24)[16:]), "production_status": reg.get(i, {}).get("status"), "issues": bad}); issues += [f"{i}: {b}" for b in bad]
issues += [f"{i}: in registry but no folder" for i in set(reg)-set(folders)]; act = collections.Counter(a for r in rows for a in r["actions"]); cats = collections.Counter(r["category"] for r in rows)
dirty = subprocess.run(["git", "status", "--porcelain", "--", "CHARACTER_PRODUCTION", "Forbidden_City_Blender_Production_Bible"], cwd=PACK, capture_output=True, text=True).stdout.strip()
json.dump({"generated": str(datetime.datetime.now())[:16], "characters": rows, "issues": issues, "source_tree_changes": dirty.splitlines()}, open(os.path.join(MOD, "QA", "asset_audit.json"), "w"), indent=1)
v = sum(bool(c["variant_of"]) for c in reg.values()); gen = sum(c["identity"] != "NAMED" for c in reg.values())
open(os.path.join(MOD, "QA", "ASSET_AUDIT_REPORT.md"), "w", encoding="utf8", newline="\n").write(f"""# ASSET_AUDIT_REPORT

Dibuat dari berkas di repositori oleh `tools/audit_character_assets.py`, {datetime.date.today()}.

| Aset | Jumlah |
|---|---|
| Karakter (folder dan registry cocok) | {len(rows)} |
| Tokoh bernama / varian kostum / NPC generik | {len(rows)-v-gen} / {v} / {gen} |
| File `.blend`, `.glb`, atlas PNG | {len(rows)} masing-masing |
| Rig | {len(rows)}, {min(r['bones'] for r in rows)} sampai {max(r['bones'] for r in rows)} tulang |
| Status produksi FINALIZED | {sum(r['production_status'] == 'FINALIZED' for r in rows)} |
| Masalah ditemukan | {len(issues)} |
| Perubahan pada folder sumber sejak commit terakhir | {len(dirty.splitlines())} |

## Kategori

| Kategori | Karakter |
|---|---|
"""+"".join(f"| {k} | {n} |\n" for k, n in cats.items())+"""
## Aksi di file Blender

| Aksi | Karakter |
|---|---|
"""+"".join(f"| {k} | {n} |\n" for k, n in act.most_common())+f"""
## Penamaan

- `CHR-XXXXXXXX`: ID dari Production Bible. Akhiran `-V2` adalah varian kostum tokoh yang sama.
- `GEN-PAL/GOV/MIL/OTH-NN`: NPC generik.
- Aksi Blender: `ACT_<ID>_<AKSI>`. Sumber daya Minecraft memakai ID huruf kecil dengan garis bawah, misalnya `chr_47d84d76`.

## Aset yang tidak ada

- Tidak ada animasi lari, duduk biasa, atau serangan umum. Tidak dibuatkan.
- Permaisuri dan MISS-053 tidak ada di koleksi (lihat `CHARACTER_PRODUCTION/BLOCKERS_AND_ISSUES.md`).
- Brief menyebut `DOCUMENTATION/EXPORT_SPEC.md` hanya mengatur GLB; tidak ada spesifikasi Minecraft sebelumnya.

## Masalah

"""+("\n".join("- "+x for x in issues) or "Tidak ada.")+"\n")
print("characters", len(rows), "issues", issues[:5], "source changes", len(dirty.splitlines()), dict(act))
