# Penerima air di hilir

Status: **proposal terpisah, PROPOSED**, hanya untuk dunia Java. Mulai dari [proposal](SOUTHERN-RECEIVER-PROPOSAL.md). Data kanonis dan modul studi lama hanya dibaca.

| File | Isi |
|---|---|
| `receiver.py` | Penerima sebagai bagian jaringan kota, sungai, dan alternatif D; 66 simulasi |
| `second_receiver.py` | Hitungan kedua dengan rumus sendiri, dan pengosongan jangka panjang |
| `receiver_tables.py`, `receiver_drawings.py` | Tabel dan gambar |
| `boundary.py` | Batas keluar terkendali 17 m³/detik, dengan pembanding 15: 47 simulasi, neraca, dan aliran normal jangka panjang |
| `southern_reservation.py` | Reservasi penerima, penggunaan lahan gabungan, dan peta |
| `test_receiver.py` | Tes |

## Menjalankan ulang
Diperlukan Python 3 dan numpy. Jalankan dari folder ini; `D:\hasil` hanya contoh folder kosong di luar repository. Dengan RAM 8 GB, pakai paling banyak 4 proses. Simulasinya memerlukan sekitar 10 menit.

```powershell
python receiver.py --cache D:\hasil\penerima --jobs 4
```

```powershell
python receiver_tables.py --cache D:\hasil\penerima --out .
```

```powershell
python second_receiver.py --cache D:\hasil\penerima --out .
```

```powershell
python receiver_drawings.py --cache D:\hasil\penerima --out .
```

```powershell
python boundary.py --cache D:\hasil\batas --out . --jobs 4
```

```powershell
python southern_reservation.py --out .
```

```powershell
python test_receiver.py
```

Huruf pada nomor skenario: P dataran, W telaga, T bertingkat, N tanpa penerima, Z pemeriksaan ketelitian, B batas keluar saat banjir, F aliran normal, akhiran `-15` pembanding dengan batas 15.
