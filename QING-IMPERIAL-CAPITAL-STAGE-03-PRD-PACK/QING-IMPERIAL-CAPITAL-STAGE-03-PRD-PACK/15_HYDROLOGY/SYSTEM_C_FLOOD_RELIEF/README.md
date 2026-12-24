# Sistem C dengan pengaman banjir

Status: **PROPOSED**. Mulai dari [laporan rancangan](SYSTEM-C-DESIGN-REPORT.md).

Skrip di sini memuat jaringan Sistem C yang lama tanpa mengubahnya, lalu menambahkan pengaman banjir hanya di memori. Hasil simulasi sebelumnya tetap ada di folder induk dan di `SYSTEM_C_VS_D`.

| File | Isi |
|---|---|
| `relief.py` | Jalur limpasan darurat, padang tahan banjir, dan pelimpah sungai |
| `scenarios.py` | 22 badai |
| `review.py` | Kapasitas, jembatan, arah sungai, bawah tanah, dan dinding |
| `tables.py`, `figures.py` | Tabel dan gambar |
| `test_relief.py` | 16 tes |

## Menjalankan ulang
Diperlukan Python 3 dan numpy. Jalankan dari folder ini; `hasil` adalah folder sementara di luar repository.

```powershell
python scenarios.py --cache D:\hasil
```

```powershell
python tables.py --cache D:\hasil --out .
```

```powershell
python figures.py --cache D:\hasil --out .
```

```powershell
python test_relief.py
```

## Asumsi
Semua asumsi dasar sama dengan [perbandingan C dan D](../SYSTEM_C_VS_D/README.md). Tambahannya:

| Asumsi | Nilai |
|---|---|
| Padang tahan banjir | 1.150 × 1.280 blok, dasar Y 60, kering di awal badai; tepinya dianggap tegak |
| Ambang W22, W25, W23 | Y 62,2; lebar 41, 41, dan 101 |
| Ambang irigasi I04 | Y 62,4; lebar 21 |
| Pelimpah sungai O1, O2, O3 | Y 62,45; lebar 101, 61, dan 61; air tidak bisa masuk balik |
| Pintu X2 | Terbuka sejak badai mulai |
| Semua pintu sungai tertutup | W17, W21, D05, I1b, I03, dan W24 tidak mengalirkan apa pun |
| Lapisan kedap padang | Tidak dihitung; rembesan selama badai dianggap nol |
