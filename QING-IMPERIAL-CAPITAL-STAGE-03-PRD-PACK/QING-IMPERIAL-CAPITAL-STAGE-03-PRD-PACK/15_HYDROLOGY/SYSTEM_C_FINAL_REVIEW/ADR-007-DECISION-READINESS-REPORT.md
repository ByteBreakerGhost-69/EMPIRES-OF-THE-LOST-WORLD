# ADR-007: laporan kesiapan keputusan

Tanggal: 23 Desember 2026. Status ADR-007 tetap **Proposed**.

> **Pembaruan 24 Desember 2026.** BLOCKER 1–3 berstatus `MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW` di [revisi 1](../SYSTEM_C_REVISION_1/REVISION-REPORT.md). BLOCKER 4–7 tetap terbuka, jadi hasilnya tidak berubah. Pemilik kemudian menetapkan debit sungai: normal 15 dan puncak 250 m³/detik ([hasilnya](../EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md)). Banjir ekstrem punya [rekomendasi pengalihan](../EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md), tetapi BLOCKER 7 belum selesai. Dua pernyataan di bawah sudah dikoreksi: harga penghapusan O1–O3, dan kapasitas W24 dan W27.

## Hasil: REQUIRES REVISION

**Sistem C belum layak disahkan.** Pada badai rancangan, dengan semua komponen bekerja, batas Y 63 terjaga (62,69). Tetapi satu pintu yang tidak terbuka, satu klep yang macet, badai kedua, atau hujan yang sama dalam 6 jam sudah melewatinya.

Dasarnya tetap baik. Dua dari tiga cacat rancangan punya penyelesaian yang sudah diuji, dan cacat ketiga punya rute yang bebas benturan. Ketiganya menunggu persetujuan pemilik.

![Muka air tertinggi](FAILURE-PEAKS.svg)

| # | Temuan kritis | Hasil uji | Penyelesaian | Status |
|---|---|---|---|---|
| 1 | Pintu X2 satu-satunya jalan dari istana ke padang banjir | 63,50 bila tidak terbuka | Sambungan terbuka tanpa pintu: 62,69 | **BLOCKER** sampai disetujui |
| 2 | Pelimpah O1–O3 bergantung pada klep sepanjang 223 blok | 63,38 bila satu klep 10 blok macet | Hapus ketiganya; batas tetap terjaga | **BLOCKER** sampai disetujui |
| 3 | W24, W27, dan petak utara barat tidak punya jalur keluar | Garis lurus W24 menabrak kolam B1 | Tiga rute bebas benturan ditemukan | **BLOCKER** sampai disetujui |
| 4 | Hujan 200 mm dalam 6 jam | 63,19 tanpa kegagalan apa pun | Belum ada; semua pilihan masih di atas 63 | **BLOCKER** |
| 5 | Badai kedua saat padang masih berisi | 63,34 | Belum ada | **BLOCKER** |
| 6 | Katup W17 dan W21 | 64,00 tanpa pintu cadangan | Katup ganda; belum digambar | **BLOCKER** |
| 7 | Kapasitas Sungai Timur | Meluap di atas 306 m³/detik | Debit sungai sendiri belum ditetapkan | **BLOCKER** |

## Apa yang dijalankan
Seluruh 230 simulasi selesai: 28 badai rancangan, 45 kegagalan tambahan, 56 kasus kritis, 55 perbandingan C dan D, 22 pengaman pertama, dan 24 studi dasar.

- Ke-36 tabel CSV lama terbentuk ulang **persis sama**, sebelum koreksi M21.
- Neraca air menutup di semua simulasi. **Itu hanya membuktikan hitungannya konsisten, bukan bahwa kotanya aman.**
- Pemecah kedua, yang tidak berbagi kode aliran, memberi muka moat yang sama dalam 3 cm.

Data: [ALL_REVIEW_SCENARIOS.csv](ALL_REVIEW_SCENARIOS.csv) dan [INDEPENDENT_CHECK.csv](INDEPENDENT_CHECK.csv).

## 1. Keadaan normal
**Konsisten.** 32 ruas mengalir ke arah rancangan, dan setiap badan air punya masukan dan keluaran. Dari 2,20 m³/detik yang masuk, 1,96 keluar ke sungai dan 0,24 menguap atau meresap. Bila pasokan tinggal seperempat, moat hanya turun sekitar 1 cm, tetapi irigasi dan kolam selatan berhenti mengalir.

Daftar akhir: [FINAL_BODIES.csv](FINAL_BODIES.csv) dan [FINAL_LINKS.csv](FINAL_LINKS.csv). Keduanya menggantikan `WATER_REGISTER.csv` untuk pengaman banjir, karena register itu masih memuat W22 berambang 62,6.

## 2. Pintu X2
**Fungsi.** X2 menghubungkan kanal buangan (J4) ke moat kota (J6) di (4508, 4503). Air istana, danau, dan Yuhe hanya bisa mencapai ketiga padang lewat pintu ini. Rancangan menganggapnya selalu dibuka sebelum badai.

| Keadaan X2, badai rancangan | Moat |
|---|---|
| Terbuka | 62,69 |
| Setengah terbuka | 62,71 |
| **Baru terbuka pada jam ke-12** | **63,12** |
| **Menutup sendiri pada jam ke-12** | **63,28** |
| **Tidak terbuka** | **63,50**, 31 jam di atas batas |
| **Tidak terbuka, hujan hanya 100 mm** | **63,10** |
| **Tidak terbuka, 200 mm dalam 6 jam** | **63,66** |
| Tidak terbuka, pintu sungai terbuka, sungai Y 62 | 62,30 |

- Bila X2 tertutup, padang masih punya 2,0 juta m³ ruang kosong yang tidak bisa dicapai istana.
- Padang tetap bisa menerima air dari moat kota dan tetap bisa dikosongkan. Yang terputus hanya istana, danau, Air Emas, Yuhe, dan Taman Timur.

**Pilihan yang diuji:**

| Pilihan | Badai rancangan | Bila sebagian gagal |
|---|---|---|
| **Sambungan terbuka, dua bukaan 21, tanpa pintu** | **62,69** | **62,71** bila tersisa seperempat bukaan |
| Ambang tetap Y 62,2 selebar 42 | 62,87 | **63,05** bila satu bukaan tersumbat |
| Jalur kedua X3, Air Emas Luar ke moat kota selatan | – | **63,06** bila X2 gagal |

**Saran: sambungan terbuka tanpa pintu.** Dalam keadaan normal hanya 25 liter per detik yang lewat, dan tidak ada ruas yang berbalik. Kedua saluran berisi golongan air yang sama. Yang tersisa hanya risiko tersumbat penuh, jadi kedua bukaan memerlukan jeruji dan jalur perawatan sendiri. X3 tidak disarankan: sendirian ia tidak cukup, dan ia memerlukan kanal baru 1.057 blok di dalam Inner City.

## 3. Pelimpah O1, O2, O3
Ketiganya pernah disebut "pelimpah tetap tanpa pintu". **Sebutan itu menyesatkan.**

| Istilah | Arti | Contoh di Sistem C |
|---|---|---|
| Pelimpah pasif | Ambang saja, tanpa bagian bergerak | O4 di reservoir |
| Pintu air | Dibuka dan ditutup orang | X2, W24, W27, pintu cadangan |
| Katup satu arah | Bergerak sendiri; gagal bila macet atau terganjal | W17, W21, D05, I1b, I03, **O1–O3** |

| | Tempat | Lebar | Ambang |
|---|---|---|---|
| O1 | (4640, 4503), kanal buangan | 101 | 62,45 |
| O2 | (4650, 5560), moat kota | 61 | 62,45 |
| O3 | (4660, 7620), kolam selatan | 61 | 62,45 |

- **Saat sungai Y 64, kapasitas buangnya nol.** Sungai berdiri 1,55 blok di atas ambang, dan hanya klep yang menahannya.
- **Satu klep selebar 10 macet** di O1 atau O2: moat 63,38. Di O3: moat 62,77, tetapi padang selatan 64,00.
- Bila ditutup dalam 2 jam, moat 62,70. Itu memerlukan penutup kedua dan orang di tempat.
- **Klep bocor 1%** menghasilkan 62,73, dan **5%** menghasilkan **63,47**. Pada 223 blok klep, kebocoran akibat sampah atau lumpur wajar terjadi.
- Perawatannya berarti sekitar 23 klep selebar 10 blok yang harus diperiksa sebelum setiap musim hujan.

> **Koreksi, 24 Desember 2026.** Tabel di bawah hanya memuat badai pertama. Pada badai kedua dengan semua pintu tertutup dan sungai Y 62, penghapusan menaikkan moat dari 62,77 ke **63,32**.

**Saran: hapus ketiganya.** Manfaatnya hanya 0,07 sampai 0,17 blok, dan hanya saat pintu tertutup dan sungai rendah:

| Pintu tertutup, sungai Y 62 | Dengan O1–O3 | Tanpa |
|---|---|---|
| 200 mm | 62,62 | 62,69 |
| 300 mm | 62,73 | 62,90 |

## 4. Pengosongan padang: W24, W27, W28

![Rute](MEADOW-DRAIN-ROUTES.svg)

Di model, W24 dan W27 hanya berupa panjang tanpa jalur. **Petak utara barat bahkan tidak punya keluaran sama sekali**, karena kedua petak dihitung sebagai satu badan air.

> **Koreksi, 24 Desember 2026.** Kapasitas di tabel adalah kapasitas salurannya. Ambang di hulu membatasi debitnya menjadi **17,9 m³/detik** di W24 dan **6,5** di W27; waktunya memang sudah dihitung dengan ambang itu. W28 kemudian diubah menjadi lebar 9 dengan dasar Y 60.

| Rute usulan, koordinat lokal | Panjang | Dasar | Kapasitas saluran | Sampai Y 62,1 | Benturan |
|---|---|---|---|---|---|
| W24: (2380, 8100) → (2380, 8310) → (4707, 8310) | 2.537 | Y 58 | 123 m³/detik | 27,5 jam | Tidak ada; 29,5 blok dari B1 |
| W27: (4440, 1000) → (4752, 1000) | 312 | Y 58 | 240 | 38,2 jam | Tidak ada; 285 dari kanal irigasi |
| W28, baru: (3060, 1000) → (3320, 1000) | 260 | Y 58 | 263 | Bersama petak timur | Melintasi koridor Andingmen; perlu jembatan |

- Lebar 21, kedalaman 6 blok dari tanah, ambang keluar Y 62,02. Kemiringan muka air 0,26 dan 1,09 per 1.000. Waktunya dihitung setelah sungai turun ke Y 62.
- Pemeriksaan mencakup bangunan, blueprint, jalan, tembok, kanal, kolam, dan jalur perawatan 5 blok.
- **Galian tambahan 391.734 blok** belum termasuk dalam angka 9,3 juta. Jumlahnya menjadi sekitar 9,7 juta.
- **Air di bawah Y 62 tidak bisa keluar lewat gravitasi:** sampai 4,39 juta m³ harus meresap, 4 sampai 100 hari tergantung tanah.
- W24 dan W27 juga berakhir di sungai, jadi keduanya memerlukan katup ganda. Bila W27 tertinggal terbuka dan katupnya macet, moat 63,18.

Data: [MEADOW_DRAIN_ROUTES.csv](MEADOW_DRAIN_ROUTES.csv).

## 5. Katup W17 dan koreksi M21
**Bug.** Bila seluruh W17 macet, model tidak pernah menerapkan pintu cadangannya. Hasil 64,00 karena itu berarti "tanpa pintu cadangan".

| Sumber | Moat |
|---|---|
| Tercatat sebelum koreksi | 64,00 |
| Model utama, sesudah koreksi | **63,55** |
| Pemecah independen | **63,57** |

Hitungan kasar dengan sel 100 blok memberi 63,54. **Kesimpulannya tidak berubah: kasus ini tetap gagal.**

| Kegagalan W17, sungai Y 64 | Moat |
|---|---|
| Satu dari lima bukaan, cadangan turun 2 jam | 62,78 |
| **Satu bukaan, cadangan turun 6 jam** | **63,17** |
| **Seluruh katup, cadangan turun 1 jam** | **63,08** |
| **Satu bukaan, cadangan hanya menutup setengah** | **63,98** |
| **Satu bukaan, tanpa cadangan** (sama untuk W21) | **64,00** |
| **Satu bukaan W17 dan satu W21, cadangan 2 jam** | **63,08** |
| **Satu bukaan, cadangan 2 jam, dan X2 tidak terbuka** | **63,75** |

Pintu cadangan harus turun jauh lebih cepat daripada 6 jam, dan setiap bukaan memerlukan dua katup berurutan supaya tidak bergantung pada orang.

## 6. Keluaran drainase Jingshan
**Penyebabnya air balik dari moat, bukan kapasitas saluran.** Dasar keluaran Y 63. Hujan 200 mm dalam 6 jam datang dengan puncak 443 m³/detik, lebih cepat daripada yang bisa dipindahkan ke padang, sehingga moat naik ke 63,19 selama 3 jam.

| Skenario | Moat | Di atas keluaran | Saluran kaki, tepi Y 64 | Halaman Shouhuang |
|---|---|---|---|---|
| Badai rancangan | 62,69 | 0 jam | 63,03 | Kering |
| 200 mm dalam 6 jam | 63,19 | 3 jam | 63,17 | Kering |
| Kedua petak utara gagal | 63,27 | 30 jam | 63,20 | Kering |
| X2 tidak terbuka | 63,50 | 31 jam | 63,47 | Kering |
| 300 mm, kedua petak utara gagal | 63,94 | 32 jam | 63,77 | Kering |
| 100 mm, W17 macet penuh | 64,00 | 41 jam | 63,40 | Tergenang 3 cm |

- **Air saluran tidak meluap ke jalur 9 blok** di skenario mana pun, juga bila salah satu keluaran tersumbat. Saluran kaki menampung 2.520 m³, dan pintu satu arah tetap membuang air setiap kali saluran lebih tinggi daripada moat.
- **Syaratnya:** pintu satu arah bekerja, dan kedua saluran tertutup halaman Shouhuang dibangun. Saluran halaman itu **belum menjadi bagian ADR-008**.
- **Dinding:** lima keadaan tambahan diuji, termasuk tanah jenuh dengan moat 63,27 dan 64,00. Semuanya memenuhi patokan ([JINGSHAN_WALL_STATES.csv](JINGSHAN_WALL_STATES.csv)). Penurunan dan survei tanah tetap BLOCKER.

**Pilihan bila keluaran harus selalu bebas**, sebagai usulan terpisah:

| Pilihan | Akibat |
|---|---|
| **Terima tampungan sementara di saluran kaki** | Tanpa perubahan; disarankan |
| Alirkan ke moat kota utara | 62,92 pada hujan 6 jam, tetapi ikut gagal bila petak utara gagal; saluran baru sekitar 650 blok |
| Naikkan dasar keluaran | Mengubah saluran kaki dan drainase dinding di ADR-008 |

Data: [JINGSHAN_OUTLET.csv](JINGSHAN_OUTLET.csv).

## 7. Kapasitas Sungai Timur
Model memberi 310 m³/detik sampai muka sungai menyentuh tepi Y 64 di ujung utara. Metode energi yang terpisah memberi **306**. Rentangnya 231–365 menurut kekasaran, dan 239 bila air di hilir peta Y 63.

- **Puncak air yang masuk ke jaringan kota** sekitar 120 m³/detik pada 200 mm, 190 pada 300 mm, dan **443 pada 200 mm dalam 6 jam**. Yang terakhir melampaui kapasitas sungai.
- **Hasil "pintu terbuka" yang lama terlalu optimistis**, karena sungai dianggap tetap Y 62.

| Pintu terbuka, muka sungai dihitung | Debit sungai sendiri | Muka sungai tertinggi | Moat |
|---|---|---|---|
| 200 mm | 30 | 62,43 | 62,30 |
| 200 mm | 150 | 63,07 | 62,52 |
| 200 mm | 300 | 63,96 | 62,68 |
| 200 mm dalam 6 jam | 30 | 63,42 | 62,73 |
| 200 mm dalam 6 jam | 150 | 63,81 | 62,94 |
| **200 mm dalam 6 jam** | **300** | **64,06** | **63,16, meluap** |
| **200 mm** | **450** | **64,15** | **Tidak sah** |

- **Pada debit sendiri 450, sungai menumpahkan 16,8 juta m³** di antara Z lokal 550 dan 3450, yaitu bagian utara kedua tepinya. Itu dua kali seluruh ruang banjir kota. Model tidak mengembalikan air itu ke kota, jadi angka moatnya tidak boleh dipakai.
- Sebagai batas atas, sungai yang berdiri di Y 64,3 menggenangi **seluruh kota** sampai 29 cm. Tidak ada jalur limpasan yang aman untuk keadaan itu.
- **Sistem D lebih tahan.** Kapasitas sungainya 415 m³/detik:

| Tanpa padang, debit sungai sendiri 150 | C | D |
|---|---|---|
| 200 mm | 62,75 | 61,90 |
| 200 mm dalam 6 jam | **63,21** | 62,39 |

**Debit Sungai Timur sendiri tidak ada di data proyek.** Tanpa angka itu, keamanan terhadap sungai tidak bisa dinyatakan.

## 8. Skenario utama
Tanpa keterangan lain: 200 mm dalam 24 jam dan sungai Y 64. Pemulihan dihitung sejak 18 jam sesudah hujan berhenti, saat sungai turun ke Y 62 dalam 24 jam dan semua pintu berfungsi lagi.

| Kasus | Moat | Yang terdampak | Jalur limpasan | Moat di bawah 63 lagi | Risiko berantai |
|---|---|---|---|---|---|
| Badai rancangan | 62,69 | Ladang 12% basah | Tiga jalur | – | Rendah |
| 300 mm | 62,92 | Pengumpul dan kolam selatan 63,18–63,27; pasar 2 cm | Tiga; ruang sisa 0,11 juta m³ | – | Tinggi: padang hampir penuh |
| Limpasan 20% lebih besar | 62,76 | Irigasi selatan 63,03 | Tiga jalur | – | Sedang |
| 200 mm dalam 6 jam | **63,19** | Danau, moat, Air Emas; istana 7% basah | Tiga, tetapi terlalu lambat | Sudah | Sedang |
| Satu petak utara gagal | 62,85 | Ladang | Tiga jalur | – | Sedang |
| Kedua petak utara gagal | **63,27** | Semua badan air di bawah Shichahai; irigasi utara 64 | Selatan saja | 2 jam | Tinggi |
| Satu jalur selatan gagal | 62,72 | Ladang | Dua jalur | – | Rendah |
| Kedua jalur selatan gagal | 62,77 | Ladang | Utara saja | – | Sedang |
| Kedua petak dan kedua jalur gagal | **64,00** | Istana 48% dan Inner City 42% basah | **Tidak ada** | 3 jam | Penuh |
| Moat kota timur laut tersumbat | **63,13** | Moat dan padang selatan | Selatan; utara hampir tidak terisi | 1 jam | Tinggi |
| Got jalan tersumbat | 62,62 | Istana 75% dan Inner City 81% basah, sampai 8 cm | Tiga jalur | – | Rendah untuk moat |
| Badai kedua | **63,34** | Semua badan air di bawah Shichahai | Tiga, padang penuh | 12 jam | Tinggi |
| Satu bukaan W17 macet tanpa cadangan | **64,00** | Semua badan air; ladang 16% basah | Padang penuh oleh air sungai | 12 jam | Penuh |
| Katup W17 macet penuh, 100 mm | **64,00** | Istana 100% dan Inner City 76% basah, 4 cm | Padang penuh oleh air sungai | 12 jam | Penuh |
| Reservoir: semua keluaran dan O4 macet | 62,30 | Reservoir 67,74 dalam tiga hari, melewati tanggul Y 66 | **Tidak ada** | – | Tanggul bisa jebol |

- **Lantai Y 65 tetap kering** di semua kasus, dengan tanah rata Y 64. Cekungan alami dan pintu masuk yang rata tanah tidak terlindungi.
- Got jalan yang tersumbat menurunkan moat, tetapi memindahkan airnya ke jalan dan halaman.

## 9. Usulan revisi yang diuji bersama
X2 menjadi sambungan terbuka, dan O1–O3 dihapus.

| Kasus | Sekarang | Dengan revisi |
|---|---|---|
| Badai rancangan | 62,69 | 62,69 |
| Kegagalan pintu X2 | **63,50** | Tidak ada pintunya; 62,71 bila tersumbat tiga perempat |
| Klep pelimpah macet | **63,38** | Tidak ada klepnya |
| 300 mm, pintu tertutup | 62,73 | 62,90 |
| 200 mm dalam 6 jam | **63,19** | **63,18** |
| Badai kedua | **63,34** | **63,34** |
| Kedua petak utara gagal | **63,27** | **63,27** |
| W17 macet penuh, cadangan 2 jam | **63,55** | **63,52** |

**Revisi ini menutup dua cacat, bukan semuanya.**

- **Hujan 6 jam.** Melebarkan moat kota ke 41, jalur selatan ke 41, dan masukan selatan ke 101 hanya menurunkannya ke **63,06**, dengan 1,9 juta blok galian tambahan ([DESIGN_OPTIONS.csv](DESIGN_OPTIONS.csv)). Hujan terbesar dalam 6 jam yang masih terjaga adalah **150 mm** (62,98).
- **Badai kedua.** Perkiraan kasar: perlu sekitar 1,6 juta m² padang tambahan, atau 6,6 juta blok galian. Alternatifnya, terima badai kedua sampai 100 mm (62,77) dan nyatakan batas itu.

## 10. Hujan rancangan: 100 mm atau 200 mm?
**200 mm dalam 24 jam yang berlaku.**

| Tahap, 23 Desember 2026 | Isi |
|---|---|
| Perbandingan C dan D | Saran studi: 100 mm dengan pintu tertutup, 200 mm hanya dengan pintu terbuka |
| Arahan pemilik sesudahnya | Selesaikan 200 mm dengan **semua pintu tertutup** |
| Rancangan pengaman banjir dan ADR-007 | 200 mm menjadi badai rancangan |
| Arahan pemilik untuk audit ini | Menyebut "hujan rancangan 200 mm" |

Baris 100 mm di daftar konflik adalah saran lama yang tidak ikut diperbarui. **Yang belum pernah diputuskan:** durasinya (24 atau 6 jam) dan jarak antarbadai. Angka 200 mm juga dipilih untuk proyek, bukan diturunkan dari data curah hujan.

## 11. Kesimpulan menurut bukti

**A. Sudah terbukti lewat simulasi, dalam batas asumsinya**
- Aliran normal konsisten dan tidak berbalik.
- Badai rancangan 62,69, sama pada dua pemecah, grid lain, dan langkah waktu lain.
- Satu jalur selatan atau satu petak utara boleh gagal. Kekasaran lebih besar, atau pintu dalam kota yang tidak diatur, tetap di bawah 63.
- Sambungan X2 terbuka dan penghapusan O1–O3 tidak menurunkan perlindungan badai rancangan.
- Saluran kaki Jingshan tidak meluap saat keluarannya terhalang.

**B. Masih bergantung pada asumsi**
- Hujan, limpasan, got jalan, kekasaran, resapan, dan tanah rata di Y 64.
- Debit Sungai Timur, muka air di hilir peta, dan arah alirannya.
- Kecepatan menutup pintu cadangan, dan kekedapan katup.
- Perilaku air di Minecraft.

**C. Gagal dalam skenario tertentu**
- 200 mm dalam 6 jam; badai kedua 200 mm; X2 tidak terbuka; satu klep O1 atau O2 macet.
- Kedua petak utara gagal; moat kota timur laut tersumbat; W17 atau W21 tanpa cadangan; sungai di atas tepinya.

**D. Membutuhkan perubahan desain**
- X2, O1–O3, W24, W27, W28, katup ganda, dan pelimpah kedua untuk reservoir.
- Tampungan tambahan bila standar 6 jam atau badai berturutan diterima.

**E. Membutuhkan persetujuan pemilik**: daftar di bagian 13.

## 12. Jawaban atas pertanyaan keputusan

| Pertanyaan | Jawaban |
|---|---|
| Cukup konsisten untuk disahkan? | **Belum.** Aliran normalnya konsisten; pengaman banjirnya punya titik gagal tunggal |
| Risiko yang terkendali | Kegagalan satu jalur atau satu petak; penyempitan kanal; reservoir selama O4 bekerja |
| Risiko yang belum terkendali | Ketujuh BLOCKER di atas |
| Sistem D masih perlu? | **Ya.** Sungainya lebih lapang dan banjirnya lebih rendah. Syaratnya, air Y 61 di hilir peta, tetap tidak bisa dibuktikan |
| Bila disahkan sekarang | X2 dan klep O1–O3 menjadi dasar blueprint, sungai tanpa debit menjadi acuan, dan padang barat tidak bisa dikosongkan |
| Syarat minimum | Lima keputusan pertama di bagian 13, katup ganda digambar, dan simulasi diulang dengan pilihan itu |

## 13. Keputusan yang diperlukan

- [ ] X2 menjadi sambungan terbuka tanpa pintu, dua bukaan 21
- [ ] O1, O2, dan O3 dihapus
- [ ] Rute W24, W27, dan W28 diterima sebagai usulan rancangan
- [ ] Durasi badai rancangan: 24 jam saja, atau juga 6 jam. Dan jarak antarbadai
- [x] Debit Sungai Timur sendiri: normal 15, puncak 250 (24 Desember 2026)
- [ ] Muka air di hilir peta, sekarang diandaikan tetap Y 62
- [ ] Pengalihan banjir di atas 250 m³/detik di luar peta. [Alternatif D](../EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md) direkomendasikan; lahannya [dicadangkan sementara](../FLOOD_RESERVATION_PROPOSAL/FLOOD-RESERVATION-PROPOSAL.md). [Penerima di hilir](../SOUTHERN_RECEIVER/SOUTHERN-RECEIVER-PROPOSAL.md) sudah dicadangkan sementara tetapi masih proposal desain. Survei tanah dan batas Bedrock belum selesai
- [ ] Dua katup berurutan di W17, W21, D05, I1b, I03, W24, dan W27
- [ ] Dua saluran tertutup halaman Shouhuang masuk ADR-008
- [ ] Pelimpah kedua untuk reservoir
- [ ] Arah dan sambungan Sungai Timur, aturan muka air validator, dan arti ruang bebas jembatan

Tidak satu pun pilihan ini sudah diterapkan. Data kanonis dan rancangan yang tercatat tidak berubah.

## 14. Batas audit ini
- Kode jaringan memakai satu muka air untuk setiap badan air. Gelombang, angin, sampah, dan gerusan tidak dihitung.
- Muka sungai dihitung sebagai aliran tunak setiap 10 menit. Puncak debitnya bergantung pada langkah waktu, sampai sekitar 15%; muka moatnya tidak.
- Tidak ada yang diuji di Minecraft, dan semua pengaman banjir adalah `EXPANDED_CANON`.
