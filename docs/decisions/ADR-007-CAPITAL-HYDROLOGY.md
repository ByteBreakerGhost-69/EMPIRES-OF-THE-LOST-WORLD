# ADR-007 — Sistem air ibu kota Qing

- Status: **Proposed**, menunggu persetujuan pemilik proyek
- Kesiapan: **REQUIRES REVISION** menurut [audit akhir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md). Tiga dari tujuh BLOCKER sudah dimitigasi dalam usulan revisi; empat masih terbuka. Debit Sungai Timur sudah ditetapkan pemilik
- Riwayat, 23 Desember 2026: draf satu muka air Y 62 tidak disetujui; Sistem C dan D dibandingkan; **pemilik memilih Sistem C bertingkat sebagai dasar pengembangan**; pemilik lalu meminta cadangan banjir diperbesar; audit akhir menemukan tujuh BLOCKER; 24 Desember, pemilik meminta tiga kelompok perbaikan dimasukkan ke draf, lalu **menetapkan debit Sungai Timur: normal 15 dan puncak 250 m³/detik**, dan mencadangkan 121,0 km² di dunia Java sebagai kawasan kandidat, ditambah 53,8 km² untuk penerima air di selatan. Tidak satu pun arahan itu mengesahkan ADR ini
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 07, 08, 19, 31; ADR-001, 002, 005, 012, 015; ADR-004 (belum ditulis); ADR-008 (Proposed)

## Konteks
Data kanonis menetapkan tanah Y 64, muka air acuan Y 62, Sungai Timur Y 62 dengan dasar Y 56, dan lingkar kanal Taman Timur Y 62. Arah, hulu, dan hilir sungai tidak tercatat.

Sistem aslinya bertingkat: Shichahai, Beihai, dan moat dipisah pintu air (sumber sekunder). Elevasi mutlaknya tidak ditemukan.

## Pilihan yang dipertimbangkan

| | A. Satu muka air Y 62 | B. Dua tingkat, 63 dan 62 | **C. Bertingkat dengan ambang (dasar rancangan)** | D. Tingkat penuh, sungai Y 61 (pembanding) |
|---|---|---|---|---|
| Moat di atas sungai | 0,00 | 0,00 | **0,30** | 0,90 |
| Debit sungai yang mulai menahan buangan utama | 1 m³/detik | 1 m³/detik | **76 m³/detik** | 175 m³/detik |
| Batas Y 63 terjaga pada 21 skenario yang sama, tanpa pengaman tambahan | – | – | **8** | 13 |
| Mengubah catatan kanonis yang ada | Tidak | Tidak | **Tidak** | Ya, sungai dan Taman Timur |
| Syarat di luar peta | Tidak ada | Tidak ada | **Tidak ada** | Air di hilir harus Y 61 |

**Sistem D** tetap terdokumentasi sebagai pembanding: [laporan C dan D](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_VS_D/C-VS-D-COMPARATIVE-REPORT.md).

## Keputusan yang diusulkan

### 1. Muka air normal tidak seragam

| Badan air | Muka air normal | Dasar | Mengalir ke |
|---|---|---|---|
| Reservoir Barat Laut, di balik tanggul Y 66 | 64,00 | 57 | Shichahai, moat kota, irigasi |
| Shichahai | 63,00 | 58 | Danau kekaisaran, Yuhe |
| Danau kekaisaran | 62,50 | 57 | Moat barat, Air Emas Luar |
| Moat istana, barat | 62,30 | 57 | Air Emas Dalam, moat timur, Air Emas Luar |
| Air Emas Dalam dan moat istana, timur | 62,21 | 58 dan 57 | Air Emas Luar |
| Yuhe dan Taman Timur | 62,20 | 57 | Kanal buangan utama |
| Air Emas Luar, moat kota, kanal buangan, irigasi | 62,11 | 57; kanal buangan 56 | Sungai Timur |
| Kolam pengendap selatan | 62,09 | 56 | Sungai Timur |
| Sungai Timur, kanonis | 62,00 | 56 | Tepi selatan peta |

Setiap penurunan diatur ambang dan pintu. Di Minecraft, muka air 62,00–62,50 tampil sebagai lapisan Y 62 yang sama.

![Tingkat muka air dan aliran](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_FLOOD_RELIEF/SYSTEM-C-FLOW-DIAGRAM.svg)

### 2. Pengaman banjir: Sistem C revisi 1
Draf ini memakai [revisi 1](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_REVISION_1/REVISION-REPORT.md), atas keputusan pemilik 24 Desember 2026 untuk memasukkannya ke draf. **Itu bukan pengesahan.**

- **Dua petak padang kering di utara**, 1.120 × 610 dan 1.160 × 610 blok, langsung di samping moat kota.
- **Satu padang kering di selatan**, 1.150 × 680 blok. Ketiganya berdasar Y 60 dan kosong kecuali saat badai besar.
- **Dua jalur limpasan darurat** ke selatan, W22 di X 4513 dan W25 di X 480, selebar 21, ambang Y 62,2.
- **X2, sambungan terbuka** antara kanal buangan dan moat kota di (4508, 4503): dua lengan selebar 21, tanpa pintu. Alur balok penutupnya kosong saat normal dan saat badai.
- **W24**, padang selatan ke Sungai Timur lewat selatan kolam B1; **W27**, petak timur ke Sungai Timur; dan **W28**, petak barat ke petak timur, dengan jembatan rata tanah untuk jalan Andingmen. Ambang keluarnya Y 62,02.
- **Tidak ada pelimpah ke sungai.** Pintu sorong W17 dan W21 terbuka sebagai keadaan biasa; katup satu arahnya bekerja sendiri.
- **Pelimpah reservoir** ke kanal irigasi utara, ambang Y 64,5.
- **Dua katup berurutan** di setiap bukaan mulut sungai, ditambah balok penutup.

![Peta revisi 1](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_REVISION_1/REVISION-MAP.svg)

**Digantikan dalam draf, riwayatnya disimpan**

| Bagian lama | Mengapa diganti |
|---|---|
| Pintu X2 selebar 21, dibuka orang saat badai | Titik gagal tunggal: moat 63,50 bila tidak terbuka |
| Pelimpah O1, O2, O3, ambang Y 62,45 dengan 223 blok klep satu arah | Moat 63,38 bila satu klep macet. Bukan pelimpah pasif |
| W24 dan W27 tanpa jalur; petak barat tanpa keluaran | Garis lurus W24 menabrak kolam B1 |

Hasil lama: [cadangan banjir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md) dan [audit akhir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md).

### 3. Sungai Timur mengalir dari utara ke selatan
Sambungan yang diusulkan: hulu dari (26300, −4500) ke (26300, −5000), dan hilir dari (26300, 4500) ke (26300, 5000), dalam koordinat dunia. Elevasi tidak berubah.

### 4. Batas banjir dan ambang bangunan
- Badai rancangan: hujan 200 mm dalam 24 jam, dengan semua pintu sungai tertutup atau sungai di Y 64. Batasnya Y 63 di danau kekaisaran dan moat istana.
- Lantai dan ambang pintu masuk bangunan rendah serta ruang bawah tanah paling rendah Y 65.

### 5. Debit Sungai Timur
Ditetapkan pemilik pada 24 Desember 2026 untuk draf ini:

| Parameter | Nilai |
|---|---|
| Debit normal | **15 m³/detik** |
| Debit puncak badai rancangan | **250 m³/detik**, sebagai puncak gelombang, bukan debit tetap |
| Uji sensitivitas | Puncak 150 dan 75; kapasitas palung 231, 306, dan 365 |
| Uji ekstrem Sungai Y 64 | **Tetap wajib** |
| Banjir terbesar yang terukur di Tongzhou, 27 Juli 1939 | 2.200 m³/detik, sebagai acuan ekstrem |

- **Palung kanonis tidak menampung 2.200.** Yang masuk peta dibatasi 250; sisanya dianggap dialihkan di hulu, di luar peta (bagian 6).
- Nilai 15 dan 250 adalah keputusan proyek, bukan fakta sejarah. Bentuk gelombangnya asumsi.
- Lebar, dasar, muka air normal, dan koordinat sungai kanonis tidak berubah.

![Gelombang banjir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/EAST_RIVER_FLOOD/HYDROGRAPH.svg)

### 6. Pengalihan banjir ekstrem: rekomendasi rancangan, belum disahkan
Untuk banjir di atas 250 m³/detik, [studi pengalihan](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md) membandingkan empat alternatif dalam satu neraca air. Yang direkomendasikan adalah **alternatif D, bertingkat**: bendung tanpa pintu di utara peta kota, retensi hulu 61,6 km², lalu dataran banjir timur dan telaga 48,2 km².

- Semuanya di luar peta kota tetapi di dalam batas dunia Java. **Di dunia Bedrock wilayah itu tidak ada**, jadi pengalihan hanya syarat batas.
- Letak, ukuran, dan ketinggian tanahnya asumsi rancangan, bukan hasil survei dan bukan fakta sejarah.
- Penerima air sesudah tepi selatan dunia Java tidak ada dalam data proyek. Pemilik memutuskan merancangnya; [proposal penerima hilir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SOUTHERN_RECEIVER/SOUTHERN-RECEIVER-PROPOSAL.md) menyarankan kanal, telaga, dan dataran seluas 53,8 km² di dalam batas Java.
- Lahan itu dicadangkan pemilik sebagai `PROVISIONAL SOUTHERN FLOOD RECEIVER RESERVATION`. Lahan ambang masuknya, 3,33 km², dicadangkan sebagai `PROVISIONAL SOUTHERN RECEIVER INLET RESERVATION`. Jumlah ketiga reservasi tepat 178,075 km², dibulatkan 178,1. Rancangannya tetap proposal.
- Aliran normal melewati tepi selatan lewat `CONTROLLED EXTERNAL OUTFLOW BOUNDARY`: dibatasi, dicatat sebagai volume yang diserahkan, dan tidak dianggap hilang. Tiga debit normal dibedakan: **15 m³/detik masuk dari Sungai Timur, 2 m³/detik ditambahkan drainase kota, dan 17 m³/detik tiba dan boleh keluar di batas selatan.** Pemilik menaikkan batas dari 15 menjadi 17.
- Angka 17 tidak dipaksakan. Bila hilir eksternal melebihi sekitar Y 62,05, aliran keluar berkurang; pada Y 62,5 berhenti dan air masuk ke penerima.
- Pembukaan darurat di atas 17 m³/detik diterima pemilik sebagai **mekanisme yang diusulkan**, bukan izin operasi. Statusnya tetap BLOCKER: sungai di kota tetap meluap, dan tujuan pembuangannya belum terbukti. Keputusan syarat batas Bedrock ditunda.
- Pemilik mencadangkan 110 km² itu, ditambah 11,2 km² koridor dan jalur limpasan (jumlah bersih 120,995, dibulatkan 121,0 km²), sebagai `PROVISIONAL FLOOD MANAGEMENT RESERVATION`, hanya di dunia Java, lewat [proposal terpisah](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/FLOOD_RESERVATION_PROPOSAL/FLOOD-RESERVATION-PROPOSAL.md). Reservasi itu tidak mengesahkan alternatif D.
- Patokan survei yang diterima pemilik: tanah tampungan paling banyak 1 blok di atas andaian. Surveinya belum dilakukan.

![Peta pengalihan](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/EXTREME_FLOOD_DIVERSION/DIVERSION-MAP.svg)

### Yang tidak diputuskan di sini
Bentuk akhir danau, lebar akhir moat, bentuk moat di Wumen, letak sumur dan got jalan, gambar rinci katup ganda, arti aturan ruang bebas jembatan, kedalaman kompleks bawah tanah (ADR-004), dan dinding Jingshan (ADR-008). Keputusan ini bukan izin membangun.

## Alasan dan bukti

| Skenario | Moat, tanpa pengaman | Pengaman pertama | Cadangan diperbesar | **Revisi 1** |
|---|---|---|---|---|
| 200 mm, semua pintu sungai tertutup | 64,01 | 62,71 | 62,62 | 62,69 |
| **200 mm, sungai Y 64 (badai rancangan)** | **63,96** | **62,93** | **62,69** | **62,69** |
| Terburuk yang masuk akal | 63,80 | 62,91 | 62,68 | 62,68 |
| 300 mm, sungai Y 64 | – | 63,41 | 62,92 | 62,92 |
| 200 mm, sungai Y 64, satu jalur darurat gagal | – | 63,13 | 62,72 | 62,71 |
| 200 mm, sungai Y 64, pintu X2 tidak terbuka | – | – | **63,50** | Tidak ada pintunya; 62,71 bila tersumbat tiga perempat |
| 200 mm, sungai Y 64, satu klep pelimpah macet | – | – | **63,38** | Tidak ada klepnya |
| 200 mm dalam 6 jam, sungai Y 64 | – | 63,40 | **63,19** | **63,18** |
| Badai kedua 200 mm, padang masih berisi sampai Y 62 | – | – | **63,34** | **63,34** |
| Badai kedua, semua pintu sungai tertutup, sungai Y 62 | – | – | 62,77 | **63,32** |
| 200 mm, sungai Y 64, kedua petak utara gagal | – | – | **63,27** | **63,27** |
| 200 mm, sungai Y 64, moat kota timur laut tersumbat penuh | – | – | **63,13** | **63,13** |
| 200 mm, sungai Y 64, satu bukaan katup macet tanpa cadangan | – | – | **64,00** | **64,00** |

- **Harga revisi 1:** tanpa O1–O3, badai kedua dengan **semua** pintu sungai tertutup melewati batas. Satu dari lima bukaan W21 yang masih bekerja sudah cukup untuk menahannya di 62,30.
- **Aliran balik lewat X2** hampir nol pada badai rancangan. Bila katup W21 macet saat sungai tinggi, air sungai masuk ke arah istana sampai 80 m³/detik. Pengendalinya katup ganda di W21, bukan X2.
- **Cadangan pada badai rancangan naik dari 0,07 menjadi 0,31 blok**, dengan galian 9,3 juta blok, dari 7,2 juta.
- Dua belas rancangan dibandingkan. Memperbesar padang selatan saja tidak menambah cadangan; petak di utara yang paling efisien.
- Arah aliran normal sesuai rancangan, dan neraca air menutup di semua simulasi.
- **Ini hitungan dengan asumsi, bukan bukti bahwa kota bebas banjir.**
- Hasil dengan pintu terbuka yang menahan sungai di Y 62 terlalu optimistis. Tabel berikut memakai gelombang banjir yang ditetapkan.

| Gelombang sungai, revisi 1 | 24 jam | Badai kedua | 6 jam, puncak sungai 6 jam sesudahnya | 6 jam, puncak bersamaan |
|---|---|---|---|---|
| **Puncak 250, kapasitas 306** | **62,55** | **62,66** | **62,64** | **63,11** |
| Kapasitas 231 | 62,59 | 62,75 | 62,74 | **63,17** |
| Kapasitas 365 | 62,52 | 62,59 | 62,57 | 63,00 |
| Puncak 150 | 62,41 | 62,42 | 62,63 | 62,90 |
| Puncak 75 | 62,30 | 62,30 | 62,63 | 62,74 |

- Dengan debit tetap 250, hasilnya 62,66 (24 jam), 62,90 (badai kedua), dan **63,11** (6 jam). Angka itu tetap tercatat.
- **Kapasitas nominal 306 tidak meluap.** Pada kapasitas 231, sungai meluap 4 sampai 6 jam di ujung utara, ke ladang di barat dan ke luar peta di timur. Tidak ada bangunan bernama yang terkena.
- **Bila pengalihan 2.200 di luar peta gagal, 130,5 juta m³ harus pergi lewat tepi timur.** Bila lahan di timur tidak bisa menampungnya, seluruh kota terendam.
- **Studi pengalihan, alternatif D, banjir 2.200:** moat 62,64 dan sungai 63,22 bila pengalihan bekerja, juga pada kapasitas 50% (62,64 dan 63,42). Delapan dari sepuluh skenario wajib terpenuhi.
- **Dengan penerima hilir dan batas keluar 17 m³/detik, delapan skenario itu tetap terpenuhi.** Kegagalan hulu total menaikkan moat ke 63,03 (63,04 dengan batas 15). Tanpa penerima, dan bila tepi selatan hanya dilewati aliran normal, kegagalan hulu menaikkan moat ke 64,40.
- **Dua tidak teratasi.** Bila pengalihan hulu gagal total, sungai naik ke 65,22 dan 156,8 juta m³ melewati tepi timur dalam 168 jam. Bila jalur timur ikut gagal, moat naik ke 64,61 dan seluruh kota terendam.
- Rincian: [laporan debit dan luapan](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md).
- Rincian: [laporan cadangan banjir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md), [rancangan Sistem C](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_FLOOD_RELIEF/SYSTEM-C-DESIGN-REPORT.md), dan [asumsinya](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_RESERVE/README.md).

![Muka air tertinggi](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_RESERVE/RESERVE-PEAKS.svg)

## BLOCKER

| # | BLOCKER | Status | Bukti dan syarat |
|---|---|---|---|
| 1 | Pintu X2 | `MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW` | 63,50 menjadi 62,69. Lengan utara harus tetap bersih, dan W21 memerlukan katup ganda |
| 2 | Klep O1–O3 | `MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW` | Ketiganya dihapus. Paling sedikit satu mulut sungai harus bisa dibuka pada badai kedua |
| 3 | W24, W27, dan petak utara barat | `MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW` | Air terbukti sampai ke sungai dalam hitungan. W27 berhenti bila debit sungai di atas 99 m³/detik |
| 4 | 200 mm dalam 6 jam | **BLOCKER** | 63,18 pada uji Y 64, dan 63,11 bila puncak sungai 250 datang bersamaan. Hanya 62,64 bila puncaknya datang 6 jam sesudah puncak hujan; selang itu asumsi |
| 5 | Badai kedua saat padang masih berisi | **BLOCKER** | 63,34 pada uji Y 64. Pada gelombang 250: 62,66 untuk hujan 24 jam, tetapi 63,13 untuk hujan 6 jam |
| 6 | Katup sungai dan redundansinya | **BLOCKER** | 64,00 tanpa cadangan pada uji Y 64; 62,63 pada gelombang 250. Dua katup berurutan di setiap mulut belum digambar |
| 7 | Kapasitas dan debit Sungai Timur | **BLOCKER** | Debit sudah ditetapkan. Masih terbuka: kapasitas palung yang tidak pasti (231 sampai 365), muka air di hilir peta, serta pengalihan ekstrem. Alternatif D sudah direkomendasikan, tetapi tanahnya belum disurvei, penerima di hilir baru dicadangkan dan berupa proposal, sistem hilir eksternal tidak ada datanya, dan kegagalan hulu total belum teratasi |

**ADR-007 belum selesai.** Mitigasi 1 bergantung pada blocker 6. Syarat mitigasi 3, debit di bawah 99 m³/detik, terpenuhi pada debit normal 15; selama gelombang banjir, W27 menunggu sungai surut. Durasi hujan dan jarak antarbadai tetap keputusan pemilik.

Rincian: [laporan revisi 1](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_REVISION_1/REVISION-REPORT.md) dan [laporan kesiapan](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md).

## Akibat
- Pengaman banjir memerlukan galian sekitar 9,3 juta blok, ditambah 368.334 blok untuk W24, W27, dan W28 (audit semula menghitung 391.734), dan memakai 18% Perluasan Utara serta 6% Perluasan Selatan. Tidak ada bangunan atau jalan kanonis yang tertimpa.
- Dua koridor di utara disisakan untuk jalan Deshengmen dan Andingmen, yang letaknya masih perkiraan. W28 memotong koridor Andingmen, jadi jembatannya harus dibangun bersama W28.
- Air banjir di bawah Y 62,02, sampai 4,39 juta m³, tidak bisa keluar lewat gravitasi dan harus meresap. Sesudah badai rancangan dengan puncak 250, isinya 2,3 juta m³ dan seluruhnya di bawah ambang itu.
- Banjir sungai di atas 250 m³/detik memerlukan pengalihan di luar peta. Alternatif D memakai 110 km², atau 44% tanah Java di luar peta kota. Rencana 24–36 permukiman Java tetap utuh; penempatan finalnya ditunda di kawasan yang berpotensi berbenturan. Jalan ke utara belum ditetapkan.
- Validator proyek hanya menerima muka air Y 62. Shichahai dan reservoir memerlukan perluasan aturan itu.
- Lima jembatan tetap tidak punya ruang 5 blok di bawah lantainya; jembatan Andingmen menjadi yang keenam.
- Kompleks bawah tanah tetap memerlukan pengangkatan air.
- Syarat ADR-008 tentang moat paling tinggi Y 63 terpenuhi dalam hitungan pada badai rancangan dan pada kegagalan satu jalur, tetapi tidak pada hujan 200 mm dalam 6 jam, badai kedua, sambungan X2 atau moat kota timur laut yang tersumbat penuh, katup sungai yang jebol, atau kedua petak utara yang gagal. **Kedua dinding Jingshan belum boleh dinyatakan aman.**
- Semua pengaman banjir adalah `EXPANDED_CANON`, bukan rekonstruksi.

## Migrasi dan rollback
- Tidak ada data kanonis yang diubah sekarang.
- Bila disahkan, disiapkan diff terpisah untuk arah dan sambungan sungai, jaringan baru, dan aturan validator.
- Rollback: status `Superseded`. Semua draf dan hasil simulasi sebelumnya tetap disimpan.

## Kriteria penerimaan
- Setiap kolam dan saluran punya masukan, keluaran, elevasi, jalur perawatan, dan fungsi.
- Muka air hilir tidak pernah lebih tinggi daripada hulu pada keadaan normal.
- Jalur darurat dan masukan kedua petak utara tetap terpisah satu sama lain (W28 hanya menghubungkan kedua petak untuk pengosongan), dan setiap bukaan mulut sungai punya dua katup.
- Cadangan pada badai rancangan paling sedikit 0,25 blok.
- Tidak ada satu pintu, klep, atau saluran yang kegagalannya sendiri membawa danau atau moat istana melewati Y 63.
- Setiap padang punya jalur keluar yang terpetakan sampai sungai, dan pengosongannya terbukti pada debit sungai yang ditetapkan.
- Kriteria kegagalan tunggal di atas **belum terpenuhi** untuk moat kota timur laut dan katup sungai.
- Muka Sungai Timur dihitung dari gelombang banjir yang ditetapkan, bukan dianggap tetap. Uji Sungai Y 64 tetap dijalankan.
- Pengalihan banjir di atas 250 m³/detik punya jalur, atau dinyatakan sebagai batas simulasi yang disetujui pemilik.
- Padang tahan banjir kosong sebelum musim hujan, dan lama pengosongannya sudah diuji.
- Arti "muka air Y" dan "ruang bebas jembatan" sudah ditetapkan.
- Air, ambang, pintu, dan padang sudah diuji di dunia uji Java dan Bedrock.

## Sumber
Lihat [rencana induk hidrologi](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/CAPITAL-HYDROLOGY-MASTERPLAN.md). Semuanya sekunder.
