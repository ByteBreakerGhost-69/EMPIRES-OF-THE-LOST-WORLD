# Cadangan banjir Sistem C yang diperbesar

Status: **PROPOSED**. Mulai dari [laporan cadangan banjir](FLOOD-RESERVE-REPORT.md).

| File | Isi |
|---|---|
| `reserve.py` | Rancangan sebelum dan sesudah; memuat jaringan lama tanpa mengubahnya |
| `optimise.py` | Pencarian rancangan yang paling efisien |
| `reserve_scenarios.py` | 28 badai dan kegagalan |
| `clash.py` | Pemeriksaan tabrakan |
| `reserve_tables.py`, `reserve_figures.py` | Tabel dan gambar |
| `test_reserve.py` | 18 tes |

## Menjalankan ulang
Diperlukan Python 3 dan numpy. Jalankan dari folder ini; `hasil` adalah folder sementara di luar repository.

```powershell
python optimise.py --out .
```

```powershell
python reserve_scenarios.py --cache D:\hasil
```

```powershell
python reserve_tables.py --cache D:\hasil --out .
```

```powershell
python reserve_figures.py --cache D:\hasil --out .
```

```powershell
python test_reserve.py
```

**Ketergantungan:** semua skrip hidrologi membaca geometri Jingshan dari [`14_NORTH_AXIS`](../../14_NORTH_AXIS/README.md), yaitu studi ADR-008. Panduan dari klon baru ada di [README hidrologi](../README.md).

## Asumsi tambahan
Asumsi dasar sama dengan [Sistem C](../SYSTEM_C_FLOOD_RELIEF/README.md) dan [perbandingan C dan D](../SYSTEM_C_VS_D/README.md).

| Asumsi | Nilai |
|---|---|
| Kedua petak utara | Dihitung sebagai satu badan air; tepinya tegak |
| Moat kota | Dibagi menjadi bagian utara dan timur, supaya hambatan aliran ke utara ikut dihitung |
| Masukan utara W26 | Dua bukaan, masing-masing 51 blok, ambang Y 62,2 |
| Limpasan irigasi I04, I05 | Lebar 21, ambang Y 62,4 |
| Pelimpah reservoir O4 | Lebar 9, ambang Y 64,5, ke kanal irigasi utara |
| Mulut sungai W17 | Lima bukaan; pintu cadangan turun 2 jam setelah badai mulai, bila ada |
| Lapisan dan lereng tepi padang | Tidak dihitung; lereng 1:2 mengurangi tampungan sekitar 2% |
