# Sistem C revisi 1

Status: **PROPOSED**. Mulai dari [laporan revisi](REVISION-REPORT.md). Tidak ada data kanonis yang diubah, dan rancangan lama tetap tersimpan.

| File | Isi |
|---|---|
| `revision.py` | Rancangan revisi dan 49 simulasi |
| `emptying.py` | Rute, muka air sepanjang saluran, dan pengosongan jam demi jam |
| `bridge.py` | Jembatan Andingmen: letak, lebar, dan jalur jalan |
| `second_solver.py` | Pemeriksaan dengan pemecah independen |
| `tables.py` | Tabel dan gambar |
| `test_revision.py` | Tes |

## Menjalankan ulang
Diperlukan Python 3 dan numpy. Jalankan dari folder ini; `D:\hasil` hanya contoh folder kosong di luar repository. Dengan RAM 8 GB, pakai paling banyak 4 proses.

```powershell
python revision.py --cache D:\hasil\revisi --jobs 4
```

```powershell
python second_solver.py --out .
```

```powershell
python tables.py --cache D:\hasil\revisi --out .
```

```powershell
python test_revision.py
```

N01–N19: badai dan keadaan sungai. N20–N35: penyumbatan, kegagalan padang, dan pembanding. N40–N49: katup sungai dan aliran balik. N50–N54: katup saluran pengosongan. N60–N61: ketelitian hitungan.
