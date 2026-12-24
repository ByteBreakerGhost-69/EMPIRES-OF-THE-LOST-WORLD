# Kawasan penerima air di hilir, dunia Java

Tanggal: 24 Desember 2026. Status: **proposal terpisah, PROPOSED**, menunggu tinjauan pemilik proyek. Dasar: commit `f2fc476`. Reservasi dan batas keluar ditambahkan sesudahnya menurut keputusan pemilik di bagian 2. Data kanonis, batas dunia, dan reservasi 121,0 km² tidak diubah. ADR-007 tetap **PROPOSED / REQUIRES REVISION**.

## 1. Jawaban singkat

Pemilik memutuskan merancang penerima air di selatan, bukan membiarkan air menghilang di tepi dunia.

| Pertanyaan | Jawaban |
|---|---|
| Apakah kapasitasnya cukup untuk banjir dari alternatif D? | **Ya, dalam hitungan.** Seluruh air 168 jam tertampung walau tepi selatan ditutup penuh |
| Apakah muat di dunia Java yang sekarang? | **Ya.** Batas dunia tidak perlu diperluas untuk banjir |
| Alternatif yang disarankan | **Bertingkat:** kanal, telaga, dan dataran banjir, 53,8 km² |
| Apakah penerima juga menampung aliran normal sungai selamanya? | **Tidak.** Pemilik menyetujui 17 m³/detik melewati batas keluar terkendali |
| Apakah dua skenario yang gagal pada alternatif D teratasi? | **Tidak.** Bila pengalihan hulu gagal, sungai di kota meluap dan moat mencapai 63,03 |

## 2. Keputusan pemilik, 24 Desember 2026

| Keputusan | Status |
|---|---|
| Alternatif 3 dicadangkan di dunia Java, 53,8 km² (tepat 53,750) | `PROVISIONAL SOUTHERN FLOOD RECEIVER RESERVATION` |
| Aliran normal terus melewati tepi selatan. Batasnya semula 15, lalu **dinaikkan menjadi 17 m³/detik** | `CONTROLLED EXTERNAL OUTFLOW BOUNDARY` |
| Lahan antara sungai dan penerima, 3,33 km², dicadangkan di dunia Java | `PROVISIONAL SOUTHERN RECEIVER INLET RESERVATION` |
| Pembukaan pembatas di atas 17 m³/detik saat darurat | **Mekanisme darurat yang diusulkan**; bukan izin operasi. Lihat bagian 4 |
| Syarat batas Bedrock | **Ditunda** |

**Yang tidak diputuskan:** alternatif 3 tetap proposal desain. Tanah dan elevasinya belum disurvei. Kegagalan pengalihan hulu, hujan 200 mm dalam 6 jam, dan kegagalan gabungan tetap terbuka.

## 3. Dua jenis air yang berbeda

| | Banjir | Aliran normal |
|---|---|---|
| Jumlah | 78,8 juta m³ dalam 168 jam, sudah termasuk 9,1 aliran normal. Studi sebelumnya mencatat 81,7 dengan tepi selatan Y 62 | 15 m³/detik dari hulu, atau 1,3 juta m³ per hari; 17 m³/detik di batas selatan |
| Sifat | Sekali datang, lalu surut | Tidak pernah berhenti; 473 juta m³ per tahun |
| Penanganan | **Ditampung penerima** | **Lewat batas keluar terkendali di tepi selatan** |

Untuk menguapkan dan meresapkan aliran normal pada 10 mm per hari diperlukan 130 km². Tanah Java yang masih dapat dikembangkan hanya 94,5 km². Jadi penerima **tidak bisa menjadi tujuan akhir** sungai. Laju 10 mm per hari itu asumsi.

Perhitungan ini tidak menganggap air di tepi selatan hilang: yang lewat dicatat terpisah, dan setiap alternatif juga diuji dengan tepi selatan tertutup.

## 4. Batas keluar terkendali

**Tiga debit normal yang berbeda, jangan tertukar:**

| Parameter | Nilai | Tepatnya |
|---|---|---|
| Debit normal Sungai Timur yang masuk dari hulu | **15 m³/detik** | 15,00 |
| Tambahan aliran dari drainase kota | **2 m³/detik** | 1,96: pasokan barat 2,2 dikurangi penguapan |
| Total aliran normal yang tiba di batas selatan | **17 m³/detik** | 16,96 |

Debit puncak badai rancangan tetap **250 m³/detik**, dan uji ekstrem Sungai Y 64 tetap wajib. Keduanya tidak berubah.

![Neraca batas](BOUNDARY-BALANCE.svg)

**Bangunannya, sebagai usulan:** bukaan 30 m², pembatas 17 m³/detik, dan katup satu arah yang menahan air dari luar. **17 adalah debit paling besar, bukan debit yang dipaksakan.** Yang benar-benar keluar mengikuti beda muka air. Muka air di luar tepi dihitung dari hambatan sungai luar sepanjang 10.000 blok (asumsi) dan muka air di ujungnya.

**Saat banjir, 168 jam:**

| Keadaan hilir | Keluar, m³/detik | Diserahkan ke hilir eksternal, juta m³ | Penerima | Moat |
|---|---|---|---|---|
| Normal, Y 62 | 17 | 10,28 | 62,25 | 62,66 |
| Tinggi, Y 62,5 / 63 / 64 | **0** | 0 | 62,28 | 62,66 |
| Bukaan tersumbat 75% | Paling banyak 10,2 | 5,58 | 62,27 | 62,66 |
| Tertutup | 0 | 0 | 62,28 | 62,66 |
| Pembatas gagal terbuka, hilir Y 62 | 36,8 | 20,59 | 62,22 | 62,66 |
| Pembatas dan katup gagal terbuka, hilir Y 64 | **110 masuk dari luar** | 0; 60,31 masuk | 62,85 | 62,66 |

**Aliran normal saja, 15 hari:**

| Keadaan hilir | Keluar pada akhir | Masuk ke penerima pada akhir | Tersimpan, juta m³ |
|---|---|---|---|
| **Normal, Y 62, batas 17** | **17,0** | **0,0** | **0,08** |
| Pembanding: normal, Y 62, batas 15 | 15,0 | 2,0 | 2,58 |
| Sedikit tinggi, Y 62,05 | 17,0 | 0,0 | 0,10 |
| Sedikit tinggi, Y 62,1 | 9,4 | 7,6 | 9,81 |
| Tinggi, Y 62,5 sampai 64 | 0 | 17,0 | 21,94 |
| Tersumbat 75% | 6,8 | 10,1 | 13,12 |
| Tertutup | 0 | 17,0 | 21,94 |

- **Batas 17 menghilangkan penumpukan normal.** Angka 0,08 hanya air awal di sungai yang menyesuaikan diri, lalu berhenti.
- **Syaratnya ketat:** hilir eksternal harus tetap di sekitar **Y 62,05 atau lebih rendah**. Pada Y 62,1 aliran keluar tinggal separuhnya.

![Penumpukan](NORMAL-ACCUMULATION.svg)

**Jangka panjang, penerima mulai kosong:**

| Keadaan tetap, hanya aliran normal | Tanpa resapan | Resapan dan penguapan 5 mm per hari | 10 mm per hari |
|---|---|---|---|
| **Hilir normal, batas 17: sampai Y 63** | **Tidak pernah penuh** | Tidak pernah penuh | Tidak pernah penuh |
| Pembanding, batas 15: sampai Y 63 | 897 hari | Tidak pernah penuh | Tidak pernah penuh |
| Tertutup atau hilir tinggi: sampai Y 63 | **104 hari** | 127 hari | 163 hari |
| Tertutup atau hilir tinggi: sampai Y 64 | 140 hari | 171 hari | 220 hari |
| Tertutup sesudah banjir yang tertahan penuh: sampai Y 63 | **43 hari** | 53 hari | 68 hari |

- Penerima **tidak bisa menyerap aliran normal terus-menerus**. Bila batas tersumbat atau hilir naik, ia hanya memberi waktu untuk memperbaikinya.
- Batas 17 tidak mengosongkan penerima sesudah banjir. Aliran normal sudah memakai seluruh 17, jadi air simpanan hanya meresap dan menguap.

**Alternatif D dengan batas 17 m³/detik:**

| Skenario | Batas 15 | Batas 17 |
|---|---|---|
| Delapan skenario wajib yang terpenuhi | Tetap terpenuhi | **Tetap terpenuhi** |
| Paling tipis, tampungan luar penuh: penerima / sungai di kota | 63,81 / 63,92 | 63,80 / 63,92 |
| Pengalihan hulu gagal total, moat | 63,04; 47,0 jam di atas 63 | **63,03; 44,8 jam di atas 63. Gagal** |
| Hulu dan jalur timur gagal, moat | 64,56 | **64,56. Gagal** |
| Hujan 200 mm dalam 6 jam, puncak bersamaan, moat | 63,11 | **63,11. Tetap BLOCKER** |

Kenaikan batas menyelesaikan penumpukan normal, **tetapi hampir tidak berpengaruh pada banjir**. Tanpa pembatas, moat pada kegagalan hulu total 62,92.

**Sistem hilir eksternal tidak dirancang.** Yang dicatat hanyalah volume yang diserahkan dan syarat muka airnya.

### Pembukaan darurat: tetap BLOCKER

Dinilai dari simulasi yang sudah ada, tanpa skenario baru. Semuanya saat pengalihan hulu gagal total pada banjir 2.200 m³/detik:

| Keadaan | Moat | Sungai di kota | Kota | Penerima |
|---|---|---|---|---|
| Pembatas dibuka, sampai 71 m³/detik | 62,92 | **65,22; meluap 63 jam** | 12,5% lahan perluasan basah, paling dalam 19 cm. Forbidden City, Imperial City, Inner City, bangunan bernama, dan jalan kanonis tidak terkena air sungai | 62,80; mampu |
| Pembatas gagal dibuka, tetap 17 | **63,03** | 65,22 | Sama; keluaran Jingshan tertutup 44,8 jam | 63,02; mampu |
| Jalur pembuangan tersumbat | **63,10** | 65,22 | Sama; keluaran Jingshan tertutup 54,8 jam | 63,16; mampu |
| Penerima hilir tidak berfungsi | **64,40** | 65,22 | **Seluruh kota terendam, termasuk Forbidden City, 29 bangunan bernama, dan semua jalan kanonis** | Gagal |

- 71 m³/detik adalah **hasil pengujian, bukan kapasitas operasi**.
- **Statusnya BLOCKER** karena dua hal: sungai di kota tetap meluap, dan sistem hilir eksternal yang menerima air itu belum terbukti ada. Moat di bawah Y 63 tidak cukup untuk menutupnya.
- Debit keluar normal tetap 17 m³/detik.

## 5. Letak

![Peta](RECEIVER-MAP.svg)

- Ketiga alternatif berada di lahan yang semula **D2, barat daya**, di dalam batas dunia Java. Tidak ada yang masuk reservasi 121,0 km² atau peta kota.
- **Ambang masuknya, zona A1, dicadangkan tersendiri.** Luas bersihnya 3,33 km²: 1,90 dari zona U4 dan 1,43 dari D2.
- **Tidak berlaku di Bedrock**, karena wilayah itu tidak ada di sana.

| Jenis lahan | Zona | Status |
|---|---|---|
| Tampungan | R1–R4 | Reservasi sementara |
| Koridor pengalihan | J1–J5 | Reservasi sementara |
| Jalur limpasan | L1–L3 | Reservasi sementara |
| **Kawasan penerima hilir** | H1 telaga, H2 dataran, H3 kanal | **Reservasi sementara tersendiri** |
| **Ambang masuk penerima** | A1 | **Reservasi sementara tersendiri** |

## 6. Tiga reservasi sementara

![Tiga reservasi](COMBINED-RESERVATION-MAP.svg)

| Kategori | Zona | Luas bersih tepat, km² | Reservasi |
|---|---|---|---|
| Tampungan | R1–R4 | 109,780 | Pengendalian banjir, tidak berubah |
| Koridor pengalihan | J1–J5 | 5,055 | Pengendalian banjir, tidak berubah |
| Jalur limpasan | L1–L3 | 6,160 | Pengendalian banjir, tidak berubah |
| Penerima hilir | H1 21,600; H2 31,680; H3 0,470 | 53,750 | Penerima banjir selatan |
| **Ambang masuk penerima** | A1 | **3,330** | **Ambang masuk penerima** |
| **Jumlah** | | **178,075** | **Dibulatkan 178,1** |
| Belum dapat dipastikan | U1–U5 | 32,605 | Tidak dicadangkan |
| Masih dapat dikembangkan | D1 24,500; D2 14,820 | 39,320 | Tidak dicadangkan |

- **Tanpa duplikasi.** Setiap petak 50 × 50 blok dihitung satu kali, dan jumlahnya tepat 300 km². Pembulatan dilakukan sesudah penjumlahan. Kanal H3 yang berada di tengah A1 tetap dihitung sebagai H3.
- Sebelum A1 ditambahkan, kedua reservasi berjumlah tepat 174,745 km², dibulatkan **174,7, bukan 174,8.** Angka 174,8 muncul bila 121,0 dan 53,8 yang sudah dibulatkan dijumlahkan.
- Ketiga reservasi mencakup 71,2% tanah Java di luar peta kota.
- **Permukiman:** rencana 24–36 tetap utuh. Penempatan final ditunda di 210,68 km². Tersisa 39,32 km² untuk calon lokasi.
- Tanah dan elevasinya **belum diverifikasi** di zona mana pun.

Tabel: [penggunaan lahan](COMBINED_LAND_USE.csv), [total](COMBINED_TOTALS.csv), [zona penerima](SOUTHERN_RESERVATION_ZONES.csv), dan [potensi benturan](SETTLEMENT_CONFLICTS.csv).

## 7. Tiga alternatif

| | 1. Dataran banjir buatan | 2. Telaga retensi besar | **3. Bertingkat** |
|---|---|---|---|
| Luas | 62,7 km² | 40,0 km² | **53,8 km²** |
| Muka awal | Tanah Y 61 dan 60,5 | Air Y 60, dasar 57 | **Telaga Y 60, dasar 57; dataran Y 60,25** |
| Ambang masuk | Y 62,1 | Y 62,1 | **Y 62,1; dataran 62,35** |
| Kapasitas sampai Y 63, juta m³ | 141,1 | 120,0 | **151,9** |
| Kapasitas sampai Y 64, juta m³ | 203,8 | 160,0 | **205,2** |
| Debit masuk tertinggi, m³/detik | 181 | 181 | **176** |
| Debit keluar tertinggi tanpa pembatas, m³/detik | 32 | 32 | **37** |
| Tersimpan sesudah 168 jam, juta m³ | 74,0 | 69,4 | **68,7** |
| Sama, tepi selatan tertutup | 91,7 | 87,3 | **88,9** |
| Muka tertinggi dalam 15 hari | 62,13 | 62,07 | **62,22** |
| Waktu pengisian sampai 95% | 268 jam | 266 jam | **111 jam untuk telaga; dataran masih naik pada hari ke-15** |
| Pengosongan lewat sungai | Tidak mengalir; airnya di bawah lubang keluar | Tidak mengalir | **12 hari sampai setinggi sungai** |
| Pengosongan sampai awal, 5 / 10 / 20 mm per hari | 276 / 138 / 69 hari | 337 / 168 / 84 hari | **413 / 208 / 105 hari** |
| Galian bila tanahnya ternyata Y 64, juta blok | 204 | 280 | **273** |
| Sisa lahan yang dapat dikembangkan | 31,8 km² | 54,5 km² | **40,8 km²** |

- **Simpanan tetap di bawah tanah sekitar, Y 64**, jadi tanggul yang jebol tidak membanjiri lahan di sebelahnya.
- Air di bawah Y 62,02 tidak bisa mengalir kembali ke sungai. Ia hanya meresap dan menguap.
- Kanal pembagi alternatif 3 selebar 81. Itu setara sungai utama; standar kanal proyek hanya 5–13.

![Penampang](RECEIVER-SECTIONS.svg)

![Lima belas hari](RECEIVER-HYDROGRAPH.svg)

## 8. Uji kegagalan

![Perbandingan](RECEIVER-COMPARISON.svg)

Perbandingan ini memakai bukaan tanpa pembatas, agar ketiga alternatif setara. Hasil alternatif 3 dengan batas 17 m³/detik ada di bagian 4.

**Penerimanya sendiri bertahan di bawah Y 64 pada kelima belas keadaan, di ketiga alternatif.** Yang gagal adalah kota, karena sungai di hulu:

| Alternatif 3 | Penerima | Moat | Sungai di kota | Seluruh sistem |
|---|---|---|---|---|
| Berfungsi normal | 62,22 | 62,66 | 63,23 | Terpenuhi |
| Kapasitas tersisa 75% / 50% | 62,27 / 62,33 | 62,66 | 63,24 / 63,25 | Terpenuhi |
| Sudah terisi sampai Y 62 / Y 63 | 62,79 / 63,22 | 62,66 / 62,68 | 63,27 / 63,57 | Terpenuhi |
| Satu saluran masuk utama tersumbat | 62,14 | 62,66 | 63,26 | Terpenuhi |
| Semua saluran masuk tersumbat | 60,48 | 62,67 | 63,76 | Terpenuhi, sisa 24 cm |
| Saluran keluar tersumbat | 62,28 | 62,66 | 63,24 | Terpenuhi |
| Kanal dan telaga gagal bersamaan | 61,77 | 62,67 | 63,33 | Terpenuhi |
| Kapasitas 50% dan saluran keluar tersumbat | 62,98 | 62,66 | 63,25 | Terpenuhi |
| Banjir surut dua kali lebih lambat | 63,01 | 62,66 | 63,23 | Terpenuhi |
| Tanah penerima 1 blok lebih tinggi | 62,35 | 62,66 | 63,23 | Terpenuhi |
| Kota sudah basah | 62,23 | 62,93 | 63,31 | Terpenuhi, sisa 7 cm |
| **Pengalihan hulu gagal** | 62,80 | 62,92 | **65,22** | **Sungai di kota meluap 63,3 jam** |
| **Hulu dan jalur timur gagal** | 63,30 | **64,56** | **67,33** | **Seluruh kota terendam** |
| **Pengalihan hulu gagal, saluran keluar tersumbat** | 63,16 | **63,10** | **65,22** | **Moat di atas 63 selama 54,8 jam** |
| **Tampungan D penuh, penerima terisi sampai Y 62** | **64,17** | **64,05** | **64,17** | **Penerima terlalu kecil untuk keadaan ini** |

**Saat semua saluran masuk tersumbat, yang menyelamatkan kota adalah retensi hulu**, bukan penerima: bendung menahan lebih banyak air di utara.

## 9. Koreksi terhadap studi sebelumnya

Studi pengalihan mengandaikan muka air Y 62 di tepi selatan, apa pun debitnya. Andaian itu diam-diam membuang air tanpa batas. Tanpa andaian itu:

| Tepi selatan hanya dilewati aliran normal | Moat | Sungai di kota |
|---|---|---|
| Alternatif D bekerja, tanpa penerima | 62,67 | 63,76 |
| **Pengalihan hulu gagal, tanpa penerima** | **64,40** | 65,22 |
| Pengalihan hulu gagal, dengan penerima bertingkat | **62,92** | 65,22 |

Jadi angka lama 62,88 untuk kegagalan hulu **hanya berlaku bila ada penerima yang nyata**. Penerima ini menggantikan andaian tersebut dengan hasil hampir sama. Hasil lama tetap tersimpan.

## 10. Rekomendasi: alternatif 3, bertingkat

1. **Tidak bergantung pada satu bagian.** Bila kanal dan telaga gagal bersamaan, dataran masih menerima air (sungai di kota 63,33). Pada alternatif 1 dan 2, kegagalan serupa menghentikan penerimaan (63,76).
2. **Kapasitas terbesar**, 205,2 juta m³, dengan lahan 9 km² lebih kecil daripada alternatif 1.
3. **Telaga terisi lebih dulu.** Pada banjir ini dataran hanya terendam sekitar 1 blok, jadi sebagian besar waktunya bisa menjadi padang.
4. Alternatif 2 paling hemat lahan, tetapi moat naik ke 63,03 saat pengalihan hulu gagal.

**Seberapa cukup?** Sesudah banjir dengan tepi selatan tertutup, 88,9 juta m³ mengisi 59% kapasitas sampai Y 63. Penerima **tidak cukup** bila tampungan D sudah penuh dan penerima sendiri sudah terisi.

## 11. Dampak

| Bagian | Dampak |
|---|---|
| Reservasi 121,0 km² | Tidak bertumpang tindih dan tidak berubah |
| Pelimpah telaga R4 (L3) | Dalam hitungan ini diarahkan ke ujung sungai, bukan langsung ke tepi selatan |
| Permukiman Java | Rencana 24–36 tetap utuh. Penempatan final di 53,8 km² ini ikut ditunda; tersisa 40,8 km² |
| Sungai Timur | Ujung sungai naik ke 62,22 saat banjir. Moat berubah paling banyak 3 cm pada kasus yang terpenuhi |
| Alternatif D | Kesepuluh skenario wajib diuji ulang: **8 dari 10 tetap terpenuhi**. Yang paling berkurang cadangannya adalah tampungan luar penuh: sungai 63,92 dengan batas 17 m³/detik, dari 63,67 |
| Bangunan, jalan, koordinat kanonis | Tidak ada yang tersentuh |

## 12. Perluasan batas dunia

**Untuk banjir, tidak diperlukan dan tidak diusulkan.** Hanya bila aliran normal juga harus berakhir di dalam dunia, diperlukan sekitar 130 km² danau, lebih luas daripada lahan yang tersisa. Itu tidak disarankan. Melewatkan aliran normal, 17 m³/detik, lewat batas keluar terkendali jauh lebih masuk akal.

## 13. Yang belum bisa dibuktikan

- **Ketinggian dan jenis tanah di D2.** Belum disurvei. Tanah kosong di Y 60 sampai 60,25 berada di batas bawah rentang kanonis Y 60–68.
- **Muka air tanah.** Telaga dengan muka normal Y 60 berada di atas acuan muka air tanah Y 58. Ia bisa menyusut bila tidak dipasok.
- **Laju resapan dan penguapan**, jadi lama pengosongan hanya kisaran.
- Muka air Y 62 tepat di luar tepi selatan tetap andaian. Pada uji Y 64, 60 juta m³ masuk dari luar tepi itu; penerima naik ke 62,89 dan batas tetap terjaga.
- Gerusan, lumpur, dan perilaku air di Minecraft. Tidak ada yang dibangun.

**Asumsi rancangan, bukan fakta sejarah:** semua letak, ukuran, dan ketinggian di dokumen ini.

## 14. Yang diputuskan pemilik

Tidak ada yang mendesak. Menurut arahan pemilik, pekerjaan ini masuk **BACKLOG** sampai Forbidden City membutuhkannya. Yang masih terbuka: izin operasi pembukaan darurat, survei tanah, sistem hilir eksternal, dan syarat batas Bedrock (ditunda).

## 15. Data

113 simulasi: 66 untuk penerima dan 47 untuk batas keluar, termasuk 16 pembanding dengan batas 15. Selisih neraca seluruh domain paling besar 1 per 10 juta, kecuali satu kasus aliran normal (hilir Y 62,05) dengan 2 per 10 juta, atau 5 m³ dari 23 juta m³. Hitungan kedua dengan rumus sendiri memberi muka air dalam 1 cm pada dua belas kasus penerima, dan dalam 5 cm pada enam kasus batas keluar.

[Skenario](RECEIVER_SCENARIOS.csv), [neraca](RECEIVER_BALANCE.csv), [alternatif](RECEIVER_ALTERNATIVES.csv), [lahan](RECEIVER_LAND.csv), [pengaruh pada alternatif D](EFFECT_ON_CONCEPT_D.csv), [pengosongan](EMPTYING.csv), [lima belas hari](RECEIVER_HYDROGRAPH.csv), [hitungan kedua](SECOND_RECEIVER.csv), [batas keluar](BOUNDARY_SCENARIOS.csv), [neraca batas](BOUNDARY_BALANCE.csv), [batas pada alternatif D](BOUNDARY_ON_CONCEPT_D.csv), [bagian aliran normal](NORMAL_FLOW_PARTS.csv), [jangka panjang](NORMAL_FLOW_LONG_RUN.csv), [120 hari](NORMAL_FLOW_120_DAYS.csv), [hitungan kedua batas](SECOND_BOUNDARY.csv), dan [cara menjalankan](README.md).
