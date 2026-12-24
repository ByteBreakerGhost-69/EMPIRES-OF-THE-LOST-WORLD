# Sistem muka air, arah sungai, dan bukti aliran

Status: **PROPOSED**. Rekomendasi: **sistem C, dua tingkat dengan ambang bertahap**.

## 1. Elevasi setiap sistem air

| Badan air | A | B | **C (usulan)** | D | Lapisan di game (C) | Dasar (C) | Tepi | Ruang bebas (C) |
|---|---|---|---|---|---|---|---|---|
| Sungai Timur | 62,00 | 62,00 | **62,00** | 61,00 | 62 | 56 | 64 | 2,00 |
| Reservoir Barat Laut | 63,00 | 64,00 | **64,00** | 64,00 | 64 | 57 | 66 | 2,00 |
| Shichahai | 62,00 | 63,00 | **63,00** | 63,00 | 63 | 58 | 64 | 1,00 |
| Danau kekaisaran | 62,00 | 62,00 | **62,50** | 62,00 | 62 | 57 | 64 | 1,50 |
| Moat istana, barat | 62,00 | 62,00 | **62,30** | 61,90 | 62 | 57 | 64 | 1,70 |
| Air Emas Dalam | 62,00 | 62,00 | **62,21** | 61,76 | 62 | 58 | 64 | 1,79 |
| Moat istana, timur | 62,00 | 62,00 | **62,21** | 61,76 | 62 | 57 | 64 | 1,79 |
| Air Emas Luar | 62,00 | 62,00 | **62,11** | 61,51 | 62 | 57 | 64 | 1,89 |
| Yuhe dan Taman Timur | 62,00 | 62,00 | **62,20** | 61,75 | 62 | 57 | 64 | 1,80 |
| Kanal buangan utama | 62,00 | 62,00 | **62,11** | 61,51 | 62 | 56 | 64 | 1,89 |
| Moat kota | 62,00 | 62,00 | **62,11** | 61,51 | 62 | 57 | 64 | 1,89 |
| Kolam selatan | 62,00 | 62,00 | **62,09** | 61,24 | 62 | 56 | 64 | 1,91 |
| Kanal irigasi | 62,00 | 62,00 | **62,11** | 61,21 | 62 | 57 | 64 | 1,89 |

Muka air tertinggi saat banjir ada di [ELEVATIONS_BY_SYSTEM.csv](ELEVATIONS_BY_SYSTEM.csv). Di sistem D dasar tingkat paling bawah ikut turun 1 blok.

## 2. Bukti bahwa airnya mengalir
Debit dan arah adalah **hasil** hitungan. Yang ditetapkan hanya pasokan, ukuran saluran, dan tinggi ambang.

![Arah aliran](FLOW-DIRECTION-DIAGRAM.svg)

- Pada sistem C, 32 dari 32 ruas mengalir ke arah rancangan, dan muka air hilir tidak pernah lebih tinggi daripada hulu.
- Dari 2.200 liter per detik yang masuk, 1.960 keluar ke sungai dan 240 menguap atau meresap.
- **Yang hampir tidak mengalir sebelum diperbaiki:**
  - Air Emas Dalam hanya mendapat 9 liter per detik pada sistem A, karena kedua ujungnya berada di moat yang sama. Sekat moat di Shenwumen menaikkannya menjadi 92.
  - Lingkar Taman Timur diam sebelum diberi ambang; kini 88 liter per detik.

Rincian keempat sistem: [GRAVITY_FLOW_PROOF.csv](GRAVITY_FLOW_PROOF.csv).

## 3. Cadangan terhadap sungai

| Sistem | Debit sungai yang mulai menahan buangan utama |
|---|---|
| A dan B | 1 m³/detik |
| **C** | **76 m³/detik** |
| D | 175 m³/detik |

Setelah batas itu, air kota tidak langsung berbalik karena ada pintu satu arah. Air naik dulu sampai melewati muka sungai, lalu mengalir lagi.

**Debit yang dipakai sekarang**, menurut keputusan pemilik: normal 15 m³/detik, dengan muka sungai paling tinggi 62,01, dan puncak badai rancangan 250. Lihat [laporan debit](EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md).

## 4. Arah Sungai Timur: utara ke selatan
Data kanonis tidak menyebut arah. Usulan ini didasarkan pada empat hal:

1. Beijing miring dari barat laut ke tenggara.
2. Tanah istana asli turun sekitar 1,8 m dari utara ke selatan.
3. Buangan air kotor berada di Z 7620, di hilir semua buangan bersih kota. Arah sebaliknya membawa air kotor melewati kota.
4. Titik garis kanonis diurutkan dari utara ke selatan. Ini petunjuk lemah, bukan bukti.

Sungai kanonis yang datar di Y 62 tetap bisa mengalir. Dengan ujung selatan di Y 62, ujung utaranya naik 0,08 blok pada 50 m³/detik, 0,31 pada 100, dan 1,05 pada 200.

**Belum selesai:** garis sungai berhenti di Z 500 dan Z 9500, di dalam batas ibu kota. Hulu dan hilirnya harus disambung ke tepi peta. Itu perubahan data kanonis dan belum dilakukan.

## 5. Rekomendasi
Sistem **C** untuk ADR-007. Sistem **D** lebih kuat terhadap banjir dan sungai, tetapi menurunkan Sungai Timur dan Taman Timur ke Y 61, dan memerlukan air Y 61 juga di hilir peta. Rinciannya ada di [laporan perbandingan C dan D](SYSTEM_C_VS_D/C-VS-D-COMPARATIVE-REPORT.md). Pemilik kemudian memilih C sebagai dasar pengembangan; ADR-007 tetap Proposed.

Validator proyek sekarang mewajibkan setiap saluran kanonis tepat di Y 62. Sistem apa pun yang bertingkat memerlukan perluasan aturan itu.

## 6. Arti "muka air Y" belum tegas
Di Minecraft, blok air sumber di lapisan 62 permukaannya berada sedikit di bawah Y 63. Data kanonis tidak menjelaskan apakah "Y 62" berarti lapisan blok atau bidang permukaannya. Ruang bebas di atas bergantung pada arti itu. Studi ini memakai bidang permukaan.
