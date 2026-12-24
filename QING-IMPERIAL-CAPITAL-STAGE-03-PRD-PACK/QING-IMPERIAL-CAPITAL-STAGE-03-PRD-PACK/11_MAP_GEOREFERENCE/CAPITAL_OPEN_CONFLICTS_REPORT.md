# Studi Konflik Terbuka Ibu Kota

**Tanggal:** 23 Desember 2026
**Status:** semua jalan, kanal, gerbang, dan letak altar di sini `PROPOSED`. Data kanonis tidak berubah dan tidak ada izin bangun.
**Dasar:** Kandidat C `PROVISIONAL`, batas Z 5483 `PROPOSED`, dan pengarsipan ADR-016/017 `ACCEPTED`.
**Hitung ulang:** `python open_conflicts_study.py`, juga dengan `--theta 2.2`. Tidak ada tumpang tindih yang tak direncanakan pada kedua sudut.

![Usulan jalan, air, dan altar](CAPITAL-ROUTES-AND-WATER-PROPOSED.svg)

## 1. Kesimpulan

Pengarsipan ADR-016/017 menurunkan tabrakan dari 12 menjadi 1. Angka itu hanya menghitung denah yang bertumpuk. Fungsi, akses, dan air masih menyisakan pekerjaan berikut.

| No. | Konflik | Status | Hasil studi |
|---:|---|---|---|
| 1 | Jalan Qianmen melewati Pasar | `PROPOSED` | Bisa: Pasar tetap di tempat dan terbagi dua. Lebar jalan belum diputuskan |
| 2 dan 7 | Akses Xuanwumen dan Chongwenmen | `PROPOSED` | Ada rute ke utara selebar 24 blok, tetapi hanya 4 blok dari parcel lama |
| 3 | Jalan lingkar utara | `PROPOSED` | Ada pengganti di utara Imperial City; 1,9 kali lebih panjang |
| 4 | Jalan ke Meridian Gate lama | `PROPOSED` | Arsipkan; seluruhnya jatuh di halaman Zhengyangmen yang baru |
| 5 | Tembok timur Imperial City | `UNRESOLVED` | Sela hanya 34 blok; perlu memilih batas baru |
| 6 | Temple of Heaven dan Altar of Agriculture | `UNRESOLVED` | Letak perkiraan ditemukan; cadangan sekarang terlalu dangkal |
| 8 | Tebal tembok kota | `UNRESOLVED` | Tiga pilihan dihitung |
| 9 | Air dan drainase | `UNRESOLVED` | Pembuangan bisa disambung; sumber air parit belum ada |
| 10 | Ketinggian dan bawah tanah | `BLOCKED` | Drainase gravitasi tidak mungkin; perlu ADR-004 dan ADR-007 |

## 2. Kandidat C, diperiksa ulang

Perhitungan kedua yang terpisah (bilangan kompleks) memberi hasil sama dengan skrip lama, dengan selisih di bawah 10⁻¹² blok.

| Pemeriksaan | Hasil |
|---|---|
| Dunia = lokal + (21500, −5000) | (2378, 3033) → (23878, −1967) |
| Luas setelah diputar | 1.860.000 blok², sama dengan 1.200 × 1.550 |
| Kotak pembatas istana, 2,5° | X 1744,8–3011,2; Z 2232,6–3833,4 |
| Kotak pembatas dengan parit, 2,5° | X 1640,5–3115,5; Z 2128,3–3937,7 |
| Arah putaran | Shenwumen di barat Wumen, jadi utara istana condong ke barat |
| Jarak minimum 32 blok | 134 pasangan, tidak ada pelanggaran pada kedua sudut |

Status tetap `PROVISIONAL`. Dua hal masih menahannya: sudut poros (ADR-005) dan pembulatan ukuran genap 1.200 × 1.550 (ADR-012).

## 3. Sudut poros

| Ruas | Titik | Kemiringan ke barat | Simpangan terbesar |
|---|---:|---:|---:|
| Seluruh poros | 19 | 2,17° | 6,3 m |
| Dalam istana | 11 | 2,17° | 1,4 m |
| Selatan Wumen | 5 | 2,25° | 4,2 m |
| Utara Shenwumen | 5 | 2,07° | 1,5 m |

Angka 2,5° berasal dari makalah R-010 dan arah desain D-007. Titik kontrol kita sendiri mendukung 2,2°, dan tidak ada ruas yang mencapai 2,5°. Titik kontrolnya bangunan modern, jadi ini bukan bukti langsung kondisi 1790.

| Akibat | 2,2° | 2,5° |
|---|---:|---:|
| Pusat X Zhengyangmen | 2472 | 2485 |
| Pusat X Yongdingmen | 2540 | 2562 |
| Bergeser satu blok setiap | 26 blok | 23 blok |

**Rekomendasi untuk ADR-005: 2,2° untuk istana dan poros upacara; jalan kota lain tetap lurus mata angin.** Ini belum diputuskan. Selisihnya paling besar 22 blok, sehingga perlu dipilih sebelum gerbang selatan digambar.

## 4. Konflik satu per satu

### 4.1 Jalan Qianmen dan Pasar
Parcel Pasar berada di X 1900–3101, Z 5700–6401. Poros melewatinya dari X 2494 ke X 2525 (2,5°).

| Lebar jalan | Luas Pasar yang terpakai | Sisa barat | Sisa timur |
|---:|---:|---:|---:|
| 41 | 3,4% | 574–605 | 555–586 |
| 48 | 4,0% | 570–601 | 552–583 |
| 64 | 5,3% | 562–593 | 544–575 |

Pasar tidak perlu dipindahkan. Kedua sisinya masih utuh untuk toko, dan jalan pasar lama (Z 6050) menjadi persimpangan. Yang menghalangi adalah **tiga standar lebar yang bertentangan**:
- `docs/04`: 41 blok
- Stage 03 PRD 02 dan 08: 48–64 blok
- `docs/19`: 17–25 blok

ADR-006 perlu memilih satu. Rekomendasi: 41, karena sudah dipakai di denah.

### 4.2 Gerbang samping dan jalan ke utara
Setelah istana lama diarsipkan, jalur di samping plaza terbuka. Kedua rute berbelok di celah 32 blok antara parcel lama dan tembok selatan.

| Rute, lebar 24 | Titik belok (lokal) | Panjang | Paling sempit |
|---|---|---:|---|
| Barat, dari Xuanwumen | (1466, 5467) → (1621, 5467) → (1621, 3725) → (1285, 3725) → (1285, 1640) | 4.334 | 4 dari Administrasi; 7 dari garis Imperial City; 8 dari Militer |
| Timur, dari Chongwenmen | (3584, 5467) → (3150, 5467) → (3150, 4400) → (4400, 4400) → (4400, 1640) | 5.527 | 4 dari History Hall; 8 dari garis Imperial City |

- **Barat hanya layak bila tembok Imperial City dibangun ke arah dalam.** Tembok 9 blok yang berpusat di garis itu menyisakan 2,5 blok untuk selokan.
- **Timur harus memutar Taman Timur.** Sela taman dan garis Imperial City cuma 20 blok.
- Lurus ke utara dari kedua gerbang tidak mungkin selama parcel Administrasi dan History Hall tetap.

**Gerbang yang belum ada.** Inner City baru punya tiga gerbang di selatan. Proporsi peta memberi letak perkiraan enam lainnya, dengan ketelitian sekitar 110 blok:

| Gerbang | Sisi | Letak lokal |
|---|---|---:|
| Xizhimen | Barat | Z 2147 |
| Fuchengmen | Barat | Z 3548 |
| Dongzhimen | Timur | Z 2099 |
| Chaoyangmen | Timur | Z 3482 |
| Deshengmen | Utara | X 1767 |
| Andingmen | Utara | X 3190 |

Cara yang sama memberi Xuanwumen X 1507 dan Chongwenmen X 3617. Denah memakai 1466 dan 3584; selisihnya masih dalam ketelitian.

### 4.3 Jalan lingkar utara
Jalan lama (Z 3465) menembus Imperial City sepanjang 1.946 blok, termasuk istana. Penggantinya jalan 24 blok di Z 1640 yang menyambung kedua rute di atas. Jarak memutar 7.530 blok, dari 3.880.

- Ruas lama X 600–1325 perlu dipertahankan karena akses distrik Militer (X 1150) bergantung padanya.
- Jalan lingkar barat lama berada di X 560, yaitu **di luar** tembok barat Inner City. Fungsinya perlu ditetapkan ulang.

### 4.4 Jalan ke Meridian Gate lama
`meridian_forecourt_connector` (Z 5399–5462) seluruhnya jatuh di halaman Zhengyangmen dan berakhir di gerbang yang sudah diarsipkan. `south_ceremonial_approach` berjalan sejajar dengan jalan Qianmen dan lebarnya hanya 21.

**Usulan:** arsipkan keduanya lewat ADR baru. ADR-016/017 tidak mencakup catatan jalan, jadi tandanya belum ditambahkan.

### 4.5 Tembok timur Imperial City
Sudut parit berada di X 3115,5 dan Taman Timur mulai di X 3150. Tembok 9 blok di tengahnya menyisakan 12,7 blok di tiap sisi, tanpa ruang jalan.

| Pilihan | Akibat |
|---|---|
| **A. Tembok melingkari Taman Timur (disarankan)** | Taman masuk Imperial City. Tembok 9, jalan 24, dan jalan lingkar 9 masih menyisakan 57 blok sampai tembok kota |
| B. Tembok tetap di sela | Parcel tetap, tetapi tanpa jalan patroli dan melanggar jarak 32 blok |
| C. Taman dipotong di barat | Koordinat parcel kanonis berubah |

Pilihan A harus berlabel `EXPANDED_CANON`; itu bukan batas historis Imperial City.

### 4.6 Temple of Heaven dan Altar of Agriculture
Letak dihitung dari garis taman modern dengan skala Outer City 0,566 blok/m.

| | Perkiraan letak lokal | Cadangan di denah |
|---|---|---|
| Kawasan Temple of Heaven | X 2610–3580, Z 6261–7133 (970 × 872) | X 2760–3860, Z 6640–7180 (1.100 × 540) |
| Hall of Prayer (Qiniandian) | (3213, 6549) | **Di luar cadangan** |
| Circular Mound (Yuanqiu) | (3230, 6968) | Di dalam |
| Altar of Agriculture (Xiannongtan) | (2180, 6964) | Di dalam |

- Kawasan proporsional menindih Pasar 68.658 blok² dan Permukiman Timur 60.235 blok².
- Kedalaman terbesar tanpa menyentuh parcel lama adalah 785 blok (90%), di Z 6433–7218. Jalan lingkar selatan (Z 6535) harus dibelokkan.
- **Rekomendasi:** X 2610–3580, Z 6433–7218. Altar of Agriculture tetap di cadangan sekarang.
- Garis taman modern tidak sama dengan tembok 1790. Luas Altar of Agriculture belum ditemukan.

### 4.7 Tebal tembok kota
Volume padat pada tinggi 37, sebelum dikurangi gerbang dan menara:

| Inner City / Outer City | Juta blok | Catatan |
|---|---:|---|
| 11 / 11 | 9,6 | Sama dengan blueprint 01; terlihat tipis untuk tinggi 37 |
| **17 / 13** | 13,7 | Kompromi yang disarankan |
| 24 / 16 | 18,7 | Angka kerja sekarang; belum bersumber |

Jalan tembok 5 blok dengan dua parapet 2 blok membutuhkan minimal 9. Keputusan ini memerlukan sumber ukuran historis yang belum dicari.

### 4.8 Air dan drainase
- **Pembuangan:** kanal 13 blok dari sudut tenggara parit, (3105, 3870) → (3105, 4503) → (4690, 4503), mencapai Sungai Timur. Panjangnya 2.218 blok dan jaraknya 447 blok dari Vault. Sela tersempit 8,5 blok, ke zona Taimiao.
- **Sumber:** kanal di Z 2800 dari tepi barat ke danau Xiyuan, 1.270 blok.
- **Belum tersambung:** danau dan parit tidak bertemu. Tanpa sambungan ketiga, parit belum punya sumber air.
- Perlu gerbang air di tembok Inner City barat dan timur serta tembok Imperial City, ditambah jembatan di dua rute jalan usulan dan jalan lingkar timur.
- Arah aliran Sungai Timur belum tercatat di data kanonis.
- Semua permukaan air Y 62. Arah aliran di Minecraft hanya tampilan, bukan kemiringan nyata.

### 4.9 Ketinggian dan bawah tanah

| Elemen | Y | Di bawah air terbuka (62) | Di bawah air tanah (58) | Di atas dasar dunia (−64) |
|---|---:|---:|---:|---:|
| Dasar parit dan kanal | 57 | 5 | 1 | 121 |
| Basement History Hall lama | 52 | 10 | 6 | 116 |
| Vault lama, V0 | 49 | 13 | 9 | 113 |
| Vault lama, V1 | 29 | 33 | 29 | 93 |
| Vault lama, V2 | −1 | 63 | 59 | 63 |
| Vault lama, V3 | −56 | 118 | 114 | **8** |

1. **Drainase gravitasi tidak mungkin untuk satu pun lantai bawah tanah.** Semuanya lebih rendah daripada air di titik pembuangan. Blueprint 06 menyediakan jalan lain berupa pompa ekuivalen; itu harus menjadi syarat utama, bukan cadangan.
2. **Atap Vault lama rata dengan tanah**, tanpa lapisan penutup, di bawah plaza upacara. Fondasi plaza dan kedap airnya harus dirancang bersama.
3. Pengecualian margin 8 blok Vault lama tetap **belum disetujui**. Elevasinya tidak diubah.
4. Kompleks baru dengan margin 16 blok bisa memakai Y −48 sampai 52, atau 100 lapis. Konsep empat level (48/32/16/0) muat.
5. Lahan bekas istana lama di sekitar plaza T menyediakan sampai 1.137 × 837 blok, X 1932–3069 dan Z 4582–5419. Ini kandidat lokasi untuk ADR-004, bukan keputusan. Letaknya 635 blok di selatan Wumen, dan fondasi Daqingmen serta plaza harus ikut dihitung.
6. Ventilasi, jalur evakuasi, serta akses konstruksi dan perawatan belum bisa diperiksa karena kompleks baru belum punya denah. Syarat minimal: dua jalur keluar terpisah, poros udara yang muncul di luar jalur upacara, dan akses servis yang tidak melewati ruang publik.

Batas dunia −64 sampai 320 tercatat untuk Java 1.21.1 dan Bedrock, tetapi belum dibuktikan di dunia uji.

## 5. Yang belum terverifikasi
- Letak enam gerbang tambahan memakai stasiun modern sebagai pengganti gerbang yang sudah dibongkar.
- Tebal tembok historis dan luas Altar of Agriculture belum bersumber.
- Tidak ada sketsa di sini yang diuji di dalam game.

## 6. Sumber
- `CONTROL_POINTS.csv` dan data kanonis repository.
- OpenStreetMap © kontributor OpenStreetMap, ODbL 1.0, dibuka 23 Desember 2026: way 24824550 (Taman Tiantan), 43921139 (Qiniandian), 237696580 (Yuanqiu), 587608667 (Xiannongtan).
