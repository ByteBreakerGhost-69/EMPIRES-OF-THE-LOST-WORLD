# Cadangan banjir Sistem C yang diperbesar

Status: **PROPOSED**. 23 Desember 2026. Pemilik memilih "perbesar cadangan" sebagai arahan untuk draf. Itu bukan penerimaan ADR-007 dan bukan izin membangun.

**Hasil ini tidak membuktikan bahwa kota bebas banjir.** Hujan, limpasan, tanah, dan debit adalah asumsi, dan tidak ada yang diuji di Minecraft.

> **Audit akhir menemukan cacat di rancangan ini**, antara lain pintu X2, klep O1–O3, dan saluran pengosongan. Pintu X2, O1–O3, W24, dan W27 di laporan ini **digantikan dalam draf** oleh [revisi 1](../SYSTEM_C_REVISION_1/REVISION-REPORT.md). Hasilnya disimpan sebagai riwayat. Lihat juga [laporan kesiapan ADR-007](../SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md).

## Ringkasan

| | Sebelum | Sesudah |
|---|---|---|
| Muka moat pada badai rancangan (200 mm, sungai Y 64) | 62,93 | **62,69** |
| **Cadangan sampai batas Y 63** | **0,07 blok** | **0,31 blok** |
| Cadangan bila limpasan 20% lebih besar | −0,02 | 0,24 |
| Cadangan bila satu jalur darurat gagal | −0,13 | 0,28 |
| Hujan 300 mm, sungai Y 64 | 63,41 | 62,92 |
| Seluruh galian pengaman banjir | 7.215.921 blok | 9.299.990 blok |

Cadangan menjadi lebih dari empat kali lipat dengan tambahan galian **2.084.069 blok**, atau 29%.

## Koreksi terhadap rancangan sebelumnya
1. **Jalur barat W25 menabrak jalan kanonis.** Pada lebar 41 blok di X 540, jalur itu menimpa `west_inner_ring` di X 560 serta ujung `south_cross_avenue` dan `south_inner_ring`. Pemeriksaan sebelumnya hanya mencakup bangunan. Jalurnya sekarang di X 480, selebar 21, dan pemeriksaan jalan sudah menjadi bagian dari tes.
2. **Angka galian sebelumnya terlalu kecil.** Laporan itu menyebut 5,9 juta blok, yaitu padangnya saja. Dengan jalur darurat dan masukannya, jumlahnya 7,2 juta.

## 1. Mencari rancangan yang efisien

![Hasil pencarian](RESERVE-SEARCH.svg)

Dua belas rancangan diuji dengan tujuh badai dan kegagalan yang sama.

| Rancangan | Galian, juta blok | Cadangan | 300 mm | Satu jalur gagal |
|---|---|---|---|---|
| Sebelumnya | 7,22 | 0,07 | 63,40 | 63,12 |
| Padang selatan diperbesar 600 blok | 9,98 | **0,07** | 63,18 | 63,12 |
| Jalur dilebarkan menjadi 61 | 7,92 | 0,14 | 63,40 | 63,02 |
| Satu petak utara, selatan kecil | 7,20 | 0,17 | 63,48 | 62,84 |
| Dua petak utara, selatan 380 | 7,92 | 0,31 | 62,99 | 62,72 |
| Dua petak utara, selatan 530 | 8,61 | 0,31 | 62,95 | 62,72 |
| **Dua petak utara, selatan 680 (dipilih)** | **9,30** | **0,31** | **62,91** | **62,72** |
| Dua petak utara, selatan 830 | 9,99 | 0,31 | 62,88 | 62,72 |
| Pilihan dengan moat kota 31 | 9,89 | 0,33 | 62,93 | 62,69 |

- **Memperbesar padang selatan saja tidak menambah cadangan.** Pada badai rancangan, padang itu tidak penuh; airnya tertahan di perjalanan ke selatan.
- **Petak di utara jauh lebih efisien**, karena menempel pada moat kota dan tidak memerlukan jalur panjang.
- Dengan petak utara, jalur darurat selatan bisa **dipersempit** dari 41 menjadi 21, dan masukannya dari 101 menjadi 61.
- Versi "selatan 380" lebih murah, tetapi padang selatannya melewati Y 63 pada hujan 200 mm. Versi yang dipilih menjaganya di 62,65.
- Melebihi rancangan ini, setiap juta blok galian menambah cadangan paling banyak sekitar 0,03 blok.

Data: [SEARCH_RESULTS.csv](SEARCH_RESULTS.csv). Pencarian memakai grid 100 blok; rancangan terpilih diuji ulang pada grid 50 blok.

## 2. Rancangan terpilih

![Peta](RESERVE-MAP.svg)

| Bagian | Letak lokal | Ukuran | Berubah dari sebelumnya |
|---|---|---|---|
| Petak utara 1 | X 3320–4440, Z 715–1325 | 1.120 × 610, dasar Y 60 | **Baru** |
| Petak utara 2 | X 1900–3060, Z 715–1325 | 1.160 × 610, dasar Y 60 | **Baru** |
| Masukan utara W26 | X 4000 dan X 2500, dari moat kota | Dua bukaan 51, ambang Y 62,2 | **Baru** |
| Limpasan irigasi utara I05 | X 3600 dan X 2300 | Lebar 21, ambang Y 62,4 | **Baru** |
| Padang selatan | X 1250–2400, Z 7420–8100 | 1.150 × 680, dasar Y 60 | Diperkecil dari 1.280 |
| Jalur timur W22 | X 4513, Z 5560–7300 | Lebar 21 | Dipersempit, digeser 5 blok |
| Jalur barat W25 | X 480, Z 5560–7300 | Lebar 21 | Dipersempit, digeser 60 blok |
| Masukan selatan W23 | X 1850, Z 7300–7420 | Lebar 61 | Dipersempit |
| Pelimpah reservoir O4 | Reservoir ke kanal irigasi utara | Lebar 9, ambang Y 64,5 | **Baru** |
| Pelimpah sungai O1, O2, O3, dengan klep satu arah | Tepi sungai | Lebar 101, 61, 61 | Tetap |

Muka air normal Sistem C tidak berubah.

## 3. Hasil semua skenario

![Muka air tertinggi](RESERVE-PEAKS.svg)

Muka air tertinggi di moat istana. **Tebal**: melewati Y 63.

| # | Skenario | Sebelum | Sesudah |
|---|---|---|---|
| M22 | 200 mm, pintu terbuka, sungai Y 62 | 62,30 | 62,30 |
| M05 | 100 mm, semua pintu tertutup | 62,57 | 62,48 |
| M06 | 100 mm, sungai Y 64 | 62,64 | 62,49 |
| M01 | 200 mm, semua pintu tertutup | 62,71 | 62,62 |
| M03 | 200 mm, sungai Y 63 | 62,92 | 62,69 |
| **M02** | **200 mm, sungai Y 64 (badai rancangan)** | 62,93 | **62,69, terjaga** |
| M04 | Terburuk yang masuk akal | 62,91 | 62,68 |
| M07 | 300 mm, semua pintu tertutup | 62,83 | 62,73 |
| M08 | 300 mm, sungai Y 64 | **63,41** | 62,92 |
| M10 | 200 mm, limpasan 20% lebih besar | **63,02** | 62,76 |
| M09 | 200 mm dalam 6 jam, sungai Y 64 | **63,40** | **63,19** |
| M16 | Pelimpah sungai gagal | 62,93 | 62,69 |
| M11 | Jalur timur gagal | **63,13** | 62,72 |
| M12 | Jalur barat gagal | **63,12** | 62,72 |
| M27 | Satu petak utara gagal | – | 62,85 |
| M15 | Masukan padang selatan gagal | – | 62,77 |
| M13 | Kedua jalur selatan gagal | **64,00** | 62,77 |
| M14 | Kedua petak utara gagal | – | **63,27** |
| M24 | 300 mm dan satu jalur gagal | – | 62,97 |
| M17 | Semua padang sudah berisi 1,5 blok air | **63,31** | **63,11** |
| M19 | Satu dari lima bukaan W17 macet, pintu cadangan turun 2 jam | – | 62,78 |
| M20 | Satu bukaan W17 macet, tanpa pintu cadangan | – | **64,00** |
| M21 | Katup W17 macet penuh, pintu cadangan turun 2 jam | – | **63,55** (dikoreksi) |
| M18 | Katup W17 macet penuh, tanpa cadangan (100 mm) | **64,00** | **64,00** |

- Kegagalan dari M10 sampai M27 dan M19–M21 dihitung dengan hujan 200 mm dan sungai Y 64, kecuali ditulis lain. M16 memakai pintu tertutup dan sungai Y 62.
- **Koreksi M21:** versi pertama menulis 64,00, karena model tidak menerapkan pintu cadangan bila seluruh katup macet. Sesudah diperbaiki, hasilnya 63,55; pemecah independen memberi 63,57. Kasus lain tidak berubah.
- Neraca air menutup di semua 28 simulasi, dengan selisih di bawah satu per seratus juta. Setengah langkah waktu dan grid yang lebih kasar memberi muka moat yang sama.
- Tanpa hujan dan dengan semua keluaran reservoir macet, pelimpah O4 menahan reservoir di Y 64,76, di bawah tanggul Y 66.

### Katup sungai
Menambah tampungan **tidak** menyelesaikan katup yang macet terbuka saat sungai tinggi. Satu bukaan saja sudah membanjiri kota bila tidak ada cadangan.

Setiap mulut sungai karena itu memerlukan **dua katup berurutan di setiap bukaan**, ditambah balok penutup yang bisa dipasang dengan tangan. Dengan dua katup, satu yang macet tidak meloloskan air.

## 4. Kapasitas dan debit

| Ruang banjir sampai Y 63, ribu m³ | Sebelum | Sesudah |
|---|---|---|
| Danau, moat, kanal, kolam, dan irigasi | 2.023 | 2.023 |
| Padang selatan | 4.416 | 2.346 |
| Petak utara | – | 4.172 |
| **Jumlah** | **6.439** | **8.541** |

| Bagian | Debit tertinggi, badai rancangan | 300 mm | 200 mm dalam 6 jam |
|---|---|---|---|
| Masukan utara W26 | 46 m³/detik | 68 | 104 |
| Masukan selatan W23 | 29 | 46 | 69 |
| Jalur timur W22 | 6 | 9 | 20 |
| Jalur barat W25 | 6 | 10 | 22 |

Pada badai rancangan, petak utara terisi sampai Y 62,34 dan padang selatan sampai Y 62,65.

**Pengosongan.** Setelah sungai surut, air di atas Y 62 keluar lewat gravitasi dalam sekitar 1–2 hari. Sisanya, paling banyak 4,3 juta m³ di bawah Y 62, harus meresap: 4 sampai 100 hari, tergantung tanah.

## 5. Galian dan tata ruang

| Pekerjaan, blok | Sebelum | Sesudah |
|---|---|---|
| Padang selatan | 5.888.000 | 3.128.000 |
| Petak utara | 0 | 5.563.200 |
| Jalur timur dan barat | 1.243.081 | 538.461 |
| Masukan padang | 84.840 | 70.329 |
| **Jumlah** | **7.215.921** | **9.299.990** |

**Pemeriksaan tabrakan** mencakup bangunan dan blueprint yang sudah punya letak, semua jalan dan kanal kanonis, tembok kota, serta kanal Sistem C lainnya:

- Tidak ada bangunan, jalan, atau kanal yang tertimpa. Tidak ada bangunan yang digeser.
- Bangunan terdekat dari petak utara adalah Menara Lonceng, 206 blok. Permukiman terdekat dari jalur barat berjarak sekitar 210 blok, dan dari jalur timur 151 blok.
- Jalan terdekat adalah `west_inner_ring`, 5 blok dari sudut jalur barat. Jarak itu sama dengan jalur perawatan minimum.
- Kedua jalur menembus tembok selatan Outer City lewat pintu air, dan sudutnya menyilang garis tembok lama yang sudah diarsipkan.
- Dua koridor selebar sekitar 260 blok disisakan untuk jalan Deshengmen dan Andingmen. Letak kedua gerbang itu masih perkiraan, dengan ketelitian sekitar 110 blok.
- Petak utara memakai 18% Perluasan Utara, dan padang selatan 6% Perluasan Selatan. Keduanya lahan rencana tanpa bangunan yang sudah punya letak.
- Dasar Y 60 berada dalam rentang tanah biasa Y 60–68, dan beda tingginya 4 blok, di bawah batas relief 6.

Data: [DIGGING.csv](DIGGING.csv) dan [CLASH_CHECK.csv](CLASH_CHECK.csv).

## 6. Dampak pada permukiman

![Peta risiko](RESERVE-RISK-MAP.svg)

- Pada badai rancangan, Forbidden City, Imperial City, Inner City, dan Outer City tetap di bawah 2 cm genangan. Permukiman dan pasar ada di dalamnya.
- Ladang yang basah pada badai rancangan turun dari sekitar sepertiga menjadi **14%** luas Perluasan, karena kanal irigasi utara sekarang punya limpasan.
- Pada hujan yang lebih berat, 6–7% Forbidden City dan Outer City basah, paling dalam sekitar 5 cm.
- **Bila katup sungai jebol, hampir seluruh kota tergenang tipis.**

## 7. Jembatan dan dinding
- Kelima jembatan tetap tidak punya ruang 5 blok di bawah lantainya. Ruang di jembatan Tian'anmen saat badai rancangan naik dari 0,08 menjadi 0,32.
- **Kedua dinding penahan Jingshan belum boleh dinyatakan aman.** Muka moat yang lebih rendah membantu drainasenya, tetapi persoalan fondasi, penurunan bukit, dan tanahnya terpisah dari pekerjaan ini. ADR-008 tidak diubah.

## 8. Validator proyek
`scripts/validate_pack.py` di folder kerja mencatat 465 pemeriksaan lulus, tetapi berstatus gagal. **Ini bukan akibat pekerjaan hidrologi:**

- Satu-satunya penyebabnya empat file kosong: `mod-java/build/prod/{probe,host,guest,clean}/downloads/log.json`. Validator membaca semua file JSON, dan file kosong bukan JSON yang sah.
- Keempatnya dibuat 23 Desember 2026 pukul 05.16–05.34 oleh build mod, berjam-jam sebelum studi hidrologi dimulai.
- Folder `build/` diabaikan Git, jadi file itu tidak pernah masuk ke repository.
- Bila keempat file itu dilewati, validator yang sama lulus dengan 466 pemeriksaan.

File log itu tidak dihapus, karena bukan bagian dari pekerjaan ini.

## 9. Yang masih terbuka

| # | Persoalan | Akibat bila dibiarkan |
|---|---|---|
| 1 | Katup ganda di setiap mulut sungai belum digambar | Satu katup macet bisa membanjiri kota |
| 2 | Hujan sangat deras, 200 mm dalam 6 jam | Moat 63,19 |
| 3 | Kedua petak utara gagal bersamaan | Moat 63,27; kedua masukannya harus benar-benar terpisah |
| 4 | Lama pengosongan padang | Badai berturutan mencapai 63,11, atau 63,34 bila padang masih berisi sampai Y 62 |
| 5 | Tanah alami di bawah Y 64 | Genangan setempat bisa jauh lebih dalam |
| 6 | Jaringan got jalan | Angka genangan kota bisa terlalu optimistis |
| 7 | Letak Deshengmen dan Andingmen | Koridor jalan mungkin harus digeser |
| 8 | Arah dan sambungan Sungai Timur | Perlu persetujuan perubahan data kanonis |
| 9 | Validator hanya menerima Y 62 | Shichahai dan reservoir ditolak saat didaftarkan |
| 10 | Arti ruang bebas jembatan 5 blok | Lima jembatan belum bisa diputuskan |
| 11 | Fondasi Jingshan dan drainase bawah tanah | Milik ADR-008 dan ADR-004 |
| 12 | Perilaku air di Minecraft | Belum diuji |
