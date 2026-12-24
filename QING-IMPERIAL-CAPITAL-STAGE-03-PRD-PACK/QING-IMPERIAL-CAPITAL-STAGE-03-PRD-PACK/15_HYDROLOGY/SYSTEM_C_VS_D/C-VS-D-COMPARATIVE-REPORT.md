# Sistem C dan Sistem D: laporan perbandingan

Status: **PROPOSED**. 23 Desember 2026. Tidak ada sistem yang diterima. Sungai Timur dan Taman Timur tetap di elevasi kanonis; Sistem D hanya dihitung.

## Ringkasan
- **D lebih kuat terhadap banjir.** Muka moat tertingginya rata-rata 0,43 blok lebih rendah, dan batas Y 63 terjaga di 13 dari 21 skenario. Pada C: 8 dari 21.
- **D bergantung pada air di luar peta.** Bila air di hilir tetap Y 62, sungai tidak bisa turun ke Y 61. Tingkat bawah D lalu naik ke Y 62 rata dan kehilangan cadangan terhadap sungai.
- **Keduanya gagal** pada hujan 200 mm dengan pintu tertutup.
- **Rekomendasi: Sistem C sekarang, Sistem D sebagai cadangan.** Alasannya di bagian 8.

## 1. Muka air normal

![Peta elevasi](ELEVATION-MAP-C-AND-D.svg)

| Badan air | C | D | D bila hilir tetap Y 62 |
|---|---|---|---|
| Reservoir | 64,00 | 64,00 | 64,00 |
| Shichahai | 63,00 | 63,00 | 63,00 |
| Danau kekaisaran | 62,50 | 62,00 | 62,02 |
| Moat istana, barat / timur | 62,30 / 62,21 | 61,90 / 61,76 | 62,00 / 62,00 |
| Yuhe dan Taman Timur | 62,20 | 61,75 | 62,00 |
| Air Emas Luar, moat kota, kanal buangan | 62,11 | 61,51 | 62,00 |
| Kolam selatan | 62,09 | 61,24 | 62,00 |
| Sungai Timur | 62,00 | 61,00 | 62,00 |

Taman Timur tidak bisa tepat di Y 61,00. Airnya harus lebih tinggi daripada kanal buangan, jadi muka operasinya 61,75. Di Minecraft ia tampil sebagai lapisan Y 61.

## 2. Apakah aliran D berfungsi?

![Diagram aliran](FLOW-DIAGRAM-C-AND-D.svg)

**Ya, bila sungai benar-benar di Y 61.** Semua ruas mengalir ke arah rancangan, neraca airnya menutup, dan debit normalnya sama dengan C.

| Uji | C | D |
|---|---|---|
| Kanal buangan utama di atas sungai | 0,11 | 0,51 |
| Debit sungai yang mulai menahan buangan utama | 76 m³/detik | 175 m³/detik |
| Pasokan setengah atau satu setengah kali | Tetap mengalir | Tetap mengalir |
| Hilir tetap Y 62 | Keadaan normal C | Mengalir, tetapi cadangannya nol |

**Masalah baru pada D:**
1. **Batas hilir.** Data dunia menetapkan Y 62 sebagai muka air acuan semua wilayah. Garis sungai berhenti di Z 9500, dan tidak ada data di luarnya.
2. **Terjunan lebih tinggi.** Air masuk moat kota jatuh 1,49 blok, dari 0,89 di C. Kecepatannya sekitar 5,4 m/detik, jadi dasar batunya perlu kolam peredam.
3. **Moat dan Taman Timur tampil di lapisan Y 61**, 1 blok lebih rendah daripada danau istana di sebelahnya.
4. **Katup macet lebih merusak.** Dengan sungai Y 64, air yang masuk 3,7 juta m³ pada D dan 2,2 juta m³ pada C.

![Profil memanjang](LONG-PROFILES-C-AND-D.svg)

## 3. Banjir pada skenario yang sama

![Muka air tertinggi](SCENARIO-PEAKS-C-AND-D.svg)

Muka air tertinggi di moat istana. **Tebal**: melewati Y 63.

| # | Skenario | C | D |
|---|---|---|---|
| 01 | 100 mm, pintu terbuka, sungai Y 62 | 62,30 | 62,00 |
| 02 | 200 mm, pintu terbuka, sungai Y 62 | 62,30 | 62,02 |
| 15 | 200 mm dalam 6 jam, pintu terbuka, sungai Y 62 | 62,30 | 62,17 |
| 03 | 100 mm, sungai Y 63 | 63,00 | 62,72 |
| 04 | 200 mm, sungai Y 63 | **63,02** | **63,01** |
| 05 | 100 mm, sungai Y 64 | **63,17** | 62,73 |
| 06 | 200 mm, sungai Y 64 | **63,96** | **63,43** |
| 20 | 100 mm, banjir sungai yang sama (naik 2 blok) | 62,94 | 62,03 |
| 21 | 200 mm, banjir sungai yang sama (naik 2 blok) | **63,67** | 62,69 |
| 07 | 100 mm, semua pintu sungai tertutup | **63,19** | 62,73 |
| 08 | 200 mm, semua pintu sungai tertutup | **64,01** | **63,51** |
| 09 | 100 mm, semua pintu tertutup, juga di dalam kota | **63,19** | 62,73 |
| 10 | 200 mm, semua pintu tertutup, juga di dalam kota | **64,01** | **63,51** |
| 11 | 100 mm, mulut sungai tersumbat 75% | 62,31 | 62,02 |
| 12 | 200 mm, mulut sungai tersumbat 75% | 62,31 | 62,07 |
| 13 | 100 mm, pintu tertutup, pelimpah gagal | **63,43** | 62,93 |
| 14 | 200 mm, pintu tertutup, pelimpah gagal | **64,02** | **63,94** |
| 16 | 100 mm, sungai Y 64, satu katup macet terbuka | **64,00** | **64,00** |
| 17 | 100 mm, pintu tertutup, dikuras dulu, pasokan berhenti | 62,84 | 62,16 |
| 18 | 200 mm, pintu tertutup, dikuras dulu, pasokan berhenti | **63,82** | **63,04** |
| 19 | Terburuk yang masuk akal | **63,80** | **63,18** |

- **Skenario 19:** hujan 200 mm, sungai naik ke Y 64 lalu surut, mulut sungai tersumbat 50%, pelimpah gagal, dan got jalan setengah tersumbat.
- **Skenario 20 dan 21** memberi kedua sistem banjir sungai yang sama besar, bukan elevasi yang sama. Karena sungai D mulai 1 blok lebih rendah, puncaknya Y 63, bukan Y 64.
- **Kegagalan pompa** tidak memengaruhi tabel ini, karena jaringan di permukaan tidak memakai pompa. Pengaruhnya di bawah tanah ada di bagian 6.

**Bila hilir D tetap Y 62:** hujan 100 mm dengan pintu tertutup mencapai 62,92, dan 200 mm mencapai 63,89. Itu masih sedikit lebih rendah daripada C, karena Sistem C menyimpan air lebih tinggi untuk mendapat beda tinggi.

**Neraca massa:** 55 simulasi, selisih terbesar 5 per satu miliar dari air yang masuk. Kesalahan terbesar per langkah 0,000001 m³/detik. Semuanya konvergen. Data lengkap: [ALL_SCENARIOS.csv](ALL_SCENARIOS.csv).

## 4. Kapasitas dan debit

| Ruang sampai Y 63, ribu m³ | Luas, ribu m² | C | D |
|---|---|---|---|
| Danau kekaisaran | 498 | 248 | 497 |
| Moat istana | 479 | 357 | 561 |
| Air Emas Dalam dan Luar | 67 | 58 | 94 |
| Yuhe, Taman Timur, kanal buangan | 129 | 106 | 170 |
| Moat kota | 349 | 311 | 520 |
| Drainase kotor dan kolam selatan | 888 | 805 | 1.559 |
| Irigasi | 155 | 138 | 278 |
| Reservoir dan Shichahai | 401 | 0 | 0 |
| **Jumlah** | **2.966** | **2.023** | **3.679** |

- **Reservoir** menyimpan 966 ribu m³ pada kedua sistem. Ruang cadangannya 276 ribu m³ di bawah tanggul Y 66, di luar tabel ini.
- **Debit masuk tertinggi** sekitar 60 m³/detik pada 100 mm, 120 pada 200 mm, dan 410 pada 200 mm dalam 6 jam. Pasokan normal hanya 2,2.
- **Debit keluar:** pada beda muka air 10 cm, pintu W17 mampu sekitar 170 m³/detik. Yang membatasi adalah sungai, bukan pintunya.
- **Pelimpah darurat** mampu 9 m³/detik pada Y 63, 31 pada Y 63,5, dan 59 pada Y 64. Yang terpakai paling banyak 17 di C dan 20 di D, atau 37 dan 43 bila satu katup sungai macet terbuka.

## 5. Risiko genangan

![Peta risiko](FLOOD-RISK-MAP-C-AND-D.svg)

| Luas yang pernah basah 2 cm atau lebih | C | D |
|---|---|---|
| Forbidden City, hujan 200 mm dengan pintu terbuka | 6% | 0% |
| Forbidden City, termasuk skenario kegagalan | 100% | 100% |
| Imperial City, termasuk skenario kegagalan | 100% | 21% |
| Inner City, termasuk skenario kegagalan | 100% | 26% |
| Outer City, termasuk skenario kegagalan | 40% | 7% |

- Genangan paling dalam sekitar 5 cm pada kedua sistem, bila tanah rata di Y 64. Lantai di Y 65 tetap kering.
- Angka 100% pada C berasal dari air yang hanya 1–2 cm di atas tanah pada skenario 14. Nilainya peka terhadap perubahan kecil.
- Forbidden City basah pada kedua sistem bila satu katup macet terbuka saat sungai Y 64.

## 6. Dampak Sistem D pada proyek

| Bagian | Dampak D dibanding C |
|---|---|
| **East Garden** | Air turun dari 62,20 ke 61,75 dan dalamnya dari 5,2 ke 4,75. Tepi ke air menjadi 2,25 blok. Letak dan dasar Y 57 tetap. Catatan kanonisnya harus berubah |
| **Forbidden City** | Moat tampil di Y 61. Banjir lebih rendah. Letak tidak berubah |
| **Imperial Vault** | Rembesan turun kurang dari 1%. Tidak ada perubahan berarti |
| **Air Emas** | Debit sama, 92 liter per detik di bagian dalam. Air Emas Luar turun 0,6 blok |
| **Shichahai** | Muka normal sama. Pada hujan 100 mm dengan pintu tertutup, 63,03 dibanding 63,20 |
| **Jembatan Wanning** | Ruang bebas naik dari 1,80 ke 2,25; terjunan di hulunya dari 0,80 ke 1,25 |
| **Bawah tanah** | Pekerja pompa berkurang 1–6%. Gravitasi tetap tidak mungkin |
| **Jingshan** | Mulut saluran lebih bebas: 1,10–1,24 blok, dari 0,70–0,79 |

**Lima jembatan tetap gagal** memenuhi 5 blok:

| Jembatan | C | D |
|---|---|---|
| Sumbu upacara, depan Tian'anmen | 0,89 | 1,49 |
| Jembatan Wanning | 1,80 | 2,25 |
| Jalan taman di Yuhe | 2,89 | 3,49 |
| Jalan upacara selatan, moat kota | 1,89 | 2,49 |
| Sumbu upacara, depan Zhengyangmen | 1,89 | 2,49 |

**Dinding Jingshan.** Rancangan ADR-008 sekarang gagal pada kedua sistem. Daya dukung dinding utara saat normal 2,21 pada C dan 2,29 pada D, dengan patokan 3. Rancangan pengganti dengan telapak 15 dan 13 memenuhi patokan dinding pada keduanya. Penurunan tanah dan survei tetap belum selesai, jadi **dinding tetap belum boleh dinyatakan aman**.

Keuntungan D di sini adalah waktu: pada hujan 100 mm dengan pintu tertutup, moat C menutup mulut saluran Jingshan selama 25 jam, sedangkan moat D tidak menutupnya.

**Bila pompa bawah tanah berhenti:** bak penampung penuh setelah 3 hari pada kedua sistem. Setelah itu lantai Y 32 memerlukan sekitar 320 hari untuk tergenang 1 blok, dan lantai Vault lama sekitar 55 hari. Angka ini hanya berlaku bila lapisan kedapnya utuh.

## 7. Perbandingan rancangan

| | Sistem C | Sistem D |
|---|---|---|
| **Keunggulan** | Sungai dan taman kanonis tetap; galian lebih sedikit | Banjir lebih rendah; buangan lebih bebas; jembatan sedikit lebih tinggi |
| **Kelemahan** | Batas Y 63 lebih sering terlewati; harus dikuras sebelum badai | Memerlukan hilir Y 61; galian dan terjunan lebih besar |
| **Batas Y 63 terjaga** | 8 dari 21 skenario | 13 dari 21 |
| **Perubahan koordinat** | Tidak ada | Tidak ada |
| **Perubahan elevasi yang sudah kanonis** | Tidak ada | Sungai 62 → 61, dasar 56 → 55; Taman Timur 62 → 61 |
| **Galian tambahan** | – | Sekitar 1,47 juta blok di kanal dan kolam, dan 0,28 juta di sungai |
| **Dinding tambahan** | – | Sekitar 113 ribu blok |
| **Pemeliharaan** | Menguras sebelum badai; pintu sungai lebih sering menutup | Memeriksa kolam peredam dan gerusan; pengerukan lebih dalam |
| **Validator proyek** | Data lama lulus; Shichahai dan reservoir **gagal** | Sungai, taman, moat, kanal, Shichahai, reservoir **gagal** |

**Validator belum mengizinkan satu pun sistem bertingkat.** `scripts/validate_pack.py` mewajibkan muka air tepat Y 62 untuk setiap saluran di data kanonis. C hanya memerlukan pengecualian untuk badan air baru. D juga mengubah dua catatan lama dan aturan umum Y 62, yang tertulis di 17 file.

### Tingkat ketidakpastian

| Hasil | Ketidakpastian | Alasan |
|---|---|---|
| D lebih rendah daripada C saat banjir | **Rendah** | Tetap benar pada limpasan 20% lebih kecil dan lebih besar, grid, dan langkah waktu lain |
| Muka banjir yang tepat | **Sedang** | Limpasan ±20% menggeser C antara 63,03 dan 63,35, dan D antara 62,59 dan 62,85 |
| Sungai D bisa berada di Y 61 | **Sangat tinggi** | Tidak ada data di luar peta |
| Galian dan jembatan | **Rendah** | Dihitung dari geometri kerja |
| Dalam genangan di jalan | **Tinggi** | Tanah dianggap rata; got jalan belum dirancang |
| Dinding Jingshan | **Tinggi** | Tanah belum disurvei |
| Rembesan bawah tanah | **Tinggi** | Mutu lapisan kedap dan ukuran kompleks belum pasti |
| Perilaku di Minecraft | **Belum diuji** | – |

## 8. Rekomendasi
**Sistem C paling layak saat ini**, dengan tiga syarat:
1. Pelimpah darurat dibangun, dan tingkat bawah dikuras sebelum badai. Dengan itu hujan 100 mm saat semua pintu tertutup tertahan di 62,84.
2. Aturan validator diperluas lewat persetujuan terpisah, hanya untuk Shichahai dan reservoir.
3. Standar banjirnya ditulis jujur: hujan 200 mm dengan pintu tertutup akan meluap.

> **Catatan kemudian.** Pemilik lalu meminta kasus 200 mm dengan pintu tertutup diselesaikan, dan 200 mm menjadi badai rancangan. Dengan muka sungai yang dihitung, D tetap lebih rendah daripada C: 61,90 dibanding 62,75 pada 200 mm. Lihat [audit akhir](../SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md).

Alasannya:
- Keunggulan D bertumpu pada air Y 61 di luar peta, dan itu tidak bisa dibuktikan dari data proyek.
- Air Minecraft tidak menjalankan banjir ini dengan sendirinya. Manfaat D sebagian besar hanya ada di hitungan, sedangkan biayanya nyata: galian, perubahan data, dan moat yang tampak lebih rendah.
- C bisa diuji dulu di dunia uji tanpa menyentuh data kanonis.

**D layak dipilih** bila Anda menganggap keamanan banjir sebagai bagian penting dari kanon, dan menerima tiga hal: sungai di hilir peta ikut Y 61, dua catatan kanonis berubah, dan tepi peta di selatan dirancang khusus.

## 9. Koreksi terhadap laporan sebelumnya
- **Skenario "danau diturunkan dulu"** membiarkan kolam selatan turun di bawah muka sungai. Itu tidak mungkin tanpa pompa. Setelah diperbaiki, hujan 100 mm mencapai 62,91, bukan 62,89, dan hujan 200 mm mencapai 63,85, bukan 63,81. Kesimpulannya tidak berubah.
- **Sistem C tidak bebas perubahan aturan.** Laporan sebelumnya hanya menyebut data kanonis yang lama. Validator juga harus diperluas.
- **Angka C untuk pintu tertutup** sekarang 63,19, bukan 63,43, karena pelimpah darurat dianggap bagian rancangan. Angka tanpa pelimpah ada di skenario 13.

Asumsi dan cara menjalankan ulang: [README](README.md).
