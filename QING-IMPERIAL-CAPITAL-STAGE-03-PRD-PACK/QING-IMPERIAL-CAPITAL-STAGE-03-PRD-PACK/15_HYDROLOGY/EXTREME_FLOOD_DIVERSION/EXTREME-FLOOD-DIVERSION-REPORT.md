# Pengalihan banjir ekstrem Sungai Timur dan batas luar peta

Tanggal: 24 Desember 2026. Status: **PROPOSED**. ADR-007 tetap **Proposed** dan **REQUIRES REVISION**. Dasar: commit `1905bfb`, [laporan debit Sungai Timur](../EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md). Data kanonis, bangunan, dan ADR yang sudah diterima tidak diubah.

> **Sesudah laporan ini:** angka di bawah mengandaikan tepi selatan selalu Y 62, jadi air bisa keluar tanpa batas. [Proposal penerima hilir](../SOUTHERN_RECEIVER/SOUTHERN-RECEIVER-PROPOSAL.md) menggantikan andaian itu. Tanpa penerima, kegagalan hulu total menaikkan moat ke 64,40, bukan 62,88. Hasil di bawah tetap tersimpan.

## 1. Jawaban singkat

| Pertanyaan | Jawaban |
|---|---|
| Apakah banjir 2.200 m³/detik punya jalur pengalihan yang masuk akal? | **Ya, sebagai usulan.** Alternatif D: bendung tanpa pintu di utara peta, retensi hulu, lalu dataran banjir timur |
| Apakah ada tempat yang menerima airnya? | **Ya di atas kertas, dengan syarat.** Diperlukan 110 km² tanah rendah di luar peta. Tanah itu diandaikan, belum disurvei |
| Apakah ada penerima akhir di hilir? | **Tidak ada dalam data proyek.** Air sungai keluar di tepi selatan dunia Java, dan tujuan sesudahnya tidak tercatat |
| Apakah sistem aman pada semua kegagalan? | **Tidak.** Dua dari sepuluh skenario wajib tidak teratasi |

**Kesimpulan: ada rekomendasi rancangan, tetapi belum ada solusi yang terbukti memadai.** Bagian pengalihan di BLOCKER 7 tetap terbuka.

## 2. Temuan tentang batas peta

Yang selama ini disebut "peta" hanyalah batas dunia **Bedrock**. Data kanonis juga mencatat batas dunia **Java** yang lebih besar.

| Batas kanonis | Lokal X | Lokal Z | Luas |
|---|---|---|---|
| Bedrock, dipakai studi sebelumnya | 0–5000 | 0–10000 | 50 km² |
| Java | −2500–7500 | −10000–20000 | 300 km² |

- Di dunia Java ada 250 km² dataran rendah di luar peta kota. Semua usulan di laporan ini berada di sana.
- **Di dunia Bedrock wilayah itu tidak ada.** Pengalihan hanya bisa menjadi syarat batas di sana.
- Tidak ada situs, jalan, atau perairan Qing kanonis di luar peta. Namun versi Java merencanakan 24–36 permukiman kecil yang belum punya koordinat.

## 3. Peta pengalihan

![Peta pengalihan](DIVERSION-MAP.svg)

## 4. Berapa banyak air yang harus dialihkan

Gelombang yang diandaikan: dasar 15, naik 12 jam, puncak 2.200 selama 2 jam, lalu surut dengan tetapan 24 jam.

- Di atas 250 m³/detik ada **175,7 juta m³ selama 65 jam**, dengan debit paling besar **1.950 m³/detik**.
- Tampungan yang diperlukan bergantung pada debit yang bisa terus dibuang:

| Dibuang terus-menerus, m³/detik | 0 | 250 | 500 | 1.000 | 1.500 | 1.950 |
|---|---|---|---|---|---|---|
| Tampungan yang diperlukan, juta m³ | 175,7 | 126,6 | 90,1 | 40,1 | 11,4 | 0 |

![Hidrograf](HYDROGRAPH.svg)

## 5. Bagaimana dihitung

Kota, sungai, dan wilayah luar dihitung sebagai **satu jaringan dengan satu neraca air**. Air yang keluar dari peta tidak hilang: ia masuk retensi, dataran, telaga, kanal, atau sungai hilir. Air baru dicatat keluar di tepi selatan dunia Java, tempat muka air diandaikan Y 62.

- 66 simulasi. Selisih neraca di semuanya di bawah 1 per 10 miliar.
- **Hitungan kedua** dengan rumus sendiri memberi muka air dalam 4 cm pada tujuh kasus. Debit yang masuk peta 4 sampai 6% lebih tinggi, jadi masih jauh di bawah 250.
- Sel 50 blok dan langkah waktu setengah memberi hasil yang sama untuk kasus dasar. Pada kegagalan hulu, sel halus memberi moat 62,79, 9 cm lebih rendah daripada angka yang dipakai.
- **Dibanding studi sebelumnya:** bila semua 2.200 masuk peta, muka sungai tetap 65,22. Volume ke timur naik dari 130,5 menjadi 156,8 juta m³ karena dihitung 168 jam, bukan 42. Moat naik dari 62,67 ke 62,88 karena sungai hilir sekarang punya hambatan. Hasil lama tidak diganti.
- Semua bangunan pengalih tidak punya pintu, jadi tidak ada katup baru yang bisa macet.

## 6. Empat alternatif

| | A. Dataran timur dan telaga | B. Kanal besar ke selatan | C. Retensi di hulu | **D. Bertingkat** |
|---|---|---|---|---|
| Debit yang dialihkan, m³/detik | 1.987 | 1.992 | 1.996 | **2.006** |
| Volume yang dialihkan, juta m³ | 191,6 | 193,7 | 190,5 | **194,4** |
| Lama pengalihan | 77 jam | 77 jam | 71 jam | **77 jam** |
| Ambang masuk | Y 63,2 | Y 63,2 | Y 63,2 | **Y 63,2, lalu 63,5** |
| Tanah atau dasar | Y 61,5–60 | Y 57 | Y 60,5 | **Y 61,5–60** |
| Muka air luar tertinggi | 63,72 | 63,49 | 63,79 | **63,24** |
| Daya tampung sampai Y 64, juta m³ | 165,4 | Hampir tidak ada | 215,6 | **381,0** |
| Tertahan di luar peta sesudah 168 jam | 87,4 | 0 | 178,0 | **203,8** |
| Keluar di tepi selatan, juta m³ | 186,3 | **265,8** | 106,3 | **81,7** |
| Lahan | 48 km² | 9 km² | 62 km² | **110 km²** |
| Galian bila tanahnya ternyata Y 64, juta blok | 165 | 63 | 216 | **381** |
| Skenario wajib yang teratasi | 4 dari 10 | 4 dari 10 | 6 dari 10 | **8 dari 10** |

**Tujuan akhir air:**
- **A:** sebagian tinggal di dataran, sebagian besar melimpah ke tepi selatan dengan debit sampai 471 m³/detik.
- **B:** seluruhnya dikirim ke tepi selatan dengan debit sampai 1.982 m³/detik. Kanalnya selebar 380, padahal standar proyek untuk kanal 5–13. **Tanpa penerima di hilir, B hanya memindahkan banjir.**
- **C:** ditahan di utara, lalu kembali ke sungai perlahan.
- **D:** ditahan di utara dan timur. Yang keluar di selatan hanya aliran sungai, paling besar 214 m³/detik.

## 7. Uji kegagalan

![Perbandingan](COMPARISON.svg)

**Alternatif D:**

| Kegagalan | Moat | Sungai di peta | Masuk peta, m³/detik | Hasil |
|---|---|---|---|---|
| Pengalihan bekerja | 62,64 | 63,22 | 196 | Terpenuhi |
| Kapasitas pengalihan 75% | 62,64 | 63,29 | 204 | Terpenuhi |
| Kapasitas pengalihan 50% | 62,64 | 63,42 | 217 | Terpenuhi |
| **Pengalihan hulu gagal total** | 62,88 | **65,22** | 2.201 | **Sungai meluap 62,5 jam** |
| Jalur timur tersumbat | 62,64 | 63,29 | 205 | Terpenuhi |
| Tampungan luar sudah penuh sampai Y 63,2 | 62,66 | 63,67 | 218 | Terpenuhi |
| **Hulu dan jalur timur gagal bersamaan** | **64,61** | **67,34** | 2.188 | **Seluruh kota terendam, 81 cm** |
| Kapasitas palung kota 231 | 62,65 | 63,43 | 166 | Terpenuhi |
| Sungai dan hilir di Y 64 | 62,69 | 64,00 | 0 | Terpenuhi, tepat di tepi |
| Kota sudah basah | 62,91 | 63,29 | 188 | Terpenuhi, sisa 9 cm |

**Angka 62,88 pada pengalihan yang gagal tidak boleh dibaca sebagai aman.** Moat bertahan hanya karena 156,8 juta m³ melewati tepi timur dan tertampung di dataran timur. Bila tanah di sana 2 blok lebih tinggi, moat naik ke 64,07 dan seluruh kota di dalam tembok tergenang.

**Uji tambahan untuk D:**

| Keadaan | Moat | Sungai | Hasil |
|---|---|---|---|
| Banjir surut dua kali lebih lambat | 62,64 | 63,22 | Terpenuhi |
| Banjir kedua, tampungan luar masih berisi sampai Y 62 | 62,64 | 63,22 | Terpenuhi |
| Retensi hulu gagal, dataran timur bekerja | 62,64 | 63,57 | Terpenuhi |
| Leher bendung tergerus dua kali lebih besar | 62,64 | 63,51 | Terpenuhi |
| Tanggul utara jebol sampai Y 63 | 62,64 | 63,85 | Terpenuhi |
| Sungai hilir hanya selebar 31 / dilebarkan ke 150 | 62,66 / 62,63 | 63,42 / 63,20 | Terpenuhi |
| Kapasitas 50%, kota basah, palung 231 | 62,99 | 63,71 | Terpenuhi, **sisa 1 cm** |
| **Tanah di luar peta 2 blok lebih tinggi** | 62,64 | **64,20** | **Sungai meluap 27,5 jam** |
| **Tampungan penuh dan jalur timur tersumbat** | 62,66 | **64,12** | **Sungai meluap 91,5 jam; tanggul luar Y 65 terlewati** |
| **Tampungan penuh, kota basah, palung 231** | **63,04** | **64,04** | **Batas moat terlewati 4,7 jam** |
| **Hujan 200 mm dalam 6 jam, puncak bersamaan** | **63,11** | 63,39 | **Batas moat terlewati**; ini BLOCKER 4, dan pengalihan tidak memperbaikinya |

## 8. Rekomendasi rancangan: alternatif D

**Alasannya:**
1. **Tidak bergantung pada satu tempat.** Bila retensi gagal, dataran timur cukup. Bila dataran timur tersumbat, retensi cukup.
2. **Paling sedikit membebani hilir.** Yang keluar di selatan 81,7 juta m³, dibanding 186,3 dan 265,8 pada A dan B.
3. **Air tersimpan di bawah tanah kota.** Dalam keadaan bekerja, muka airnya 63,24, sedangkan tanah kota Y 64. Tanggul retensi yang jebol tidak mengalirkan air ke kota. Itu tidak berlaku bila tampungan sudah penuh (64,23).
4. **Badai rancangan 250 tidak terganggu:** moat 62,56.

**Harganya:** 110 km², atau 44% tanah Java di luar peta kota.

| Bagian | Letak lokal yang diusulkan | Ukuran |
|---|---|---|
| Bendung utara | X 4650–4950, Z −4000 sampai −2000 | Leher tetap 21 × 5; tanggul sisi kota Y 66 |
| Retensi barat | X −2300–4300, Z −9700 sampai −2700 | 46,2 km², ambang Y 63,2 sepanjang 1.050 |
| Retensi timur | X 5200–7400, Z −9700 sampai −2700 | 15,4 km², ambang Y 63,2 sepanjang 450 |
| Dataran timur | X 5200–7400, Z −2500 sampai 9900 | 27,3 km², ambang Y 63,5 sepanjang 1.200 |
| Telaga tenggara | X 5200–7400, Z 10200 sampai 19700 | 20,9 km², pelimpah Y 62 selebar 130 |
| Sungai hilir | Z 9500 sampai 20000 | Lebar 81, dasar Y 56 |
| Tanggul luar | Sekeliling tampungan | Y 65 |

![Penampang](CROSS-SECTIONS.svg)

## 9. Sesudah banjir

- Dua minggu sesudah banjir mulai, 184 juta m³ masih berada di luar peta. Retensi barat turun ke 62,46.
- **Air di bawah lubang keluar Y 62,02 tidak bisa mengalir pergi.** Ia harus meresap dan menguap. Pada laju 5 sampai 20 mm per hari, retensi memerlukan 76 sampai 304 hari. Laju itu asumsi.
- Karena itu, banjir kedua pada musim yang sama harus diperhitungkan. Alternatif D masih bertahan untuk kasus itu.

## 10. Dampak pada kota

![Wilayah terdampak](AFFECTED-MAP.svg)

| Bagian | Pengalihan bekerja | Pengalihan hulu gagal | Hulu dan jalur timur gagal |
|---|---|---|---|
| Kota Terlarang dan Imperial City | Tidak ada air sungai | Tidak ada air sungai | Seluruhnya terendam lebih dari 15 cm |
| Moat | 62,64 | 62,88 | 64,61 |
| Jingshan | Keluaran Y 63 terbuka | Terbuka | Tertutup 87,7 jam. Dinding penahan hanya diuji sampai Y 64 |
| Taman Timur, muka air | 62,63 | 62,88 | 64,61; kompleksnya terendam |
| Inner City dan Outer City | Kering | Kering | Terendam |
| Lahan perluasan | 3,9% basah oleh hujan, 3 cm | 12,6% basah, sampai 19 cm; jalur timur laut di tepi sungai | Terendam |
| Jalan kanonis dengan air di atas 5 cm | 0 | 0 | 32.280 blok, semuanya di atas 30 cm |
| Akses NPC | Tidak terganggu | Jalan kanonis tidak terganggu | **Terputus di seluruh kota** |

- Tidak ada bangunan atau koordinat kanonis yang dipindahkan.
- **Jalan baru ke utara** dari Deshengmen dan Andingmen akan melewati retensi barat. Jalan itu perlu tanggul jalan dan jembatan, dan belum dirancang.
- **Permukiman Java:** rencana 24–36 permukiman tetap utuh. Penempatan finalnya ditunda di kawasan yang berpotensi berbenturan.

## 11. Risiko kegagalan

| Risiko | Akibat | Yang mengurangi | Status |
|---|---|---|---|
| Ambang hulu tersumbat atau rusak seluruhnya | Sungai meluap 62,5 jam | Tiga ambang terpisah, walau di kolam yang sama; dataran timur sebagai cadangan | **Terbuka** |
| Hulu dan jalur timur gagal bersamaan | Seluruh kota terendam | Belum ada | **Terbuka, paling berat** |
| Tanah luar lebih tinggi daripada andaian | Sungai meluap; bersama kegagalan hulu, kota terendam | Survei; medan Java dibuat rendah sejak awal | **Terbuka** |
| Tidak ada penerima di hilir | Muka air selatan bisa naik | Data hilir atau keputusan batas simulasi | **Terbuka** |
| Tampungan masih penuh saat banjir berikutnya | Sungai 63,67; tanggul 65 masih cukup | Daya tampung cadangan | Teratasi bila tidak bersamaan dengan kegagalan lain |
| Tanggul atau leher bendung tergerus | Masuk peta naik ke 226–261 m³/detik | Masih di bawah kapasitas palung nominal | Teratasi dalam model |
| Tanggul retensi jebol | Tidak ada aliran ke kota selama muka air di bawah Y 64 | Muka air simpanan rendah | Teratasi, kecuali saat tampungan penuh |
| Dunia Bedrock | Seluruh pengalihan di luar dunia | Syarat batas 250 m³/detik | **Perlu keputusan** |

## 12. Fakta, asumsi, dan usulan

**Fakta sejarah, dari 清史稿 (dibaca langsung; tanpa angka debit):**
- Pada 1703–1704 pelimpah dan kanal pengalih dibangun di 楊村. Pada 1737 pelimpah di 獨流 mengalirkan air ke cekungan 中塘窪 [1].
- Cekungan 塌河淀 pernah menerima enam kanal pengalih, lalu mengalir ke 七里海 dan ke laut; tercatat pada 1824. Pada 1909 pelimpah sementara dibuat di 通州 [2].

Jadi pola **pelimpah, kanal, dan tanah rendah penampung** dikenal pada zaman Qing. Sebagian contohnya lebih muda daripada 1790.

**Data modern:** puncak 2.200 m³/detik di Tongzhou, 27 Juli 1939 [3].

**Asumsi rancangan:** bentuk gelombang, seluruh letak dan ketinggian di luar peta, kekasaran, muka air Y 62 di tepi selatan, dan laju resapan. **Tidak satu pun berasal dari sumber sejarah.**

**Usulan proyek:** alternatif D beserta ukurannya.

## 13. Yang belum bisa dibuktikan

| Hal | Mengapa |
|---|---|
| Ketinggian tanah di luar peta | Belum ada survei. Data kanonis hanya memberi rentang Y 60–68, jadi andaian Y 60–61,5 sah tetapi tidak pasti |
| Penerima air sesudah tepi selatan dunia Java | Tidak ada laut, sungai besar, atau danau dalam data |
| Cara 2.200 m³/detik sampai di bendung | Palung selebar 31 di hulu tidak menampungnya. Diperlukan tanggul pengarah yang belum dirancang |
| Arah luapan di antara bendung dan kota | Model mengirimnya langsung ke sungai. Kenyataannya bisa menyebar ke dinding utara kota |
| Gerusan, gelombang, sampah, dan umur tanggul | Tidak dimodelkan |
| Perilaku di Minecraft | Tidak ada yang dibangun atau diuji |

## 14. Yang perlu diputuskan pemilik

1. **Lahan:** sudah dijawab pemilik. 110 km² tampungan, ditambah 11,2 km² koridor dan jalur limpasan (jumlah bersih 120,995, dibulatkan 121,0 km²), dicadangkan sementara di dunia Java; lihat [proposal reservasi](../FLOOD_RESERVATION_PROPOSAL/FLOOD-RESERVATION-PROPOSAL.md). Kecocokan tanahnya belum diverifikasi.
2. **Hilir:** apakah penerima di selatan dirancang, atau tepi dunia diterima sebagai batas simulasi.
3. **Bedrock:** apakah pembatasan 250 m³/detik diterima sebagai syarat batas resmi.

Katup ganda W17 dan W21 tidak dirancang di sini, sesuai batas pekerjaan.

## 15. Data

[Skenario](DIVERSION_SCENARIOS.csv), [neraca](DIVERSION_BALANCE.csv), [alternatif](ALTERNATIVES.csv), [kebutuhan tampungan](STORAGE_NEED.csv), [wilayah terdampak](AFFECTED_AREA.csv), [pengosongan](DRAINING.csv), [hidrograf](HYDROGRAPH.csv), dan [hitungan kedua](SECOND_SOLVER.csv). Cara menjalankan: [README](README.md).

1. 清史稿 卷127: https://zh.wikisource.org/wiki/%E6%B8%85%E5%8F%B2%E7%A8%BF/%E5%8D%B7127
2. 清史稿 卷129: https://zh.wikisource.org/wiki/%E6%B8%85%E5%8F%B2%E7%A8%BF/%E5%8D%B7129
3. Studi curah hujan dan banjir Tongzhou, Atlantis Press: https://www.atlantis-press.com/article/25863163.pdf
