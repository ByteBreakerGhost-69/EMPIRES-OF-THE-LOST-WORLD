# Perbandingan Sistem C dan D

Status: **PROPOSED**. Semua hitungan hanya membaca data proyek dan menulis ke folder hasil. Tidak ada blok yang ditempatkan.

Mulai dari [laporan perbandingan](C-VS-D-COMPARATIVE-REPORT.md).

| File | Isi |
|---|---|
| `scenarios.py` | Daftar skenario yang sama untuk kedua sistem, dan simulasinya |
| `impacts.py` | Tampungan, galian, jembatan, dinding, bawah tanah, dan data kanonis |
| `tables.py`, `figures.py` | Tabel dan gambar |
| `test_comparison.py` | 15 tes |

## Menjalankan ulang
Diperlukan Python 3 dan numpy. Jalankan dari folder ini; `hasil` adalah folder sementara di luar repository. Simulasi memakan beberapa menit.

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
python test_comparison.py
```

## Asumsi yang sama untuk C dan D

| Asumsi | Nilai |
|---|---|
| Skala hidrolik | 1 blok = 1 m; muka air Y dibaca sebagai bidang permukaan |
| Hujan | Bentuk segitiga, 24 jam kecuali ditulis lain, lalu 18 jam tanpa hujan |
| Limpasan | Istana 80%; Imperial City dan Inner City 75%; Outer City 65%; perluasan 35% |
| Got jalan | 50 mm per jam di kota, 10 di luar, tidak berfungsi bila air penerima mendekati tanah |
| Pasokan | 2 m³/detik dari barat laut dan 0,2 m³/detik air kotor |
| Penguapan dan rembesan | 7 mm per hari |
| Kekasaran | Kanal 0,025; sungai 0,03; tanah 0,05 |
| Tanah | Rata di Y 64; tembok kota menahan aliran |
| Pelimpah darurat W22 | Lebar 21, ambang Y 62,6, bekerja kecuali ditulis gagal |
| Awal setiap skenario | Muka air normal masing-masing sistem |
| Grid dan langkah waktu | Sel 50 blok dan 10 menit; diperiksa dengan sel 100 blok dan 5 menit |

Pada skenario "dikuras dulu", tingkat bawah diturunkan paling banyak 0,5 blok dan tidak pernah lebih rendah dari 2 cm di atas sungai normal, karena air keluar dengan gravitasi.
