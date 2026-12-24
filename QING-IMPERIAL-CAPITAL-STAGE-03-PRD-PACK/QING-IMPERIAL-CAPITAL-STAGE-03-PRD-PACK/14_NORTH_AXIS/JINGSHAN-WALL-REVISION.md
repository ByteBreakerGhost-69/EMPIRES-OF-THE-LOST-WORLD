# Revisi kedua dinding penahan Jingshan

Status: **PROPOSED**, bagian dari [ADR-008](../../../docs/decisions/ADR-008-JINGSHAN-AND-NORTH-AXIS.md). Tanggal: 23 Desember 2026.

**Kedua dinding belum boleh dibangun dan belum boleh dinyatakan aman.** Rancangan baru memenuhi patokan dinding di ketujuh keadaan air, tetapi hanya di atas kertas. Penurunan tanah dan survei tanah menjadi **penghalang (BLOCKER)**.

![Potongan kedua dinding](WALL-REVISION-SECTION.svg)

## 1. Rancangan lama: SUPERSEDED / NOT FOR CONSTRUCTION

| Rancangan | Badan | Telapak | Mengapa ditolak |
|---|---|---|---|
| Awal | 4 dan 3 | – | Gagal bahkan saat kering |
| ADR-008 lama | 3 dan 2 | 11 dan 9 | Gagal di ketujuh keadaan air |
| Usulan hidrologi | 3 dan 2 | 15 dan 13 | Telapaknya cukup, tetapi **badan batunya patah atau terguling** |

Audit sebelumnya hanya memeriksa dinding sebagai satu benda utuh. Pemeriksaan tiap sambungan batu menunjukkan bahwa badan 3 dan 2 blok terlalu tipis. Saat tanah jenuh, gaya tekannya keluar dari batu. Jadi angka 15 dan 13 saja tidak cukup.

Riwayat hitungannya tetap ada di [ALTERNATIVE-2-FINAL-AUDIT.md](ALTERNATIVE-2-FINAL-AUDIT.md), [gambar lama](RETAINING-WALL-DETAIL.svg), dan [audit hidrologi](../15_HYDROLOGY/RETAINING-WALL-HYDROLOGY-ASSESSMENT.md).

## 2. Rancangan baru: dinding bertangga

| Bagian | Utara | Selatan |
|---|---|---|
| Muka dinding, tinggi, panjang | Z 2027, 7 blok, 57 blok | Z 2102, 5 blok, 57 blok |
| Lebar badan dari bawah ke atas | 13, 11, 10, 8, 6, 5, 3 | 11, 9, 7, 4, 2 |
| Telapak, Y 62–64 | **15 × 2** | **13 × 2** |
| Bantalan padat, Y 59–62 | 3 tebal, Z 2025–2044 | 3 tebal, Z 2087–2102 |
| Tinggi di dekat tangga, dan telapaknya | 4 blok, telapak 10 | 2 blok, telapak 6 |
| Batu / bantalan, perkiraan | 4.180 / 3.009 blok | 2.757 / 2.307 blok |

- **Muka, tinggi, dan lebar puncak dinding tidak berubah.** Tangga batunya terkubur di dalam bukit.
- Telapak 15 dan 13 adalah hasil pencarian ulang, bukan angka yang dipertahankan. Selatan memerlukan 13, karena telapak 12 gagal pada longsoran (1,09; patokan 1,1). Utara cukup dengan 14; blok ke-15 adalah cadangan.
- Gigi penahan di bawah telapak dihapus. Geserannya sudah cukup tanpa itu.

**Bahan dan lapisan** (usulan desain, bukan fakta sejarah):

| Lapisan | Usulan |
|---|---|
| Batu | Batu berspesi kapur, muka batu potong |
| Bantalan | Kerikil padat, atau campuran tanah dan kapur yang dipadatkan |
| Isian | Tanah berpasir, dipadatkan berlapis, sudut geser paling rendah 30° |
| Pengering | Kerikil 1 blok mengikuti tangga, dengan saringan pasir |
| Kedap air | Tanah padat berkohesi 2 blok di permukaan lereng, plesteran kapur di punggung batu |
| Pembuangan | Dua pipa pengumpul terpisah, lubang air tiap 4 blok, lubang periksa, saluran bibir, saluran kaki dengan dasar Y 63 |

Hitungan tidak mengandalkan kerikil sebagai isian. Isian biasa 30° sudah cukup.

## 3. Hasil di ketujuh keadaan air

Geser / guling / daya dukung. Sudut geser tanah 30°.

| Keadaan | Patokan | Utara | Selatan |
|---|---|---|---|
| Drainase bekerja, moat 62,30 | 1,5 / 2,0 / 3,0 | 1,76 / 5,18 / 4,34 | 1,80 / 5,44 / 4,49 |
| Drainase bekerja, moat 63 | 1,5 / 2,0 / 3,0 | 1,75 / 5,02 / 4,17 | 1,78 / 5,22 / 4,25 |
| Setengah tersumbat, moat 62,30 | 1,3 / 1,5 / 2,5 | 1,59 / 3,88 / 3,94 | 1,64 / 4,14 / 4,24 |
| Drainase bekerja, moat 64 | 1,3 / 1,5 / 2,5 | 1,70 / 4,43 / 4,16 | 1,72 / 4,45 / 4,25 |
| Setengah tersumbat, moat 64 | 1,1 / 1,3 / 2,0 | 1,57 / 3,67 / 3,84 | 1,62 / 3,85 / 4,15 |
| Jenuh penuh, moat 62,30 | 1,1 / 1,3 / 2,0 | 1,30 / 2,81 / 2,93 | 1,36 / 3,01 / 3,31 |
| Jenuh penuh, moat surut cepat | 1,1 / 1,3 / 2,0 | 1,30 / 2,83 / 3,00 | 1,37 / 3,04 / 3,39 |

- **Sambungan batu:** geser paling rendah 1,63 dan 1,52. Gaya tekan selalu di dalam sepertiga tengah batu, jadi tidak ada bagian yang tertarik. Tekanan batu paling besar 258 kPa.
- **Tekanan air** bersih paling besar 397 kN per blok panjang di utara dan 240 di selatan.
- **Tekanan ke tanah** 285–306 kPa di utara dan 219–242 kPa di selatan.
- **Bagian yang lebih rendah** juga memenuhi semua patokan.
- **Tanah 28°** masih memenuhi patokan dinding; daya dukungnya tinggal sekitar 6% di atas batas di utara.
- Rancangan lama gagal lagi dengan hitungan ini, dan hasilnya sedikit lebih buruk daripada di audit hidrologi. Hitungan baru menghitung tanah yang sudah naik sejak muka dinding.

**Hubungan dengan Sistem C**

| Muka air moat | Y | Keluaran saluran, Y 63 |
|---|---|---|
| Normal, barat / timur | 62,30 / 62,21 | Bebas 0,70 / 0,79 blok |
| Badai rancangan 200 mm | 62,69 | Bebas 0,31 blok |
| Hujan 300 mm | 62,92 | Bebas 0,08 blok |
| **200 mm dalam 6 jam, tanpa kegagalan** | 63,19 | **Terhalang 3 jam** |
| Kedua petak utara gagal | 63,27 | **Terhalang** |
| Badai kedua, padang masih berisi | 63,34 | **Terhalang** |
| Pintu X2 tidak terbuka (rancangan lama), atau sambungannya tersumbat penuh (revisi 1) | 63,50 | **Terhalang** |
| Katup sungai macet | 64,00 | **Terhalang**, moat rata tanah |

Semuanya di dalam rentang yang diperiksa. Tanah jenuh dengan moat 63,27 dan 64,00 diuji kemudian dan juga memenuhi patokan ([tabel](../15_HYDROLOGY/SYSTEM_C_FINAL_REVIEW/JINGSHAN_WALL_STATES.csv)). **Itu tidak menghapus kegagalan pengaman banjirnya.** Pintu satu arah tetap wajib.

## 4. Penurunan tanah: BLOCKER

**Angka 58 mm terlalu rendah.** Rumusnya hanya menghitung tekanan dinding, tanpa berat bukit di belakangnya. Hitungan berlapis memberi:

| Kekakuan tanah, tebal lapisan lunak | Utara | Selatan | Utara, setelah prabeban | Selatan, setelah prabeban |
|---|---|---|---|---|
| 30 MPa, 30 blok | **241 mm** | **200 mm** | **80 mm** | **67 mm** |
| 30 MPa, 15 blok | **118** | **96** | 39 | 32 |
| 45 MPa, 30 blok | **163** | **136** | **54** | 45 |
| 60 MPa, 30 blok | **125** | **103** | 42 | 34 |
| 60 MPa, 15 blok | **63** | **51** | 21 | 17 |
| 100 MPa, 15 blok | 41 | 33 | 14 | 11 |

Batas usulan 50 mm; angka tebal melewatinya.

- **Mengubah lebar telapak tidak menyelesaikan masalah ini**, karena beban bukitnya tetap ada.
- **Penyelesaian yang diusulkan: prabeban.** Tanah ditimbun sementara setinggi sekitar 16 blok di utara dan 13 di selatan, dibiarkan turun, lalu dibongkar sebelum dinding dibangun. Hitungan menganggap tanah menjadi tiga kali lebih kaku; angka itu asumsi.
- Setelah prabeban, batasnya terpenuhi hanya bila tanahnya sekitar 60 MPa atau lapisan lunaknya tipis. **Tanpa survei, hal ini tidak bisa dipastikan.**

## 5. Longsoran

| Tanah | Utara, kering / basah / sangat basah | Selatan |
|---|---|---|
| 30°, tanpa kohesi | 1,73 / 1,43 / 1,14 | 1,69 / 1,40 / 1,11 |
| 28°, kohesi 5 kPa | 1,68 / 1,41 / 1,14 | 1,66 / 1,40 / 1,14 |
| 28°, tanpa kohesi | 1,59 / 1,32 / **1,05** | 1,55 / 1,29 / **1,03** |

- Patokannya 1,5 kering dan 1,1 sangat basah. Pada 30° selatan hanya lebih 0,01.
- **Syarat tanah:** sudut geser paling rendah 30°, atau 28° dengan kohesi 5 kPa.
- **Permukaan lereng 1:2 tanpa kohesi gagal:** 1,15 kering dan 0,72 sangat basah. Dengan penutup padat berkohesi 10 kPa menjadi 1,81 dan 1,38. Penutup itu wajib.
- **Gempa belum dihitung untuk dinding.** Lereng 1:2 pada 30° tanpa kohesi mulai bergeser pada guncangan sekitar 0,06 g.

## 6. Geometri kawasan

| Pemeriksaan | Hasil |
|---|---|
| Batu bertangga terhadap permukaan bukit | Tidak ada blok yang keluar dari bukit |
| Jingshan +18, lereng 1:2, kelima puncak dan paviliun | Tidak berubah |
| Bantalan ke puncak datar Wanchun | 5 blok di utara, 11 di selatan |
| Jarak antara kedua bantalan | 43 blok |
| Muka dinding ke gerbang Shouhuang / Qiwang Lou | 12 / 3 blok, tidak berubah |
| Jalur 9 blok dan saluran kaki 3 blok | Tidak berubah; bantalan utara lewat 2 blok di bawah saluran |
| Moat yang sudah melebar 6 | 50 blok dari dinding selatan |
| Cadangan selatan 6 blok | Tidak tersentuh, juga oleh prabeban |
| Dasar galian | Y 59, masih di atas batas Y 58 |

**Konflik saat pembangunan.** Dengan sisi galian 1:1, galian fondasi selatan masuk **2 blok ke tapak Qiwang Lou**. Kaki prabeban juga menutupi tapak gerbang Shouhuang dan Qiwang Lou. Letak akhirnya tidak bertabrakan, tetapi urutannya mengikat:

1. Survei tanah.
2. Prabeban di kedua tapak dinding, lalu dibongkar setelah penurunannya berhenti.
3. Galian, bantalan, telapak, badan batu, dan pengering.
4. Isian dan bukit, ditimbun berlapis sambil penurunannya diukur.
5. Gerbang Shouhuang dan Qiwang Lou **dibangun terakhir**. Bila didahulukan, tanah di tepi utara Qiwang Lou turun 12–72 mm dan di gerbang 3–35 mm.

## 7. Penghalang dan risiko

| No. | Hal | Status |
|---|---|---|
| 1 | Survei tanah: jenis, kekakuan, tebal lapisan lunak, muka air | **BLOCKER** |
| 2 | Penurunan di bawah 50 mm, termasuk uji prabeban | **BLOCKER** |
| 3 | Sudut geser 30°, atau 28° dengan kohesi 5 kPa | **BLOCKER** sampai diuji |
| 4 | Penutup lereng berkohesi | Wajib; bahannya belum dipilih |
| 5 | Gempa | Belum dihitung |
| 6 | Kekuatan batu dan spesi | Asumsi |
| 7 | Rembesan di bawah telapak dan pemompaan saat menggali di bawah muka moat | Belum dihitung |
| 8 | ADR-007 masih Proposed | Muka air bisa berubah |
| 9 | Air, jalur, dan bahan di Minecraft | Belum diuji |

Di Minecraft dinding tidak menahan beban. Penghalang tanah berlaku untuk klaim bahwa rancangan ini masuk akal secara teknik.

## 8. Asumsi dan data
1 blok = 1 m. Tanah 19 dan 20,5 kN/m³, batu 23 kN/m³, beban atas 5 kPa, gesekan dasar 0,5 dan antarbatu 0,6, tekanan izin batu 1.000 kPa. Semua patokan adalah usulan proyek; pedoman teknik resmi belum dibaca.

- Skrip: `wall_revision.py`; tes: `test_wall_revision.py`
- [Ketujuh keadaan air](WALL_REVISION_STATES.csv), [bagian yang lebih rendah](WALL_REVISION_HEIGHTS.csv), [penurunan](WALL_REVISION_SETTLEMENT.csv), [longsoran](WALL_REVISION_SLIP.csv), [geometri](WALL_REVISION_GEOMETRY.csv)
