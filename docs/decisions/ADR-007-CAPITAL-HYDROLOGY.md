# ADR-007 — Sistem air ibu kota Qing

- Status: **Proposed**, menunggu persetujuan pemilik proyek
- Riwayat, 23 Desember 2026: draf satu muka air Y 62 tidak disetujui; Sistem C dan D dibandingkan; **pemilik memilih Sistem C bertingkat sebagai dasar pengembangan**; pemilik lalu meminta cadangan banjir diperbesar. Kedua arahan itu belum mengesahkan ADR ini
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

### 2. Pengaman banjir dengan cadangan yang diperbesar
- **Dua petak padang kering di utara**, 1.120 × 610 dan 1.160 × 610 blok, langsung di samping moat kota.
- **Satu padang kering di selatan**, 1.150 × 680 blok. Ketiganya berdasar Y 60 dan kosong kecuali saat badai besar.
- **Dua jalur limpasan darurat** ke selatan, W22 di X 4513 dan W25 di X 480, selebar 21, ambang Y 62,2.
- **Tiga pelimpah tetap ke sungai** (O1, O2, O3), ambang Y 62,45, tanpa pintu yang harus dibuka.
- **Pelimpah reservoir** ke kanal irigasi utara, ambang Y 64,5.
- **Dua katup berurutan** di setiap bukaan mulut sungai, ditambah balok penutup.

![Peta cadangan banjir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_RESERVE/RESERVE-MAP.svg)

### 3. Sungai Timur mengalir dari utara ke selatan
Sambungan yang diusulkan: hulu dari (26300, −4500) ke (26300, −5000), dan hilir dari (26300, 4500) ke (26300, 5000), dalam koordinat dunia. Elevasi tidak berubah.

### 4. Batas banjir dan ambang bangunan
- Badai rancangan: hujan 200 mm dalam 24 jam, dengan semua pintu sungai tertutup atau sungai di Y 64. Batasnya Y 63 di danau kekaisaran dan moat istana.
- Lantai dan ambang pintu masuk bangunan rendah serta ruang bawah tanah paling rendah Y 65.

### Yang tidak diputuskan di sini
Bentuk akhir danau, lebar akhir moat, bentuk moat di Wumen, letak sumur dan got jalan, gambar rinci katup ganda, arti aturan ruang bebas jembatan, kedalaman kompleks bawah tanah (ADR-004), dan dinding Jingshan (ADR-008). Keputusan ini bukan izin membangun.

## Alasan dan bukti

| Skenario | Moat, tanpa pengaman | Pengaman pertama | Cadangan diperbesar |
|---|---|---|---|
| 200 mm, semua pintu sungai tertutup | 64,01 | 62,71 | 62,62 |
| **200 mm, sungai Y 64 (badai rancangan)** | **63,96** | **62,93** | **62,69** |
| Terburuk yang masuk akal | 63,80 | 62,91 | 62,68 |
| 300 mm, sungai Y 64 | – | 63,41 | 62,92 |
| 200 mm, sungai Y 64, satu jalur darurat gagal | – | 63,13 | 62,72 |
| 200 mm dalam 6 jam, sungai Y 64 | – | 63,40 | **63,19** |
| 200 mm, sungai Y 64, kedua petak utara gagal | – | – | **63,27** |
| 200 mm, sungai Y 64, satu bukaan katup macet tanpa cadangan | – | – | **64,00** |

- **Cadangan pada badai rancangan naik dari 0,07 menjadi 0,31 blok**, dengan galian 9,3 juta blok, dari 7,2 juta.
- Dua belas rancangan dibandingkan. Memperbesar padang selatan saja tidak menambah cadangan; petak di utara yang paling efisien.
- Arah aliran normal sesuai rancangan, dan neraca air menutup di semua simulasi.
- **Ini hitungan dengan asumsi, bukan bukti bahwa kota bebas banjir.**
- Rincian: [laporan cadangan banjir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md), [rancangan Sistem C](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_FLOOD_RELIEF/SYSTEM-C-DESIGN-REPORT.md), dan [asumsinya](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_RESERVE/README.md).

![Muka air tertinggi](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/SYSTEM_C_RESERVE/RESERVE-PEAKS.svg)

## Akibat
- Pengaman banjir memerlukan galian sekitar 9,3 juta blok dan memakai 18% Perluasan Utara serta 6% Perluasan Selatan. Tidak ada bangunan atau jalan kanonis yang tertimpa.
- Dua koridor di utara disisakan untuk jalan Deshengmen dan Andingmen, yang letaknya masih perkiraan.
- Validator proyek hanya menerima muka air Y 62. Shichahai dan reservoir memerlukan perluasan aturan itu.
- Lima jembatan tetap tidak punya ruang 5 blok di bawah lantainya.
- Kompleks bawah tanah tetap memerlukan pengangkatan air.
- Syarat ADR-008 tentang moat paling tinggi Y 63 terpenuhi dalam hitungan pada badai rancangan dan pada kegagalan satu jalur, tetapi tidak bila katup sungai jebol atau kedua petak utara gagal. **Kedua dinding Jingshan belum boleh dinyatakan aman.**
- Semua pengaman banjir adalah `EXPANDED_CANON`, bukan rekonstruksi.

## Migrasi dan rollback
- Tidak ada data kanonis yang diubah sekarang.
- Bila disahkan, disiapkan diff terpisah untuk arah dan sambungan sungai, jaringan baru, dan aturan validator.
- Rollback: status `Superseded`. Semua draf dan hasil simulasi sebelumnya tetap disimpan.

## Kriteria penerimaan
- Setiap kolam dan saluran punya masukan, keluaran, elevasi, jalur perawatan, dan fungsi.
- Muka air hilir tidak pernah lebih tinggi daripada hulu pada keadaan normal.
- Jalur darurat, kedua petak utara, dan masukannya tetap terpisah satu sama lain, dan setiap bukaan mulut sungai punya dua katup.
- Cadangan pada badai rancangan paling sedikit 0,25 blok.
- Padang tahan banjir kosong sebelum musim hujan, dan lama pengosongannya sudah diuji.
- Arti "muka air Y" dan "ruang bebas jembatan" sudah ditetapkan.
- Air, ambang, pintu, dan padang sudah diuji di dunia uji Java dan Bedrock.

## Sumber
Lihat [rencana induk hidrologi](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/15_HYDROLOGY/CAPITAL-HYDROLOGY-MASTERPLAN.md). Semuanya sekunder.
