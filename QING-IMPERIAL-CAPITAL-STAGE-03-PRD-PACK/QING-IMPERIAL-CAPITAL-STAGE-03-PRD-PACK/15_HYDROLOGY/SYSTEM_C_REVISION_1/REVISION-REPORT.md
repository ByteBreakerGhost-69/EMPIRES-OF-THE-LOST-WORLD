# Sistem C revisi 1: X2, O1–O3, dan saluran pengosongan

Tanggal: 24 Desember 2026. Dasar: keputusan pemilik untuk memasukkan ketiga kelompok perbaikan ke **draf** ADR-007. Itu bukan persetujuan final. ADR-007 tetap **Proposed** dan **REQUIRES REVISION**.

![Peta revisi](REVISION-MAP.svg)

| Blocker | Status | Bukti utama | Yang masih terikat |
|---|---|---|---|
| 1. Pintu X2 | `MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW` | 63,50 menjadi 62,69; 62,71 bila tersumbat tiga perempat | Lengan utara harus tetap bersih; W21 memerlukan katup ganda |
| 2. Klep O1–O3 | `MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW` | 63,38 akibat klep macet tidak mungkin lagi | Paling sedikit satu mulut sungai bisa dibuka pada badai kedua |
| 3. W24, W27, W28 | `MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW` | Seluruh volume tercatat sampai ke sungai | W27 hanya bekerja bila debit sungai di bawah 99 m³/detik |

> **Sesudah laporan ini**, pemilik menetapkan debit normal 15 dan puncak 250 m³/detik. Syarat W27 terpenuhi pada debit normal. Hasilnya: [debit dan luapan Sungai Timur](../EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md).

**Empat BLOCKER lain tetap terbuka:** hujan 200 mm dalam 6 jam (63,18), badai kedua (63,34), katup sungai (64,00 tanpa cadangan), serta kapasitas dan debit Sungai Timur.

![Sebelum dan sesudah](BEFORE-AFTER.svg)

## Koreksi terhadap laporan audit
1. **Menghapus O1–O3 ada harganya.** Audit menulis bahwa batas tetap terjaga. Itu hanya benar untuk badai pertama. Pada badai kedua dengan semua pintu tertutup dan sungai Y 62, moat naik dari 62,77 ke **63,32**.
2. **Kapasitas W24 dan W27 lebih kecil** daripada 123 dan 240 m³/detik yang ditulis audit. Angka itu milik salurannya. Ambang di hulunya hanya meloloskan **17,9** dan **6,5**.
3. **W28 dinaikkan dan dipersempit.** Dengan dasar Y 58, air 2 blok akan tertinggal di dalamnya. Dasarnya sekarang Y 60, sama dengan dasar padang, dan lebarnya 9.

## 1. X2: sambungan terbuka tanpa pintu

| | Rancangan lama | Usulan revisi |
|---|---|---|
| Bentuk | Satu pintu selebar 21, dibuka orang sebelum badai | Dua lengan terbuka, utara dan selatan, masing-masing 21 |
| Status | **Digantikan dalam draf; riwayatnya disimpan** | Usulan |
| Badai rancangan, semua bekerja | 62,69 | 62,69 |
| Pintu tidak terbuka | **63,50**, 31 jam | Tidak ada pintunya |
| Tersumbat tiga perempat | 62,71 | 62,71 |

Letaknya di persilangan kanal buangan dengan moat kota timur, (4508, 4503). Keduanya memang sudah bertemu di titik itu, jadi tidak ada galian baru.

**Aliran normal.** Tidak ada ruas lain yang berbalik. X2 mengalirkan 25 liter per detik dari moat kota ke kanal buangan, sehingga W17 mendapat 825 liter per detik (dari 800) dan W21 451 (dari 476). Muka air berubah paling banyak 2 milimeter.

### Aliran balik
**Risikonya nyata, dan bukan dari badainya sendiri.**

| Keadaan, sungai Y 64 | Ke arah istana lewat X2 | Moat |
|---|---|---|
| Badai rancangan | 0 | 62,69 |
| 200 mm dalam 6 jam | 0,3 m³/detik, 18 menit | 63,18 |
| Satu bukaan W21 macet, pintu cadangan 2 jam | **80 m³/detik, 2 jam** | 62,77 |
| Tanpa hujan, W21 macet, pintu cadangan 2 jam | **80 m³/detik, 2 jam** | 62,76 |
| **Satu bukaan W21 macet, tanpa cadangan** | **80 m³/detik**, 1,0 juta m³ | **64,00** |
| **Tanpa hujan, W21 macet, tanpa cadangan** | **80 m³/detik**, 2,2 juta m³ | **64,00** |
| Yang sama, tetapi X2 ditutup balok | 0 | **64,00**, 22 jam lebih lambat |

- Tanpa pintu, air sungai yang lolos lewat **W21** langsung mencapai Yuhe, danau, dan moat istana. Rancangan lama punya kelemahan yang sama saat pintunya terbuka, yaitu di setiap badai.
- **Pengendalinya katup sungai, bukan X2.** Dengan pintu cadangan W21 yang turun dalam 2 jam, moat tetap di bawah 63. Menutup X2 hanya mengulur waktu, karena air sungai juga masuk lewat jalan lain.
- Karena itu mitigasi ini **bergantung pada blocker katup sungai** dan tidak boleh disahkan tanpanya.

### Pengamanan dan inspeksi
- **Alur balok penutup** di kedua lengan, dengan balok disimpan di tepi. Kosong saat normal **dan saat badai**. Hanya dipakai bila katup W21 atau W17 diketahui gagal dan tidak ada hujan: bila kedua lengan ditutup saat hujan, moat mencapai **63,50**.
- **Lengan utara paling penting.** Bila tertutup penuh, kedua petak utara terputus dan moat mencapai **63,13**. Bila lengan selatan tertutup penuh, moat 62,77.
- Jeruji di hulu kedua lengan, jalur rawat 5 blok di keempat sudut, pengukur muka air di kedua sisi, dan pemeriksaan sebelum musim hujan serta sesudah setiap badai.

## 2. O1, O2, O3: digantikan

| | Rancangan lama | Usulan revisi |
|---|---|---|
| Bentuk | Tiga ambang Y 62,45, 223 blok, dengan klep satu arah | Tidak ada |
| Status | **Digantikan dalam draf; riwayatnya disimpan** | Usulan |
| Satu klep selebar 10 macet, sungai Y 64 | **63,38** | Tidak mungkin terjadi |
| Aliran normal | Tidak mengalir | Tidak berubah |

| Badai | Dengan O1–O3 | Tanpa O1–O3 |
|---|---|---|
| Pertama: 200 mm, sungai Y 64 | 62,69 | 62,69 |
| Pertama: 200 mm, pintu tertutup, sungai Y 62 | 62,62 | 62,69 |
| Pertama: 300 mm, pintu tertutup, sungai Y 62 | 62,73 | 62,91 |
| Kedua: 200 mm, sungai Y 64 | **63,34** | **63,34** |
| **Kedua: 200 mm, pintu tertutup, sungai Y 62** | 62,77 | **63,32** |
| Kedua: 100 mm, pintu tertutup, sungai Y 62 | – | 62,76 |

- **Yang hilang** hanya berarti bila kelima mulut sungai macet tertutup bersamaan pada badai kedua. Bila satu dari lima bukaan W21 saja masih bekerja, moat **62,30**.
- **Syarat:** pintu sorong di W17 dan W21 terbuka sebagai keadaan biasa, dan katup satu arahnya yang bekerja sendiri.
- **Mempertahankan O2 saja tidak disarankan.** Badai kedua turun ke 62,94, tetapi satu klepnya yang macet kembali menghasilkan **63,38**.
- **Aliran balik:** tiga tempat masuknya air sungai hilang. Yang tersisa mulut sungai W17, W21, D05, I1b, I03, dan kedua saluran pengosongan.

## 3. W24, W27, W28: saluran pengosongan

![Rincian](REVISION-DETAILS.svg)

| | W24 | W27 | W28 |
|---|---|---|---|
| Dari – ke | Padang selatan – Sungai Timur | Petak timur – Sungai Timur | Petak barat – petak timur |
| Koordinat lokal | (2380, 8100) – (2380, 8310) – (4707, 8310) | (4440, 1000) – (4752, 1000) | (3060, 1000) – (3320, 1000) |
| Koordinat dunia | (23880, 3100) – (23880, 3310) – (26207, 3310) | (25940, −4000) – (26252, −4000) | (24560, −4000) – (24820, −4000) |
| Panjang × lebar | 2.537 × 21 | 312 × 21 | 260 × 9 |
| Dasar, kedalaman | Y 58, 6 blok, datar | Y 58, 6 blok, datar | Y 60, 4 blok, datar |
| Ambang | Y 62,02 | Y 62,02 | Tanpa ambang |
| Debit terbesar | **17,9 m³/detik** | **6,5 m³/detik** | 3,1 m³/detik |
| Turun muka air sepanjang saluran | 17 mm, 7 mm per 1.000 blok | Di bawah 1 mm | Mengikuti selisih kedua petak |
| Benturan | Tidak ada; B1 berjarak 29,5 | Tidak ada; kanal irigasi 285 | Hanya jalan Andingmen; lihat bagian 4 |
| Galian | 319.662 | 39.312 | 9.360 |

Dasar saluran datar. Yang menggerakkan air adalah muka air padang yang lebih tinggi daripada sungai, bukan kemiringan dasar. Galian ketiganya **368.334 blok**, jadi seluruh pengaman banjir sekitar **9,67 juta**.

### Bukti air sampai ke tujuan
Dihitung dengan rumus terpisah dari model jaringan. Awalnya muka air sesudah badai rancangan, dan sungai sudah kembali ke debitnya sendiri. **Selisih volume yang tidak tercatat: 0 m³.**

| Debit Sungai Timur sendiri | Padang selatan ke Y 62,1 | Petak timur | Petak barat | Keluar lewat W24 / W27 |
|---|---|---|---|---|
| 0–30 m³/detik | 27 jam | 38 jam | 39 jam | 0,49 / 0,44 juta m³ |
| 75 | 27 jam | Berhenti di 62,17 | Berhenti di 62,17 | 0,49 / 0,24 |
| 100 | 28 jam | Berhenti di 62,27 | Berhenti di 62,27 | 0,49 / 0,10 |
| **150** | 34 jam | **Tidak turun** | **Tidak turun** | 0,45 / **0** |
| 0, tanpa W28 | 27 jam | 19 jam | **Tertahan di 62,34** | 0,49 / 0,22 |

- **W24 bekerja pada semua debit yang diuji**, karena berakhir jauh di hilir.
- **W27 berakhir di hulu**, tempat muka sungai paling cepat naik. Di atas sekitar **99 m³/detik**, petak utara hampir tidak turun. Debit sungai belum ditetapkan, jadi mitigasi ini **bergantung pada blocker debit sungai**.
- **Air di bawah Y 62,02 tetap tinggal:** 4,39 juta m³ harus meresap, 4 sampai 100 hari tergantung tanah. Ketiga saluran **tidak** menyelesaikan badai kedua.
- W24 dan W27 masing-masing memerlukan dua katup satu arah berurutan. Satu yang macet tidak meloloskan air. Bila keduanya macet: moat **63,15** lewat W27, dan 62,76 lewat W24 dengan padang selatan setinggi Y 64.

### Pemeliharaan
- Jalur rawat 5 blok di kedua sisi ketiga saluran, tanpa benturan.
- Titik periksa: ambang di hulu, kedua katup di hilir, dan setiap sekitar 500 blok di W24.
- W24 dan W27 selalu berisi air sungai di hilir ambang, jadi lumpurnya harus dikeruk. W28 kering di luar musim banjir.
- W24 memotong lahan Perluasan Selatan sepanjang 2.327 blok. Belum ada jalan kanonis yang melintasinya; penyeberangan jalur rawat perlu dirancang bila lahan itu dibangun.

## 4. Jembatan Andingmen di atas W28

| Pemeriksaan | Jalan utama 41 dan bahu | Jalan sekunder 25 dan bahu |
|---|---|---|
| Lebar lantai dengan pagar | 47 | 31 |
| Letak gerbang yang muat, dari 221 kemungkinan | 216 | 221 |
| Permukaan jembatan | Y 64, rata dengan jalan, tanpa tanjakan | Sama |
| Bentang bersih | 9, tanpa tiang di air | Sama |
| Jalan utara–selatan, lebar penuh | Tersambung | Tersambung |
| NPC selebar 5 blok | Tersambung | Tersambung |
| Kedua jalur rawat W28 | Tersambung, menyeberang jalan sebidang | Sama |

- **Tanpa jembatan, koridor terputus penuh.** W28 memotong seluruh lahan di antara kedua petak, jadi jembatan harus dibangun **bersama** W28.
- **Letak gerbang belum pasti**, X 3190 dengan ketelitian 110. Jembatan bisa bergeser sepanjang W28. Hanya lima letak paling ujung yang tidak muat untuk jalan utama.
- **Air di bawah lantai Y 63:** tersisa 0,66 pada badai rancangan dan 0,08 pada hujan 300 mm. **Pada badai kedua air 0,34 di atas sisi bawah lantai**, jadi jembatan harus tahan terendam sebagian. Jalannya sendiri, Y 64, tetap kering.
- Ruang 5 blok di bawah lantai tidak terpenuhi, sama seperti kelima jembatan lain. Arti aturan itu masih menunggu keputusan pemilik. Di atas lantai, ruangnya terbuka.
- Lebar jalan Andingmen belum ditetapkan. Jalurnya diuji pada petak blok di atas kertas, **bukan di Minecraft**.

## 5. Pemeriksaan hitungan
- 49 simulasi, tiga di antaranya pembanding dengan pelimpah lama yang dihidupkan lagi, dengan kedua petak utara sebagai dua badan air terpisah. Neraca air menutup di semuanya. Setengah langkah waktu dan sel 100 blok memberi muka moat yang sama.
- Pemecah independen memberi hasil dalam 3 cm: 62,70, 63,21, 62,78, 63,54, dan 64,00.
- **Neraca yang menutup bukan bukti keamanan.** Hujan, tanah, dan debit tetap asumsi.

## 6. Risiko yang tersisa

| # | Risiko | Akibat |
|---|---|---|
| 1 | Hujan 200 mm dalam 6 jam | Moat 63,18 — **BLOCKER** |
| 2 | Badai kedua | Moat 63,34 — **BLOCKER** |
| 3 | Katup W17 atau W21 tanpa cadangan | Moat 64,00, dan air sungai masuk lewat X2 — **BLOCKER** |
| 4 | Debit Sungai Timur | W27 berhenti di atas 99 m³/detik; sungai meluap di atas 306 — **BLOCKER** |
| 5 | Moat kota timur laut tersumbat penuh | Moat 63,13; satu-satunya jalan ke petak utara |
| 6 | Kedua petak utara gagal | Moat 63,27 |
| 7 | Kelima mulut sungai tertutup pada badai kedua | Moat 63,32 |
| 8 | Letak dan lebar jalan Andingmen | Jembatan harus disesuaikan |
| 9 | Perilaku air di Minecraft | Belum diuji |

## Data
[Skenario](REVISION_SCENARIOS.csv), [aliran balik](BACKFLOW.csv), [pengosongan](EMPTYING.csv), [rute](ROUTES.csv), [jembatan](ANDINGMEN_BRIDGE.csv), [aliran normal](NORMAL_LINKS.csv), [muka normal](NORMAL_LEVELS.csv), dan [pemecah kedua](SECOND_SOLVER.csv). Rancangan lama dan hasilnya tetap ada di [`SYSTEM_C_RESERVE`](../SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md) dan [`SYSTEM_C_FINAL_REVIEW`](../SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md).
