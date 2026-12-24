# Hidrologi ibu kota Qing: panduan membaca dan menjalankan ulang

Status: **PROPOSED**. Folder ini mendukung [ADR-007](../../../docs/decisions/ADR-007-CAPITAL-HYDROLOGY.md). Semua hasil adalah hitungan dengan asumsi dan belum diuji di Minecraft.

## Mulai membaca
1. **[Sistem C revisi 1](SYSTEM_C_REVISION_1/REVISION-REPORT.md)**, rancangan draf yang terbaru
2. **[Debit dan luapan Sungai Timur](EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md)**
3. **[Pengalihan banjir ekstrem dan batas luar peta](EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md)**
4. **[Usulan reservasi lahan di dunia Java](FLOOD_RESERVATION_PROPOSAL/FLOOD-RESERVATION-PROPOSAL.md)**
5. **[Penerima air di hilir](SOUTHERN_RECEIVER/SOUTHERN-RECEIVER-PROPOSAL.md)**
6. **[Audit akhir dan kesiapan ADR-007](SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md): REQUIRES REVISION**
7. [Cadangan banjir yang diperbesar](SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md), rancangan yang diaudit
8. [Rancangan Sistem C](SYSTEM_C_FLOOD_RELIEF/SYSTEM-C-DESIGN-REPORT.md)
9. [Perbandingan Sistem C dan D](SYSTEM_C_VS_D/C-VS-D-COMPARATIVE-REPORT.md)
10. [Rencana induk](CAPITAL-HYDROLOGY-MASTERPLAN.md), dengan daftar dokumen lainnya

## Yang diperlukan skrip
Semuanya ada di repository. Tidak ada file dari luar.

| Masukan | Letak |
|---|---|
| Situs, struktur, jalan, dan sungai kanonis; hanya dibaca | `SITE_PLACEMENT_MASTER.json`, `blueprints/json/structure_registry.json`, `INFRASTRUCTURE_NETWORK_MASTER.json` |
| Aturan validator; hanya dibaca | `scripts/validate_pack.py` |
| Sumbu dan titik ukur istana | [`11_MAP_GEOREFERENCE`](../11_MAP_GEOREFERENCE) |
| Pembulatan ke grid | [`12_GRID_QUANTIZATION`](../12_GRID_QUANTIZATION) |
| Geometri Jingshan, Shouhuang, dan ruang utara | [`14_NORTH_AXIS`](../14_NORTH_AXIS/README.md) |
| Curah hujan, limpasan, tanah, dan debit | Ditulis di dalam skrip dan di README setiap subfolder |

## Persiapan
Diuji dengan Python 3.14.6 dan numpy 2.5.2 di Windows 11. Nama file di repository ini panjang, jadi Git di Windows memerlukan `core.longpaths`.

```powershell
git clone -c core.longpaths=true --branch stage-03-docs https://github.com/ByteBreakerGhost-69/EMPIRES-OF-THE-LOST-WORLD.git
```

```powershell
python -m pip install -r requirements.txt
```

## Menjalankan ulang studi dasar
Jalankan dari folder ini. `D:\hasil-dasar` hanya contoh; pakai folder kosong mana pun di luar repository.

```powershell
python flood_ground.py --cache D:\hasil-dasar
```

```powershell
python water_network.py --out .
```

```powershell
python jingshan_hydrology.py --out .
```

```powershell
python reconciliation.py --cache D:\hasil-dasar --out .
```

```powershell
python water_maps.py --cache D:\hasil-dasar --out .
```

Simulasi badai adalah langkah yang paling lama, beberapa menit pada komputer dengan 8 inti. Folder hasilnya tidak disimpan di Git karena bisa dibuat ulang; ringkasannya ada di `FLOOD_SCENARIOS.csv`.

Studi lanjutan punya perintahnya sendiri: [C dan D](SYSTEM_C_VS_D/README.md), [Sistem C](SYSTEM_C_FLOOD_RELIEF/README.md), [cadangan banjir](SYSTEM_C_RESERVE/README.md), [audit akhir](SYSTEM_C_FINAL_REVIEW/README.md), [revisi 1](SYSTEM_C_REVISION_1/README.md), [Sungai Timur](EAST_RIVER_FLOOD/README.md), [pengalihan banjir ekstrem](EXTREME_FLOOD_DIVERSION/README.md), [reservasi lahan](FLOOD_RESERVATION_PROPOSAL/README.md), dan [penerima hilir](SOUTHERN_RECEIVER/README.md).

## Tes
| Folder | Berkas tes | Jumlah |
|---|---|---|
| `12_GRID_QUANTIZATION` | `test_grid_quantization.py` | 23 |
| `14_NORTH_AXIS` | lima berkas | 78 |
| `15_HYDROLOGY` | `test_hydrology.py` | 33 |
| `15_HYDROLOGY/SYSTEM_C_VS_D` | `test_comparison.py` | 15 |
| `15_HYDROLOGY/SYSTEM_C_FLOOD_RELIEF` | `test_relief.py` | 16 |
| `15_HYDROLOGY/SYSTEM_C_RESERVE` | `test_reserve.py` | 18 |
| `15_HYDROLOGY/SYSTEM_C_FINAL_REVIEW` | `test_final_review.py` | 18 |
| `15_HYDROLOGY/SYSTEM_C_REVISION_1` | `test_revision.py` | 17 |
| `15_HYDROLOGY/EAST_RIVER_FLOOD` | `test_river.py` | 17 |
| `15_HYDROLOGY/EXTREME_FLOOD_DIVERSION` | `test_diversion.py` | 17 |
| `15_HYDROLOGY/FLOOD_RESERVATION_PROPOSAL` | `test_reservation.py` | 18 |
| `15_HYDROLOGY/SOUTHERN_RECEIVER` | `test_receiver.py` | 18 |
| **Jumlah** | | **288** |

Setiap berkas dijalankan dengan `python nama_berkas.py` dari foldernya. Validator proyek dijalankan dari akar repository:

```powershell
python scripts/validate_pack.py
```

Pada klon baru hasilnya 466 pemeriksaan lulus.
