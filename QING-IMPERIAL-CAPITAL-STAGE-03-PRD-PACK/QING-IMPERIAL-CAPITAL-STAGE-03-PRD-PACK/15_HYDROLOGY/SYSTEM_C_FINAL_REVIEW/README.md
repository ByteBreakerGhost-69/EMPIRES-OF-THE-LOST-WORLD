# Audit akhir Sistem C untuk ADR-007

Hasil: **REQUIRES REVISION**. Mulai dari [laporan kesiapan keputusan](ADR-007-DECISION-READINESS-REPORT.md). Rancangan yang tercatat tidak diubah; pilihan baru hanya diuji.

| File | Isi |
|---|---|
| `failures.py` | 35 kegagalan tambahan dan 5 pilihan ukuran pada dua badai |
| `critical.py` | X2, O1–O3, W17, kegagalan gabungan, sungai berkapasitas terbatas, dan usulan revisi: 56 simulasi |
| `independent.py` | Pemecah kedua dengan rumus aliran sendiri |
| `routes.py` | Rute W24, W27, dan W28 |
| `outlet_river.py` | Drainase Jingshan jam demi jam, dan kapasitas sungai |
| `review_checks.py`, `review_tables.py` | Dampak, pemulihan, tabel, dan grafik |
| `test_final_review.py` | Tes |

## Menjalankan ulang
Diperlukan Python 3 dan numpy. Jalankan dari folder ini; `D:\hasil` hanya contoh folder kosong di luar repository. Dua folder pertama dibuat oleh skrip di `SYSTEM_C_RESERVE` dan `SYSTEM_C_VS_D`.

```powershell
python failures.py --cache D:\hasil\kegagalan
```

```powershell
python critical.py --cache D:\hasil\kritis
```

```powershell
python independent.py --out .
```

```powershell
python routes.py --out .
```

```powershell
python review_tables.py --reserve D:\hasil\cadangan --failures D:\hasil\kegagalan --critical D:\hasil\kritis --compare D:\hasil\c-dan-d --out .
```

```powershell
python test_final_review.py
```

## Kode skenario
M: badai rancangan. F: kegagalan tambahan. G: kasus kritis; yang diawali "Uji" bukan bagian rancangan. R: sungai berkapasitas terbatas. V: usulan revisi. U: pilihan ukuran. B: Sistem C dan D tanpa padang, dengan sungai yang sama.
