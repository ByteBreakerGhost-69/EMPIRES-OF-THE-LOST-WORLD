# Debit Sungai Timur: keputusan, gelombang banjir, dan luapan

Tanggal: 24 Desember 2026. ADR-007 tetap **Proposed** dan **REQUIRES REVISION**. Rancangan yang diuji: [Sistem C revisi 1](../SYSTEM_C_REVISION_1/REVISION-REPORT.md).

> **Sesudah laporan ini**, pengalihan di luar peta dipelajari tersendiri: [pengalihan banjir ekstrem](../EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md). Angka di bawah tidak diubah.

## 1. Keputusan pemilik

| Parameter | Nilai |
|---|---|
| Debit normal | **15 m³/detik** |
| Debit puncak badai rancangan | **250 m³/detik** |
| Uji sensitivitas | 150 dan 75 m³/detik |
| Kapasitas nominal palung kanonis | Sekitar 306 m³/detik; diuji juga 231 dan 365 |
| Uji ekstrem Sungai Y 64 | **Tetap wajib**, terpisah dari studi ini |

Debit normal dan debit puncak adalah dua parameter yang berbeda. Koordinat, lebar 31, dasar Y 56, dan muka air Y 62 sungai kanonis tidak berubah.

## 2. Hasil singkat

![Hasil](RIVER-RESULTS.svg)

- **Badai rancangan terjaga:** moat 62,55, dan 62,66 pada badai kedua.
- **Hujan 200 mm dalam 6 jam tetap BLOCKER.** Hasilnya bergantung pada waktu datangnya puncak sungai: 62,64 bila datang 6 jam sesudah puncak hujan, tetapi **63,11** bila bersamaan.
- **Pada kapasitas nominal tidak ada luapan.** Pada kapasitas rendah 231, sungai meluap 4 sampai 6 jam di ujung utara.
- **Banjir seperti 1939 tidak bisa ditampung.** Proyek mengandaikan sebagian besar airnya dialihkan di luar peta. Bila pengandaian itu salah, kota terendam.

## 3. Dasar angkanya

| Fakta | Nilai | Sumber |
|---|---|---|
| Aliran rata-rata daerah aliran Beiyun, 6.166 km² | 4,8 × 10⁸ m³ per tahun, atau 15 m³/detik | Studi 2015 di jurnal 环境科学学报 [1] |
| Puncak banjir terbesar yang terukur di Tongzhou | **2.200 m³/detik, 27 Juli 1939** | Studi curah hujan dan banjir Tongzhou, data 1919–2012 [2] |
| Daerah aliran di stasiun Tongzhou | 2.815 km² | [2] |

Kedua sumber dibaca langsung. **Batasnya:** keduanya data modern, bukan 1790. Sungai Timur adalah sungai rancangan proyek, bukan rekonstruksi Sungai Beiyun atau Wenyu. Nilai 15 dan 250 adalah keputusan proyek, bukan fakta sejarah.

## 4. Gelombang banjir

![Gelombang](HYDROGRAPH.svg)

**Semua bentuk ini asumsi proyek:**

| Fase | Asumsi |
|---|---|
| Kenaikan | Halus dari 15 ke 250, selama 12 jam pada hujan 24 jam dan 6 jam pada hujan 6 jam |
| Puncak | 2 jam; datang 6 jam sesudah puncak hujan |
| Penurunan | Eksponensial dengan tetapan 24 jam; di bawah 99 m³/detik sekitar 25 jam sesudah puncak |

Waktu datang 0 dan 12 jam, serta penurunan dua kali lebih lambat, juga diuji.

**Modelnya.** Sungai menjadi 18 ruas sepanjang 500 blok yang punya tampungan sendiri dan dihitung bersama jaringan kota. Air yang melewati tepi Y 64 mengalir ke barat di atas tanah kota, atau ke timur meninggalkan peta. Muka air di hilir peta Y 62.

## 5. Kecocokan dengan hasil lama

| Debit tetap 250 | Tercatat | Model baru |
|---|---|---|
| 200 mm dalam 24 jam | 62,66 | **62,66** |
| Badai kedua | 62,90 | **62,90** |
| 200 mm dalam 6 jam | 63,11 | **63,11** |

**Hasil lama tidak diubah.** Gelombang memberi angka lebih rendah pada hujan 24 jam (62,55 dan 62,66), karena debitnya hanya sebentar di puncak.

Pemecah kedua dengan rumus sendiri memberi 62,57, 62,68, dan 62,60 untuk kasus 24 jam, dalam 2 cm. Untuk hujan 6 jam ia **5 sampai 6 cm lebih tinggi** (63,16 dibanding 63,11), karena air hujannya masuk saluran tanpa tertunda di tanah. Keduanya sama-sama melewati batas.

## 6. Hasil sensitivitas

| Muka moat | 24 jam | Badai kedua | 6 jam, puncak 6 jam sesudahnya | **6 jam, puncak bersamaan** |
|---|---|---|---|---|
| **Puncak 250, kapasitas 306** | **62,55** | **62,66** | **62,64** | **63,11** |
| Kapasitas 231 | 62,59 | 62,75 | 62,74 | **63,17** |
| Kapasitas 365 | 62,52 | 62,59 | 62,57 | 63,00, tepat di batas |
| Puncak 150 | 62,41 | 62,42 | 62,63 | 62,90 |
| Puncak 75 | 62,30 | 62,30 | 62,63 | 62,74 |

| Keadaan lain, puncak 250 | Moat |
|---|---|
| 24 jam, puncak bersamaan / 12 jam sesudahnya | 62,64 / 62,37 |
| 24 jam, sungai surut dua kali lebih lambat | 62,55 |
| 300 mm dalam 24 jam | 62,68 |
| Hilir peta Y 63: 24 jam / 6 jam | 62,69 / **63,12** |
| 6 jam bersamaan, padang masih berisi | **63,13**; **63,20** pada kapasitas 231 |

## 7. Luapan

![Letak luapan](OVERFLOW-MAP.svg)

| Kasus, puncak 250 | Lama | Ruas, Z lokal | Ke timur, keluar peta | Tanah barat yang basah |
|---|---|---|---|---|
| Kapasitas 306 | 0 | – | 0 | – |
| Kapasitas 231, 24 jam | 5,3 jam | 500–1000 | 0,14 juta m³ | 9,5 ha, 3 cm |
| Kapasitas 231, 6 jam bersamaan | 4,8 jam | 500–1500 | 0,26 | 37,5 ha, 5 cm |
| Kapasitas 306, hilir Y 63 | 4,0 jam | 500–1000 | 0,03 | – |
| Kapasitas 231, hilir Y 63 | 14,3 jam | 500–2000 | 1,57 | 45 ha, 6 cm |
| Sama, lahan timur tidak menampung air | 14,8 jam | 500–4000 | 0 | 102 ha, 13 cm |

- **Luapan mulai di ujung utara**, tempat muka sungai paling tinggi.
- **Jalur barat:** ladang di sekitar kanal irigasi dan petak timur, lalu kembali ke sungai saat surut. Tidak ada bangunan bernama yang terkena.
- **Jalur timur:** tidak ada bangunan bernama di sebelah timur sungai. Air dianggap pergi bebas ke luar peta. **Itu syarat batas, bukan jalur yang sudah dirancang.**

## 8. Banjir ekstrem 2.200 dan batas sistem

![Batas sistem](SYSTEM-BOUNDARY.svg)

**Palung proyek tidak menampung 2.200 m³/detik.** Hanya 250 yang masuk peta. Kelebihannya, sampai 1.950 m³/detik, dianggap melimpah dan dialihkan di hulu, di luar batas model.

| Dalam 120 jam, juta m³ | |
|---|---|
| Banjir alami di hulu | 255,3 |
| **Dialihkan di luar peta** | **175,7** |
| Masuk peta di utara | 79,5 |
| Hujan, pasokan | 5,9 dan 1,0 |
| Keluar peta di selatan | 83,1 |
| Tertinggal di kota, padang, dan tanah; menguap | 3,1 dan 0,1 |
| Selisih | 0,0 |

| Kasus | Moat | Sungai tertinggi | Akibat |
|---|---|---|---|
| 250 masuk peta, kapasitas 306 | 62,62 | 63,50 | Tidak ada luapan |
| 250 masuk peta, kapasitas 231 | 62,64 | 64,06 | Meluap **66 jam**, 2,2 juta m³ ke timur |
| Pengalihan gagal, seluruh 2.200 masuk peta | 62,67 | 65,22 | **130,5 juta m³ harus pergi lewat tepi timur** |
| Pengalihan gagal, dan lahan di timur tidak menampung air | **65,04** | Tidak bermakna | **Seluruh kota terendam, sampai 1,6 blok** |

**Angka 62,67 pada pengalihan yang gagal tidak boleh dibaca sebagai aman.** Kota hanya selamat karena model membiarkan 130 juta m³ pergi ke timur tanpa hambatan. Baris terakhir adalah batas atasnya: model tidak dirancang untuk muka air setinggi itu, dan lantai Y 65 pun ikut terendam.

## 9. Kegagalan komponen

| Kegagalan, puncak 250 | 24 jam | 6 jam bersamaan | Uji Sungai Y 64 |
|---|---|---|---|
| Tanpa kegagalan | 62,55 | **63,11** | 62,69 dan **63,18** |
| Satu bukaan W21 macet, tanpa cadangan | 62,63 | **63,11** | **64,00** |
| Satu bukaan W17 macet, tanpa cadangan | 62,66 | – | **64,00** |
| Sambungan X2 tersumbat penuh | 62,97 | – | **63,50** |
| Lengan utara tersumbat penuh | 62,74 | **63,26** | **63,13** |
| Kedua petak utara gagal | 62,79 | **63,33** | **63,27** |
| Satu jalur selatan gagal | 62,58 | **63,13** | 62,71 |
| Kelima mulut sungai tertutup | 62,69; **63,32** pada badai kedua | **63,18** (puncak 6 jam sesudahnya) | – |

Dengan puncak 250, katup yang macet jauh lebih ringan, karena sungai di W21 hanya mencapai 62,76. **Itu tidak menghapus blocker katup:** uji Y 64 tetap menghasilkan 64,00.

## 10. Saluran pengosongan dan Jingshan

| Sesudah badai | Padang selatan | Petak timur dan barat | Lewat W24 / W27 / W28 |
|---|---|---|---|
| Rancangan 24 jam | Paling tinggi 60,68 | 61,26 | **Tidak mengalir**; airnya di bawah ambang 62,02 |
| Kedua, kapasitas 306 | Ke 62,1 pada jam ke-51 | Jam ke-94 | Sampai 6,0 / 7,8 / 4,0 m³/detik |
| Kedua, kapasitas 231 | Jam ke-60 | Jam ke-104 | 11,0 / 8,5 / 4,3 |
| Kedua, tanpa W28 | Jam ke-51 | Barat **tertahan di 62,68** | 6,0 / 5,7 / 0 |

- **Sesudah badai rancangan, 2,3 juta m³ tertinggal di padang dan harus meresap.** W24, W27, dan W28 baru berguna pada badai yang lebih berat.
- **Syarat W27 terpenuhi pada debit normal 15:** muka sungai di mulutnya 62,01, jauh di bawah batas 99 m³/detik. Selama gelombang banjir, W27 menunggu.
- **Jingshan:** keluaran Y 63 terhalang 2,1 jam pada hujan 6 jam yang bersamaan, 4,4 jam pada kasus terberat dengan mulut sungai yang bekerja, dan 26,7 jam bila kelima mulut tertutup pada badai kedua. Air saluran kaki naik sampai 63,32, di bawah tepi Y 64. Halaman Shouhuang tidak tergenang, dengan syarat kedua saluran tertutupnya dibangun.
- **Kedua dinding:** muka moat tertinggi di studi ini, 63,33 pada puncak 250, berada di dalam rentang yang sudah diuji sampai Y 64. Penurunan dan survei tanah tetap BLOCKER.

## 11. Yang masih terbuka

| Hal | Status |
|---|---|
| 200 mm dalam 6 jam | **BLOCKER** |
| Badai kedua, pada uji Y 64 (63,34) dan pada hujan 6 jam (63,13) | **BLOCKER** |
| Redundansi katup sungai | **BLOCKER** |
| Pengalihan di luar peta dan daya tampung lahan timur | **BLOCKER**; hanya diandaikan |
| Kapasitas palung sebenarnya, 231 sampai 365 | Belum pasti; ditentukan kekasaran |
| Muka air di hilir peta | Diandaikan tetap Y 62; pada Y 63 sungai mulai meluap |
| Selang waktu antara puncak hujan dan puncak sungai | Asumsi, dan **menentukan** hasil hujan 6 jam |
| Perilaku air di Minecraft | Belum diuji |

**Mungkin membantu, belum diuji:** bagian tepi timur yang direndahkan di ujung utara, atau tepi barat yang ditinggikan 1 blok. Keduanya memerlukan persetujuan tersendiri.

## 12. Data
66 simulasi. Neraca air menutup di semuanya, dengan selisih di bawah 1 per 10 miliar. **Itu bukan bukti keamanan.**

[Skenario](RIVER_SCENARIOS.csv), [neraca seluruh domain](WATER_BALANCE.csv), [luapan](OVERFLOW.csv), [pengosongan](EMPTYING.csv), [Jingshan](JINGSHAN_OUTLET.csv), [gelombang](HYDROGRAPHS.csv), [muka sungai](RIVER_LEVELS.csv), dan [pemecah kedua](SECOND_SOLVER.csv). Uji Y 64: [`REVISION_SCENARIOS.csv`](../SYSTEM_C_REVISION_1/REVISION_SCENARIOS.csv).

1. 北运河水系主要污染物通量特征研究, 环境科学学报 35(7), 2015: https://html.rhhz.net/hjkxxb/html/20140828003.htm
2. Studi curah hujan dan banjir Tongzhou, Atlantis Press: https://www.atlantis-press.com/article/25863163.pdf
