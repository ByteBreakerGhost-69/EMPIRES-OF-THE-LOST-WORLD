# Gelombang banjir Sungai Timur

Status: **PROPOSED**. Mulai dari [laporan](EAST-RIVER-FLOOD-REPORT.md). Keputusan pemilik 24 Desember 2026: debit normal 15 dan puncak 250 m³/detik. Data kanonis tidak diubah.

| File | Isi |
|---|---|
| `east_river.py` | Sungai sebagai bagian jaringan, gelombang banjir, luapan, dan 66 simulasi |
| `second_solver.py` | Pemecah kedua dengan rumus sendiri, termasuk sungai yang tidak tunak |
| `tables.py` | Tabel dan gambar |
| `test_river.py` | Tes |

## Menjalankan ulang
Diperlukan Python 3 dan numpy. Jalankan dari folder ini; `D:\hasil` hanya contoh folder kosong di luar repository. Dengan RAM 8 GB, pakai paling banyak 4 proses.

```powershell
python east_river.py --cache D:\hasil\sungai --jobs 4
```

```powershell
python second_solver.py --out .
```

```powershell
python tables.py --cache D:\hasil\sungai --out .
```

```powershell
python test_river.py
```

P01–P05: badai dengan puncak 250. P11–P24: kapasitas palung. P31–P44: puncak 150 dan 75. P51–P59: waktu datang dan hilir peta. P60–P62: debit tetap, untuk mencocokkan hasil lama. P70–P88: kegagalan. P90–P95: pengosongan. H01–H04: banjir alami 2.200.
