# Pengalihan banjir ekstrem Sungai Timur

Status: **PROPOSED**. Mulai dari [laporan](EXTREME-FLOOD-DIVERSION-REPORT.md). Semua bangunan di luar peta adalah usulan di atas tanah yang diandaikan. Data kanonis tidak diubah.

| File | Isi |
|---|---|
| `diversion.py` | Kota, sungai, dan wilayah luar dalam satu neraca air; empat alternatif dan 66 simulasi |
| `second_calculation.py` | Hitungan kedua dengan rumus sendiri |
| `diversion_tables.py`, `drawings.py` | Tabel dan gambar |
| `test_diversion.py` | Tes |

## Menjalankan ulang
Diperlukan Python 3 dan numpy. Jalankan dari folder ini; `D:\hasil` hanya contoh folder kosong di luar repository. Dengan RAM 8 GB, pakai paling banyak 4 proses.

```powershell
python diversion.py --cache D:\hasil\pengalihan --jobs 4
```

```powershell
python second_calculation.py --out .
```

```powershell
python diversion_tables.py --cache D:\hasil\pengalihan --out .
```

```powershell
python drawings.py --cache D:\hasil\pengalihan --out .
```

```powershell
python test_diversion.py
```

Huruf pada nomor skenario adalah alternatifnya. 01–10: skenario wajib. 11–12: banjir lebih lama dan tanah lebih tinggi. D13–D25: uji tambahan untuk alternatif D. E01–E02: tanpa pengalihan. Z01–Z03: pemeriksaan ketelitian.
