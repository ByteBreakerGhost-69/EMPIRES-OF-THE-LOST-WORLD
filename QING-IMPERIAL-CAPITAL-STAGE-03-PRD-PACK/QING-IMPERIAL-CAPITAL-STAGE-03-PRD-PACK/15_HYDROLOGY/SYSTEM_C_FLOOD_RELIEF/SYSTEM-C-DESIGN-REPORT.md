# Sistem C: rancangan hidrologi dan pengaman banjir

Status: **PROPOSED**. 23 Desember 2026. Sistem C dipilih pemilik sebagai dasar pengembangan ADR-007. **Pengaman banjir di laporan ini sudah digantikan** oleh [cadangan yang diperbesar](../SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md). Hasilnya disimpan sebagai pembanding. Dua koreksi: jalur barat W25 di sini menabrak jalan kanonis `west_inner_ring`, dan seluruh galiannya 7,2 juta blok, bukan 5,9 juta. Bagian lain, termasuk tingkat muka air normal, tetap berlaku. Pintu X2 dan pelimpah O1–O3 digantikan dalam draf oleh [revisi 1](../SYSTEM_C_REVISION_1/REVISION-REPORT.md). Pelimpah itu bergantung pada klep satu arah dan bukan pelimpah pasif; lihat [audit akhir](../SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md).

Sistem D tetap menjadi [pembanding yang terdokumentasi](../SYSTEM_C_VS_D/C-VS-D-COMPARATIVE-REPORT.md).

**Simulasi ini tidak membuktikan bahwa kota bebas banjir atau bahwa dinding Jingshan aman.** Hujan, limpasan, tanah, dan debit semuanya asumsi.

## Ringkasan

| # | Persoalan | Hasil |
|---|---|---|
| 1 | Hujan 200 mm, semua pintu tertutup | Turun dari Y 64,01 ke **Y 62,71** dalam hitungan |
| 2 | Jalur limpasan darurat | Dua jalur, 124 dan 140 blok dari bangunan terdekat |
| 3 | Kapasitas | Cukup untuk 200 mm, **tidak cukup** untuk 300 mm |
| 4 | Lima jembatan | Tetap gagal bila aturannya berarti ruang di bawah lantai |
| 5 | Arah Sungai Timur | Diusulkan utara ke selatan; perlu persetujuan data kanonis |
| 6 | Bawah tanah | Layak dengan sump dan pengangkatan sampai Y 32 |
| 7 | Dinding Jingshan | **Belum boleh dinyatakan aman** |

## Tingkat muka air
Muka air normal Sistem C bukan satu elevasi untuk seluruh kota.

![Diagram aliran](SYSTEM-C-FLOW-DIAGRAM.svg)

| Badan air | Normal | Badai rancangan | Dasar | Mengalir ke |
|---|---|---|---|---|
| Reservoir Barat Laut | 64,00 | 64,03 | 57 | Shichahai, moat kota, irigasi |
| Shichahai | 63,00 | 63,06 | 58 | Danau kekaisaran, Yuhe |
| Danau kekaisaran | 62,50 | 62,93 | 57 | Moat barat, Air Emas Luar |
| Moat istana, barat | 62,30 | 62,93 | 57 | Air Emas Dalam, moat timur, Air Emas Luar |
| Moat istana, timur | 62,21 | 62,93 | 57 | Air Emas Luar |
| Yuhe dan Taman Timur | 62,20 | 62,92 | 57 | Kanal buangan utama |
| Air Emas Luar / kanal buangan utama | 62,11 | 62,93 / 62,92 | 57 dan 56 | Sungai Timur |
| Moat kota | 62,11 | 62,92 | 57 | Sungai Timur |
| Kolam pengendap selatan | 62,09 | 62,78 | 56 | Sungai Timur |
| Kanal irigasi, selatan / utara | 62,11 | 62,94 / **64,00** | 57 | Sungai Timur |
| Padang tahan banjir | Kering | 62,78 | 60 | Sungai Timur, setelah sungai surut |
| Sungai Timur | 62,00 | 64,00 | 56 | Tepi selatan peta |

Badai rancangan adalah hujan 200 mm dalam 24 jam saat sungai berada di Y 64. Rincian: [SYSTEM_C_LEVELS.csv](SYSTEM_C_LEVELS.csv) dan [SYSTEM_C_LINKS.csv](SYSTEM_C_LINKS.csv).

## 1. Hujan 200 mm dengan pintu tertutup
Ada dua sebab yang berbeda, dan masing-masing memerlukan jawaban sendiri:

- **Pintu macet, tetapi sungai rendah.** Tiga pelimpah tetap (O1, O2, O3) membuang air ke sungai tanpa pintu yang harus dibuka.
- **Sungai lebih tinggi daripada kota.** Tidak ada yang bisa keluar, jadi air ditampung di padang kering di Perluasan Selatan.

![Muka air tertinggi](FLOOD-RELIEF-PEAKS.svg)

| Skenario | Sebelum | Sesudah |
|---|---|---|
| 100 mm, semua pintu tertutup | 63,19 | 62,57 |
| **200 mm, semua pintu tertutup** | **64,01** | **62,71** |
| 200 mm, sungai Y 63 | 63,02 | 62,92 |
| 200 mm, sungai Y 64 | 63,96 | 62,93 |
| Terburuk yang masuk akal | 63,80 | 62,91 |

**Yang masih gagal:**

| Skenario | Moat istana |
|---|---|
| 200 mm, sungai Y 64, jalur timur atau barat gagal | 63,13 atau 63,12 |
| 200 mm, sungai Y 64, kedua jalur gagal | **64,00** |
| 200 mm, sungai Y 64, padang sudah berisi 1,5 blok | 63,31 |
| 200 mm, sungai Y 64, limpasan 20% lebih besar | 63,02 |
| 200 mm dalam 6 jam, sungai Y 64 | 63,40 |
| 300 mm, sungai Y 64 | 63,41 |
| 100 mm, sungai Y 64, satu katup macet terbuka | **64,00** |

Cadangan pada badai rancangan hanya **0,07 blok**. Itu lebih kecil daripada ketidakpastian limpasannya.

Katup yang macet terbuka tidak bisa diatasi dengan menambah tampungan: sekitar 8 juta m³ air sungai masuk. Setiap mulut sungai memerlukan pintu cadangan di belakang katupnya.

Neraca air menutup dan model konvergen di semua 22 simulasi. Grid 100 blok dan langkah waktu setengah memberi muka moat yang sama. Data: [RELIEF_SCENARIOS.csv](RELIEF_SCENARIOS.csv).

## 2. Jalur limpasan darurat

![Peta jalur](EMERGENCY-ROUTE-MAP.svg)

| Bagian | Letak lokal | Ukuran | Fungsi |
|---|---|---|---|
| X2 | (4508, 4503) | Lebar 21 | Pintu dari kanal buangan ke moat kota; dibuka saat badai |
| W22, jalur timur | X 4508, Z 5560–7300 | Lebar 41, ambang Y 62,2 | Moat kota ke pengumpul selatan |
| W25, jalur barat | X 540, Z 5560–7300 | Lebar 41, ambang Y 62,2 | Jalur kedua yang terpisah |
| W23 | X 1850, Z 7300–7420 | Lebar 101 | Masukan padang |
| I04 | X 1200–1250, Z 7900 | Lebar 21, ambang Y 62,4 | Limpasan kanal irigasi ke padang |
| Padang tahan banjir | X 1250–2400, Z 7420–8700 | 1.150 × 1.280, dasar Y 60 | Menampung 4,4 juta m³ sampai Y 63 |
| O1, O2, O3 | Tepi sungai di Z 4503, 5560, 7620 | Lebar 101, 61, 61; ambang Y 62,45 | Pelimpah tetap ke sungai |

- Pada badai rancangan, air di kedua jalur tetap di dalam kanal, di bawah Y 63 dan tanah Y 64.
- Jalur timur berjarak 124 blok dari History Hall dan 137 dari permukiman timur. Jalur barat berjarak 140 dari permukiman barat.
- Forbidden City, Imperial City, Inner City, dan Outer City semuanya di bawah 2 cm genangan pada badai rancangan. Pasar dan permukiman termasuk di dalamnya.
- **Ladang di Perluasan masih basah** sampai 4 cm di sekitar sepertiga luasnya, terutama di utara. Kanal irigasi utara tidak tersambung ke padang dan meluap.
- Pada kegagalan berat, Forbidden City dan Inner City **tetap bisa tergenang**.

![Peta risiko](FLOOD-RISK-MAP-SYSTEM-C.svg)

**Biaya dan akibat:**
- Galian padang sekitar 5,9 juta blok.
- Setelah badai, air turun ke Y 62 lewat gravitasi dalam sekitar 32 jam setelah sungai surut.
- Sisa 2,9 juta m³ di bawah Y 62 harus meresap. Lamanya 4 sampai 100 hari, tergantung tanah.
- Padang harus kosong sebelum badai berikutnya. Hujan biasa 50 mm hanya mengisinya beberapa sentimeter.
- Lahan ini berada di zona Perluasan Selatan, yang juga dicadangkan untuk pasar besar dan permukiman baru. Tidak ada bangunan yang sudah punya letak di situ.

## 3. Audit kapasitas, ribu m³

| Kelompok | Luas, ribu m² | Di bawah sungai, tidak bisa keluar | Bisa dipakai lewat gravitasi | Ruang banjir sampai Y 63 |
|---|---|---|---|---|
| Reservoir Barat Laut | 138 | 690 | 276 | 138, sampai Y 65 |
| Shichahai | 263 | 1.053 | 264 | 0 |
| Danau kekaisaran | 498 | 2.492 | 250 | 248 |
| Moat istana | 479 | 2.397 | 122 | 357 |
| Air Emas, Yuhe, taman, kanal buangan | 196 | 991 | 33 | 164 |
| Moat kota | 349 | 1.743 | 38 | 311 |
| Drainase selatan dan kolam pengendap | 888 | 5.211 | 83 | 805 |
| **Padang tahan banjir** | 1.472 | 0 | 0 | **4.416** |
| **Jumlah tanpa reservoir** | **4.145** | **13.887** | **790** | **6.301** |

- Air yang datang bila tidak ada yang keluar: 2,9 juta m³ pada 100 mm, 5,7 juta pada 200 mm, dan 8,6 juta pada 300 mm. Ruang 6,3 juta m³ karena itu cukup untuk 200 mm dan **tidak** untuk 300 mm.
- Padang memberi 70% dari seluruh ruang banjir. Tanpanya, kota bergantung sepenuhnya pada pelimpah sungai.
- **Shichahai tidak punya cadangan** sampai Y 63, karena muka normalnya sudah Y 63. Tepinya 1 blok di atas air.
- **Reservoir:** pada muka normal, airnya setinggi tanah, jadi tanggul yang jebol tidak melepaskan air. Tetapi bila semua keluarannya macet, air naik sekitar 1,25 blok per hari dan melewati tanggul Y 66 dalam kurang dari dua hari. Reservoir memerlukan pelimpah tetap di sekitar Y 64,5. Ini **belum dirancang**.

## 4. Lima jembatan

| Jembatan | Ruang landaian | Dibatasi oleh | Lantai | Bebas, normal | Bebas, badai rancangan |
|---|---|---|---|---|---|
| Sumbu upacara, depan Tian'anmen | 14 | Tian'anmen | Y 64 | 0,89 | 0,08 |
| Jembatan Wanning | 18 | Menara Genderang | Y 65 | 1,80 | 1,08 |
| Jalan taman di Yuhe | 38 | Zona Taimiao | Y 66 | 2,89 | 2,08 |
| Jalan upacara selatan, moat kota | 30 | Zhengyangmen | Y 65 | 1,89 | 1,08 |
| Sumbu upacara, depan Zhengyangmen | 30 | Zhengyangmen | Y 65 | 1,89 | 1,08 |

- Ruang bebas 5 blok memerlukan landaian 64 blok di setiap sisi. Kelimanya kekurangan 26–50 blok, dan pembatasnya bangunan yang tidak boleh digeser.
- **Aturannya sendiri tidak jelas.** Data kanonis menulis `bridge_deck_headroom_blocks: 5` dan `minimum_bridge_clearance_blocks: 5` tanpa penjelasan. Bila artinya ruang di **atas** lantai untuk orang dan kereta, kelima jembatan terbuka ini memenuhi syarat. Bila artinya ruang di **bawah** lantai untuk perahu, semuanya gagal.
- Saran: tetapkan artinya lebih dulu. Bila yang dimaksud ruang di bawah lantai, setujui pengecualian untuk lima titik ini saja, tanpa lalu lintas perahu.
- Dua jembatan di depan Zhengyangmen tumpang tindih. Saran: satu jembatan selebar 56 blok, X 2454–2510.

## 5. Arah Sungai Timur
**Usulan: hulu di utara, hilir di selatan.**

| Bukti | Kekuatan |
|---|---|
| Beijing miring dari barat laut ke tenggara, dan tanah istana turun sekitar 1,8 m ke selatan | Sedang, sumber sekunder |
| Buangan air kotor di Z 7620 berada di hilir semua buangan bersih kota | Kuat, akibat rancangan |
| Bila arahnya dibalik, air kotor melewati kedua mulut kanal kota | Kuat, akibat rancangan |
| Pada 75 m³/detik, muka sungai di mulut kolam pengendap 62,04; bila dibalik 62,14, lebih tinggi daripada airnya | Kuat, hasil hitungan |
| Urutan titik di data kanonis dari utara ke selatan | Lemah |

Garis kanonis berhenti di Z lokal 500 dan 9500. Usulan sambungannya lurus ke tepi peta, tanpa menyentuh bangunan mana pun:

| Ujung | Titik dunia sekarang | Sambungan yang diusulkan |
|---|---|---|
| Hulu | (26300, −4500) | (26300, −5000) |
| Hilir | (26300, 4500) | (26300, 5000) |

Elevasi tetap: air Y 62, dasar Y 56. **Data kanonis belum diubah.** Di luar tepi peta, hulu dan hilir tetap harus dinyatakan sebagai simulasi.

## 6. Kompleks bawah tanah

| Lantai | Rembesan, m³/hari | Tahap angkat | Pekerja, tiga giliran | Sump 3 hari, m³ | Penilaian |
|---|---|---|---|---|---|
| Y 48 | 98 | 5 | 18 | 293 | Layak |
| Y 32 | 231 | 9 | 76 | 693 | Batas yang masuk akal |
| Y 16 | 388 | 13 | 184 | 1.166 | Hanya dengan pompa ekuivalen |
| Y 0 | 570 | 17 | 352 | 1.710 | Hanya dengan pompa ekuivalen |
| Vault lama, Y −56 | 1.393 | 31 | 1.570 | 4.180 | Hanya dengan pompa ekuivalen |

- Gravitasi tidak mungkin di lantai mana pun. Badai rancangan menambah rembesan lantai Y 48 sekitar 7%, dan kurang dari 4% di lantai yang lebih dalam.
- Mulut buangan dan ambang pintu masuk paling rendah **Y 65**. Buangannya ke Air Emas Luar.
- Bila pengangkatan berhenti, sump penuh setelah 3 hari. Lantai Y 32 baru tergenang 1 blok setelah sekitar 320 hari, **bila** lapisan kedapnya utuh. Bila rusak, rembesannya sekitar 100 kali lebih besar.
- Pompa rantai adalah teknologi historis Tiongkok. Pemakaiannya di bawah istana adalah **rekaan proyek**, dan ukuran 301 × 241 hanya contoh.

Pilihan lengkap: [pembuangan air bawah tanah](../UNDERGROUND-DRAINAGE-OPTIONS.md). Keputusannya milik ADR-004.

## 7. Dinding penahan Jingshan
> Rancangan dan angka penurunan di bagian ini sudah diganti oleh [revisi dinding](../../14_NORTH_AXIS/JINGSHAN-WALL-REVISION.md).

**Kedua dinding belum boleh dinyatakan aman.**

| Rancangan, tanah 30° | Normal | Badai rancangan | Badai, jenuh penuh |
|---|---|---|---|
| ADR-008 sekarang, utara | 2,21 | 2,05 | 0,85 |
| ADR-008 sekarang, selatan | 2,41 | 2,22 | 1,01 |
| Telapak 15 dan kerikil, utara | 6,69 | 6,44 | 4,48 |
| Telapak 13 dan kerikil, selatan | 7,43 | 7,13 | 5,64 |
| Patokan yang diusulkan | 3,0 | 2,5 | 2,0 |

Angkanya faktor daya dukung tanah. Rancangan pengganti memenuhi patokan geser, guling, dan daya dukung, juga pada tanah 28°.

**Hubungan dengan pengaman banjir:** moat sekarang tetap di bawah Y 63 pada badai rancangan, jadi mulut saluran Jingshan tidak tertutup. Sebelumnya mulut itu tertutup 25–31 jam.

**Yang masih menghalangi:**
- Penurunan tanah di bawah dinding utara sekitar 58 mm, sedangkan batas usulan 50 mm.
- **Temuan baru:** berat bukit setinggi 18 blok menurunkan tanahnya sendiri sekitar 6–26 cm, tergantung tebal dan kekakuan tanah. Bukit harus ditimbun dan dibiarkan turun lebih dulu, baru dinding dibangun.
- Lereng 1:2 memerlukan penutup tanah padat berkohesi.
- Jenis tanah, gempa, dan kekuatan pasangan batu belum diperiksa.

ADR-008 **tidak diubah**.

## Risiko yang tersisa

| # | Risiko | Akibat | Langkah berikutnya |
|---|---|---|---|
| 1 | Cadangan badai rancangan hanya 0,07 blok | Limpasan sedikit lebih besar sudah melewati Y 63 | Lebarkan jalur, atau kuras lebih dulu |
| 2 | Katup sungai macet terbuka | Seluruh kota setinggi Y 64 | Pintu cadangan di setiap mulut |
| 3 | Kedua jalur darurat gagal | Moat Y 64; istana dan Inner City tergenang tipis | Jaga kedua jalur tetap terpisah dan bersih |
| 4 | Padang belum kosong saat badai kedua datang | Moat 63,31 | Uji resapan; siapkan pengosongan |
| 5 | Hujan sangat deras, 200 mm dalam 6 jam | Moat 63,40 | Tampungan di hulu; belum dirancang |
| 6 | Reservoir tanpa pelimpah tetap | Tanggul terlewati dalam kurang dari dua hari | Rancang pelimpah Y 64,5 |
| 7 | Tanah alami di bawah Y 64 | Genangan bisa berblok-blok | Survei medan |
| 8 | Got jalan belum dirancang | Angka genangan kota bisa terlalu optimistis | Rancang jaringan got |
| 9 | Validator hanya menerima Y 62 | Shichahai dan reservoir ditolak | Perluasan aturan lewat persetujuan |
| 10 | Tanah Jingshan dan penurunan bukit | Dinding bisa gagal | Survei; timbun bertahap |
| 11 | Air Minecraft tidak mengalir jauh | Banjir dan pengosongan tidak terjadi sendiri | Uji di dunia uji |

## Batas bukti
- Tidak ada yang diuji di Minecraft.
- Sumber sejarahnya sekunder, dan pengaman banjir ini **bukan rekonstruksi**. Semuanya `EXPANDED_CANON`.
- Semua angka banjir, tanah, dan rembesan berasal dari asumsi yang tertulis di [README](README.md).
