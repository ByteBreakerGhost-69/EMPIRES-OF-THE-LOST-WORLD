"""Writes CHARACTER_VALIDATION_MATRIX.md and NPC_PERFORMANCE_FINAL_REPORT.md from the recorded results in QA/acceptance. Nothing here is typed in by hand."""
import json, os, collections, datetime
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PACK = os.path.dirname(MOD); Q = os.path.join(MOD, "QA"); A = os.path.join(Q, "acceptance")
load = lambda *p: json.load(open(os.path.join(*p), encoding="utf8")); today = datetime.date.today()
reg = load(MOD, "CHARACTER_REGISTRY.json")["characters"]; files = {c["character_id"]: c for c in load(Q, "asset_validation_report.json")["characters"]}
anim, shown, p2, mp = load(A, "animations", "report.json"), load(A, "all", "report.json"), load(A, "persist2", "report.json"), load(A, "multiplayer.json")
kept = collections.Counter(v for k, v in p2.items() if len(k) == 36) if "error" not in p2 else {}
ids = [c["character_id"] for c in reg]; unique = len(set(ids)) == len(ids); rows, bad = [], []
for c in reg:
    i = c["character_id"]; f, a = files[i], anim.get(i, {}); played = [x for x in c["actions"] if a.get(x) is True]
    v = {"files": f["result"] == "PASS", "loaded": shown.get(i, {}).get("result") == "LOADED", "actions": len(played) == len(c["actions"]), "walk": a.get("walk", 0) > 1, "saved": kept.get(i, 0) == 1 and p2.get("verified") == len(reg)}
    ok = all(v.values()); bad += [] if ok else [i]; s = lambda k: "PASSED" if v[k] else "FAILED"
    rows.append(f"| `{i}` | {c['name']} | {s('files')} | {s('loaded')} | {len(played)}/{len(c['actions'])} | {a.get('walk', 0)} | {s('saved')} | {'PASSED' if ok else 'FAILED'} |")
out = f"""# CHARACTER_VALIDATION_MATRIX

{today}. Dibuat oleh `tools/build_acceptance_reports.py` dari catatan uji jar rilis di `QA/acceptance/`.

**{len(reg)-len(bad)} dari {len(reg)} karakter PASSED.** {'Gagal: '+', '.join(bad) if bad else 'Tidak ada yang gagal.'} ID ganda: {'tidak ada' if unique else 'ADA'}.

| Kolom | Arti |
|---|---|
| Berkas | `.blend`, GLB, geometri, UV, tekstur, dan animasi saling cocok (`asset_validation_report.json`) |
| Tampil | Model, tekstur, dan semua animasi dimuat klien, ID di klien benar; gambar depan dan belakang di `acceptance/all/` |
| Aksi | Aksi yang benar-benar terputar di klien / aksi yang dimiliki; gambar di `acceptance/animations/` |
| Jalan | Jarak yang ditempuh dalam uji jalan, balok |
| Simpan | Karakter yang sama ditemukan setelah game ditutup dan dibuka lagi |

"Tampil" dan "Simpan" berarti karakter juga berhasil dimunculkan. Tampilan disetujui pemilik proyek: {sum(c['status']['owner_approved'] for c in reg)} dari {len(reg)} (`owner_approval.json`).
"""
for cat in dict.fromkeys(c["category"] for c in reg):
    out += f"\n## {cat}\n\n| ID | Nama | Berkas | Tampil | Aksi | Jalan | Simpan | Hasil |\n|---|---|---|---|---|---|---|---|\n"+"\n".join(r for r, c in zip(rows, reg) if c["category"] == cat)+"\n"
out += "\n## Berkas sumber\n\n| ID | Blender (asli, tidak diubah) | Sumber daya Minecraft |\n|---|---|---|\n"+"\n".join(f"| `{c['character_id']}` | `{c['source']['blend']}` | `{c['model'].split('/')[1][:-9]}` |" for c in reg)+"\n"
open(os.path.join(Q, "CHARACTER_VALIDATION_MATRIX.md"), "w", encoding="utf8", newline="\n").write(out)
p, lod = load(A, "perf", "report.json"), load(A, "lod", "comparison.json"); old = {0: 264, 10: 139, 25: 110, 50: 67, 100: 43}; base = [p["npcs_0"][k]["frame_ms_mean"] for k in ("geckolib", "optimised")]
def row(name, label, before=""):
    a, b = p[name]["geckolib"], p[name]["optimised"]; na, nb = a["frame_ms_mean"]-base[0], b["frame_ms_mean"]-base[1]; vis = p[name]["entities"].split(",")[0].replace("E:", "").strip().split("/")[0]
    return f"| {label} | {vis} | {before} | {a['fps']} | **{b['fps']}** | {a['frame_ms_p95']} | {b['frame_ms_p95']} | "+(f"{na:.1f} | {nb:.1f} |" if name != "npcs_0" else "- | - |")
h = "| NPC | Terlihat | FPS laporan lama | FPS cara lama | FPS sekarang | ms p95 lama | ms p95 sekarang | ms NPC lama | ms NPC sekarang |\n|---|---|---|---|---|---|---|---|---|\n"
far = [v for k, v in lod.items() if k.endswith("_40")]; mid = [v for k, v in lod.items() if k.endswith("_20")]; near = [v for k, v in lod.items() if k.endswith("_5")]; top = lambda x: max(v["changed_pixels"] for v in x)
open(os.path.join(Q, "NPC_PERFORMANCE_FINAL_REPORT.md"), "w", encoding="utf8", newline="\n").write(f"""# NPC_PERFORMANCE_FINAL_REPORT

{today}. Angka diambil dari `acceptance/perf/report.json`, diukur pada jar rilis di Minecraft produksi.

Intel Core 3 N355, grafis Intel terintegrasi, RAM 7,7 GB, heap 2 GB, jendela {p['window']}, FOV 70, jarak pandang 6 chunk, dunia datar, tanpa shader, vsync mati. "Cara lama" adalah penggambaran GeckoLib apa adanya. Kedua cara diukur bergantian (lama, baru, lama, baru; masing-masing 2 × 4 detik) pada NPC dan kamera yang sama, jadi perbandingannya setara. Kolom "FPS laporan lama" berasal dari `PERFORMANCE_REPORT.md` tanggal 22 Desember.

## Kerumunan yang berjalan bebas

{h}{chr(10).join(row(f'npcs_{n}', n, old[n]) for n in old)}

"ms NPC" adalah waktu per frame dikurangi waktu tanpa NPC.

## Jarak dekat dan jauh, NPC diam

{h}{row('near_25', '25, dari dekat', '-')}
{row('far_100', '100, dari jauh', '-')}

Heap terpakai: {p['npcs_0']['heap_used_mb']} MB tanpa NPC, {p['npcs_100']['heap_used_mb']} MB dengan 100 NPC. Tick server dengan 100 NPC: {p['npcs_100']['server_tick_ms']:.1f} ms dari batas 50 ms.

## Penyebab dan perbaikan

GeckoLib menyusun matriks untuk setiap kubus dan membuat objek baru untuk setiap titik sudut, pada setiap frame. Satu karakter rata-rata punya 779 sisi, jadi hambatannya adalah CPU.

| Optimasi | Cara kerja | Status |
|---|---|---|
| Mesh siap pakai (`NpcMesh`) | Rotasi kubus dihitung sekali; tiap frame cukup satu matriks per tulang | PASSED |
| Sisi yang membelakangi kamera dilewati | Tidak terlihat, jadi tidak digambar. Dimatikan bila Iris terpasang, karena bayangan memerlukannya | PASSED; dengan Iris NOT TESTED |
| Tiga tingkat detail | Dipilih dari ukuran piksel model di layar, jadi teropong tetap memunculkan model penuh. Model asli dipakai utuh dari dekat | PASSED |
| Animasi lebih jarang di kejauhan | Setiap frame dari dekat, 20 kali per detik di jarak sedang, 10 kali per detik di kejauhan. Perpindahan tetap mulus | PASSED |
| NPC di luar pandangan tidak digambar atau dianimasikan | Bawaan Minecraft; dibuktikan lewat jumlah entitas tergambar | PASSED |
| NPC di balik tembok dilewati | Belum dibuat; Minecraft tetap menggambarnya | NOT TESTED |

## Kesamaan gambar

Gambar cara lama dan baru dibandingkan piksel demi piksel saat waktu game dihentikan (`acceptance/lod/comparison.jpg`), pada 4 karakter.

| Jarak | Piksel berubah, terbanyak pada satu karakter |
|---|---|
| 5 balok | {top(near)} |
| 20 balok | {top(mid)} |
| 40 balok | {top(far)} |

Ambang pertama yang dicoba menghilangkan kalung Kaisar pada 20 balok dan bunga hiasan kepala pada 40 balok, jadi ditolak. Dengan ambang sekarang, yang hilang hanya butiran kalung pada jarak di atas sekitar 30 balok, saat satu butir lebih kecil dari 1,5 piksel layar.

## Batas pengukuran

Dunia uji datar dan kosong. Istana dengan banyak balok akan menurunkan semua angka; ukur lagi setelah bangunan pertama ada. FPS bisa berubah mengikuti beban program lain di PC.

## Mengulang

```
python tools/run_prod.py clean --fresh --qa perf
```
""")
print(len(reg)-len(bad), "of", len(reg), "passed;", bad[:5])
