# Studi kawasan utara: Jingshan dan Shouhuang

Status: **PROPOSED**. Folder ini mendukung [ADR-008](../../../docs/decisions/ADR-008-JINGSHAN-AND-NORTH-AXIS.md), yang belum diterima. Isinya studi, bukan izin membangun, dan belum ada yang diuji di Minecraft.

## Isi

| Topik | Dokumen |
|---|---|
| Kawasan utara, Di'anmen, Menara Genderang, Menara Lonceng, dan tinggi Jingshan | [NORTH-AXIS-STUDY-REPORT.md](NORTH-AXIS-STUDY-REPORT.md) |
| Pilihan tata ruang, Alternatif 2, dan jalur pemeliharaan | [NORTH-LAYOUT-OPTIMIZATION.md](NORTH-LAYOUT-OPTIMIZATION.md) |
| **Dinding penahan yang berlaku** | [JINGSHAN-WALL-REVISION.md](JINGSHAN-WALL-REVISION.md) |
| Rancangan +18 dengan lereng 1:2, lima paviliun, dan kompleks Shouhuang; riwayat dinding lama | [ALTERNATIVE-2-FINAL-AUDIT.md](ALTERNATIVE-2-FINAL-AUDIT.md) |

| Data masukan | Isi |
|---|---|
| `JINGSHAN_OSM_OUTLINES.json`, `SHOUHUANG_OSM_OUTLINES.json` | Garis bangunan modern, © OpenStreetMap contributors, ODbL 1.0 |
| `../11_MAP_GEOREFERENCE/AXIS_EVIDENCE_RAW.json` | Titik ukur sumbu istana |
| `../12_GRID_QUANTIZATION/grid_quantization.py` | Aturan pembulatan ADR-012 |
| `SITE_PLACEMENT_MASTER.json` | Situs kanonis; hanya dibaca |

## Dua patch yang belum diterapkan
Keduanya dokumen usulan. **Jangan diterapkan** sebelum ADR-008 disetujui pemilik.

- [`ADR-008-PROPOSED-JINGSHAN-EXCEPTION.patch`](../../../docs/reports/ADR-008-PROPOSED-JINGSHAN-EXCEPTION.patch): pengecualian relief untuk Jingshan
- [`ADR-008-PROPOSED-SHOUHUANG-CLEARANCE.patch`](../../../docs/reports/ADR-008-PROPOSED-SHOUHUANG-CLEARANCE.patch): pengecualian jarak aula dan gerbang Shouhuang

## Temuan yang lebih baru
Studi hidrologi ditulis sesudah folder ini dan mengoreksi sebagian hitungannya:

- **Dinding penahan sudah dirancang ulang dan ADR-008 sudah diperbarui.** Kedua dinding tetap belum boleh dinyatakan aman; penurunan dan survei tanah masih menjadi penghalang.
- Saran bahwa muka moat Y 61 lebih baik tidak berlaku lagi. Lihat [rencana drainase](../15_HYDROLOGY/JINGSHAN-DRAINAGE-PLAN.md).
- Halaman Shouhuang masih memerlukan dua saluran tertutup, dan berat bukit menurunkan tanahnya sendiri. Lihat [rancangan Sistem C](../15_HYDROLOGY/SYSTEM_C_FLOOD_RELIEF/SYSTEM-C-DESIGN-REPORT.md).

## Menjalankan ulang
Folder ini hanya memerlukan Python 3, tanpa paket tambahan. Persiapan klon ada di [README hidrologi](../15_HYDROLOGY/README.md). Jalankan dari folder ini:

```powershell
python north_axis_study.py --out .
```

```powershell
python jingshan_checks.py --out .
```

```powershell
python jingshan_tolerance_audit.py --out .
```

```powershell
python layout_options.py --out .
```

```powershell
python alternative2_audit.py --out .
```

```powershell
python final_audit.py --out .
```

```powershell
python wall_revision.py --out .
```

```powershell
python -m unittest test_north_axis test_layout_options test_alternative2 test_final_audit test_wall_revision
```

Tes berjumlah 78. Beberapa di antaranya memeriksa bahwa ADR-008 tetap Proposed dan bahwa kedua patch belum diterapkan.
