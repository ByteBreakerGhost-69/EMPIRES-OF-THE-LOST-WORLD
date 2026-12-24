# Audit Batas Selatan Inner City: Z 5483 dan Z 4550

**Tanggal:** 23 Desember 2026
**Status:** pendukung draf ADR-015, yang tetap `PROPOSED`. Tidak ada data kanonis yang berubah.
**Dasar:** ADR-005 `ACCEPTED` (sumbu utama 2,2°), Kandidat C `PROVISIONAL`, ADR-016/017 `ACCEPTED`.
**Hitung ulang:** `python inner_city_boundary_audit.py`

## 1. Kesimpulan

1. **Z 5483 layak dan lebih baik daripada Z 4550** untuk rencana ini, tetapi alasannya adalah ruang, bukan sejarah.
2. **Angka 5483 bukan angka historis.** Asalnya 5451 + 32, yaitu tepi selatan parcel Administrasi dan History Hall ditambah jarak aman 32 blok.
3. **Dengan parcel itu tetap di tempat, praktis hanya Z 5483–5577 yang memenuhi semua jarak.** 5483 adalah nilai paling utara, jadi paling dekat dengan proporsi historis.
4. **Harganya proporsi kota.** Inner City menjadi lebih dalam daripada lebar (0,94), padahal hasil survei 1,24.
5. **Batas ini belum membuat kota berfungsi.** Tembok utara, barat, dan timur tidak punya gerbang, dan empat jalan lama terpotong tembok tanpa gerbang.

## 2. Definisi

![Batas ibu kota](INNER-CITY-BOUNDARY-TOPDOWN.svg)

- Sumbu: +X timur, +Z selatan, utara = −Z. Batas memakai minimum inklusif dan maksimum eksklusif. Dunia = X + 21500, Z − 5000.
- **Z 5483 adalah muka dalam (utara) tembok selatan Inner City.** Ini bukan pusat gerbang dan bukan garis tengah tembok.

| Elemen | Z lokal | Z dunia |
|---|---:|---:|
| Baris terakhir Inner City | 5482 | 482 |
| **Garis batas, baris pertama tembok** | **5483** | **483** |
| Tembok, tebal kerja 24 | 5483–5507 | 483–507 |
| Badan Zhengyangmen, dalam 36 | 5483–5519 | 483–519 |
| Pusat Zhengyangmen | 5501 | 501 |

Tembok tumbuh ke selatan dari garis itu. Karena itu tebal tembok bisa diputuskan nanti tanpa mengubah batas.

**Koreksi perbandingan lama.** Untuk Z 4550, Zhengyangmen dulu dihitung 67 blok ke dalam garis; untuk Z 5483, di luar garis. Angka "39 blok" untuk plaza Z 4550 berasal dari cara itu. Dengan aturan yang sama, angkanya **106 blok**.

## 3. Koordinat dan ukuran wilayah

| Zona | X | Z | Ukuran, Z 5483 | Luas, Z 5483 | Luas, Z 4550 | Sifat |
|---|---|---|---|---:|---:|---|
| Perluasan Utara | 100–4900 | 100–1400 | 4.800 × 1.300 | 6.240.000 | 6.240.000 | Ekspansi |
| **Inner City** | 600–4450 | 1400–5483 | 3.850 × 4.083 | 15.719.550 | 12.127.500 | Inti historis, ukuran ekspansi |
| Perluasan Barat | 100–600 | 1400–5483 | 500 × 4.083 | 2.041.500 | 1.575.000 | Ekspansi |
| Perluasan Timur | 4450–4900 | 1400–5483 | 450 × 4.083 | 1.837.350 | 1.417.500 | Ekspansi |
| **Outer City** | 400–4540 | 5483–7250 | 4.140 × 1.767 | 7.315.380 | 7.315.380 | Inti historis, ukuran ekspansi |
| Penghubung Barat | 100–400 | 5483–7250 | 300 × 1.767 | 530.100 | 530.100 | Ekspansi |
| Penghubung Timur | 4540–4900 | 5483–7250 | 360 × 1.767 | 636.120 | 636.120 | Ekspansi |
| Perluasan Selatan | 100–4900 | 7250–9900 | 4.800 × 2.650 | 12.720.000 | 17.198.400 | Ekspansi |

- Jumlahnya 47.040.000 blok² tanpa celah atau tumpang tindih. Ditambah margin 2.960.000, hasilnya **5.000 × 10.000 blok**.
- Sudut Inner City di dunia: (22100, −3600), (25950, −3600), (25950, 483), (22100, 483).
- Luas zona menghitung lahan di bawah tembok. Tembok selatan Inner City berdiri di lahan Outer City dan mengambil 99.360 blok².
- Koridor Sungai Timur mengisi 20% Perluasan Timur dan 25% Penghubung Timur, jadi lahan terpakainya lebih kecil daripada tabel.
- Koordinat dunia setiap zona ada di `INNER_CITY_BOUNDARY_ZONES.csv`.

## 4. Poros upacara pada 2,2°

Semua pusat gerbang berada tepat di sumbu sebelum dibulatkan. Badan gerbang digambar sejajar grid; arah badannya **belum diputuskan** (ADR-005).

| Gerbang | Pusat lokal | Pusat dunia | Ukuran |
|---|---|---|---|
| Duanmen | (2426, 4285) | (23926, −715) | 188 × 64 |
| Tian'anmen | (2432, 4448) | (23932, −552) | 188 × 64 |
| Daqingmen | (2461, 5182) | (23961, 182) | 60 × 20 |
| Zhengyangmen | (2473, 5501) | (23973, 501) | 176 × 36 |
| Yongdingmen | (2541, 7265) | (24041, 2265) | 100 × 30 |
| Xuanwumen | (1466, 5501) | (22966, 501) | 120 × 36 |
| Chongwenmen | (3584, 5501) | (25084, 501) | 120 × 36 |

| Ruas, jarak bersih | Z 5483 | Skala | Z 4550 | Skala |
|---|---:|---:|---:|---:|
| Wumen – Duanmen | 307 | 1,07 | 307 | 1,07 |
| Duanmen – Tian'anmen | 99 | 0,68 | 63 | 0,44 |
| Tian'anmen – Daqingmen | 692 | | tidak muat | |
| Daqingmen – Zhengyangmen | 291 | | tidak muat | |
| Tian'anmen – Zhengyangmen | 1.003 | 1,15 | **106** | 0,12 |
| Zhengyangmen – Yongdingmen | 1.731 | 0,56 | 1.731 | 0,56 |

Skala adalah blok per meter. Tembok utara istana ke tembok utara kota hanya 0,29.

| Plaza, Z 5483 | Ukuran |
|---|---:|
| Lengan plaza T | 365 × 140 |
| Batang plaza T | 110 × 552 |
| Halaman Zhengyangmen | 300 × 291 |
| Jumlah lahan upacara di utara tembok | 199.285 blok²; pada Z 4550 hanya 31.935 |

**Kebutuhan akses yang belum terpenuhi:**
- Jalan upacara selatan lama (X 2489,5–2510,5) tidak lurus dengan bukaan Zhengyangmen selebar 41 blok (X 2452–2493). Jalan itu harus digantikan jalan Qianmen.
- Jalan Qianmen sepanjang 1.731 blok memerlukan minimal dua penanda antara.

## 5. Gerbang, jalan, dan pertahanan

| Tembok | Panjang | Gerbang yang sudah ditempatkan | Akibat |
|---|---:|---:|---|
| Inner City selatan | 3.850 di sisi dalam | 3 | Cukup |
| Inner City utara | 3.850 | **0** | Perluasan Utara hanya bisa dicapai dengan memutar lewat Outer City |
| Inner City barat dan timur | masing-masing 4.083 | **0** | Perluasan Barat dan Timur terputus dari Inner City |
| Outer City selatan | 4.140 | 1 | Satu-satunya jalan ke Perluasan Selatan |
| Outer City barat dan timur | masing-masing 1.767 | **0** | Kedua penghubung terputus |

Enam gerbang Inner City yang kurang sudah punya letak perkiraan di `CAPITAL_OPEN_CONFLICTS_REPORT.md`. Kekurangan ini sama pada kedua alternatif.

**Jalan lama yang memotong tembok pada Z 5483:**

| Jalan | Tembok | Usulan |
|---|---|---|
| Lingkar barat, X 560 | Selatan | Tutup ruasnya, atau beri gerbang kecil |
| Lingkar timur, X 4440 | Selatan | Sama |
| Akses Administrasi, X 1150 | Selatan | Ganti dengan rute Xuanwumen |
| Lingkar utara, Z 3465 | Barat | Sudah `LEGACY`; bagian dari ADR jalan |
| Jalan upacara selatan, X 2500 | Selatan, di Zhengyangmen | Ganti dengan jalan Qianmen |

**Ruang di luar Zhengyangmen.** Jarak ke jalan silang lama 94 blok dan ke Pasar 181 blok.
- Barbikan asli sekitar 141 m, dihitung dari gerbang sampai menara panah. Pada skala kota (0,57) panjangnya 80 blok dan muat.
- Pada skala monumental istana (1,6) panjangnya 226 blok dan **tidak muat**.
- Parit luar kota belum ada di rencana. Ruang yang sama harus menampung parit itu.

Keliling Inner City menjadi 15.866 blok, 13% lebih panjang daripada pada Z 4550.

## 6. Konflik sebelum dan sesudah

| Keadaan | Z 5483 | Z 4550 |
|---|---:|---:|
| Sebelum ADR-016/017 | 14 | 23 |
| **Sesudah pengarsipan** | **3** | **12** |

Hitungan ini menambahkan kawasan Temple of Heaven, sehingga lebih besar daripada angka 12 → 1 di laporan sebelumnya.

| Objek | Z 5483 | Z 4550 |
|---|---|---|
| Forbidden City Kandidat C | Tidak terdampak | Tidak terdampak |
| Imperial Vault lama | Tidak terdampak; Duanmen tetap 32 blok | Sama |
| History Hall lama | 32 blok dari tembok selatan | **Terpotong tembok dan Chongwenmen** |
| Administrasi | 32 blok dari tembok selatan | **Terpotong tembok dan Xuanwumen** |
| Militer, Taman Timur | Tidak terdampak | Tidak terdampak |
| Pasar | Dilintasi jalan Qianmen | Dilintasi jalan, **dan terpotong tembok serta Yongdingmen** |
| Permukiman Barat dan Timur | Utuh di Outer City | **Terpotong tembok selatan Outer City** |
| Temple of Heaven, kawasan proporsional | Menindih Pasar dan Permukiman Timur | Menindih keduanya dan **History Hall** |
| Altar of Agriculture | Bebas di (2159, 6964); luasnya belum diketahui | **Jatuh di dalam Pasar**, (2124, 6031) |
| Gerbang samping ke utara | Terhalang Administrasi dan History Hall; ada jalan memutar | Terhalang Militer dan Taman Timur |
| Kanal pembuangan usulan | 974 blok dari tembok selatan | 40 blok dari tembok selatan |
| Kanal masuk, parit istana | Tidak terdampak | Tidak terdampak |

**Yang masih tersisa pada Z 5483:** jalan Qianmen dengan Pasar, dan kawasan Temple of Heaven dengan Pasar serta Permukiman Timur. Keduanya sudah punya usulan terpisah.

## 7. Perbandingan alternatif

![Perbandingan](INNER-CITY-BOUNDARY-COMPARISON.svg)

| Ukuran | Survei asli | Z 5483 | Z 4550 |
|---|---:|---:|---:|
| Plaza Tian'anmen – Zhengyangmen | 875 m | 1.003 blok | 106 blok |
| Lebar dibanding kedalaman Inner City | 1,24 | 0,94 | **1,22** |
| Letak istana dari utara | 0,64 | 0,40 | **0,52** |
| Kedalaman Outer City dibanding Inner City | 0,59 | 0,43 | **0,56** |
| Lebar Outer City dibanding Inner City | 1,19 | 1,08 | 1,08 |
| Perluasan Selatan | – | 12,7 juta | 17,2 juta |
| Situs lama terpotong tembok | – | **0** | 5 |
| Risiko terhadap masterplan | – | Sedang: proporsi dan kepadatan | Tinggi: lima parcel harus pindah |

**Versi terbaik dari pilihan utara.** Garis bisa digeser ke Z 4514 supaya tidak memotong Administrasi dan History Hall. Proporsinya 1,24, tepat seperti survei. Tetapi plazanya tinggal 70 blok, jarak ke kedua parcel hanya 12 blok, dan tembok Outer City tetap memotong tiga distrik.

**Di mana garis boleh berada**, dengan parcel lama tetap:

| Syarat | Rentang Z |
|---|---|
| Tidak bertumpuk | 4451–4514 atau 5451–5664 |
| Berjarak 32 blok | 5483–5632 |
| Berjarak 32 blok dan bebas jalan silang lama | **5483–5577**, dan 5627–5632 |

**Bila suatu hari Administrasi dan History Hall dipindahkan,** batas perlu ditinjau lagi. Sebagai gambaran, Z 4977 memberi plaza 497 blok pada skala kota dengan proporsi 1,08. Ini bukan usulan sekarang.

## 8. Rekonstruksi historis dan ekspansi desain

| Unsur | Sifat |
|---|---|
| Urutan Wumen, Duanmen, Tian'anmen, Daqingmen, Zhengyangmen, Yongdingmen | Rekonstruksi historis |
| Inner City di utara, Outer City lebih lebar di selatan | Rekonstruksi historis |
| Plaza T bertembok dan letak relatif Daqingmen | Rekonstruksi, dibaca dari peta 1747–1776 |
| Tiga gerbang di tembok selatan Inner City | Rekonstruksi historis |
| Letak Z 5483 dan kedalaman 4.083 blok | **Ekspansi desain** |
| Jarak antargerbang; skalanya berubah dari 0,29 sampai 1,15 blok/m | **Ekspansi desain** |
| Lebar plaza dan ukuran gerbang | **Ekspansi desain** |
| Keenam zona perluasan dan penghubung | **Ekspansi desain** |

Teks permainan dan museum tidak boleh menyebut proporsi ini sebagai proporsi Beijing yang asli.

## 9. Audit historis dan ketidakpastian

**Sumber baru: Uno Takao (2008).** Pengukuran di lokasi terhadap gerbang, sudut tembok, dan jalan, dengan ketelitian yang dinyatakan 5–10 m. Ini lebih kuat daripada titik perkiraan yang dipakai sebelumnya.

| Ukuran | Uno, meter |
|---|---:|
| Zhengyangmen – tembok utara, lewat poros | 5.383 |
| Tembok selatan Inner City | 6.610 |
| Xizhimen – Dongzhimen / Fuchengmen – Chaoyangmen | 6.683 / 6.692 |
| Xuanwumen – Chongwenmen | 3.785 |
| Yongdingmen – Zhengyangmen | 3.182 |
| Tembok selatan Outer City | 7.870 |
| Guang'anmen – Guangqumen | 7.941 |

| Sumber kesalahan | Meter | Blok pada skala kota |
|---|---:|---:|
| Survei Uno | 5–10 | 3–6 |
| Stasiun modern sebagai pengganti gerbang | sekitar 150 | sekitar 85 |
| Peta 1747–1776 setelah dicocokkan | 142 | sekitar 81 |
| Peta 1830–1870 setelah dicocokkan | 217 | sekitar 124 |

- **Ketidakpastian peta tidak mengubah kesimpulan.** Selisih kedua alternatif 933 blok, jauh di atas semua kesalahan itu.
- **Tidak ada letak Z yang "benar secara historis".** Dengan lebar 3.850 blok dan proporsi survei, garisnya jatuh di sekitar Z 4499. Tetapi istana yang diperbesar tidak akan menyisakan plaza di sana.
- **Letak istana 0,64 tidak bisa dicapai** hanya dengan menggeser batas selatan. Itu akibat ADR-001 dan Kandidat C.
- Gerbang samping: bila jarak 3.785 m mengikuti skala lebar, jaraknya 2.191 blok. Denah memakai 2.118, selisih 73 blok, masih dalam ketelitian peta.
- Beberapa titik Uno adalah perkiraan dari jalan modern, dan ia sendiri menyebut ketepatannya tidak seragam. Tabelnya menamai titik 126 sebagai Zhengyangmen, padahal di petanya titik itu berada di Tian'anmen; baris tersebut tidak dipakai di sini.

**Tambahan untuk ADR-005.** Uno mengukur poros 2°13′ dan 2°15′ ke barat untuk seluruh panjang kota. Ini bukti independen dari pengukuran lapangan yang mendukung 2,2°. Isi ADR-005 tidak diubah; rujukannya bisa ditambahkan bila Anda setuju.

## 10. Rekomendasi

**Terima Z 5483 sebagai batas selatan Inner City, dengan syarat:**
1. Definisinya dikunci: muka dalam tembok, dan tembok tumbuh ke selatan.
2. Letak dan proporsinya berlabel `EXPANDED_CANON`, dan alasan 5451 + 32 tercatat.
3. Gerbang utara, barat, dan timur ditempatkan sebelum zona perluasan dirancang.
4. Empat jalan lama yang terpotong diselesaikan lewat ADR jalan.
5. Barbikan Zhengyangmen memakai skala kota, bukan skala istana.
6. Keputusan ditinjau ulang bila Administrasi atau History Hall dipindahkan.

**Keyakinan:** tinggi bahwa Z 5483 lebih baik daripada Z 4550 selama parcel lama tetap. Rendah bahwa ini batas terbaik bila parcel itu nanti dipindahkan.

## 11. Yang belum terverifikasi
- Tebal tembok 24 dan 16 blok, ukuran gerbang, dan lebar plaza adalah angka kerja.
- Kawasan Temple of Heaven memakai garis taman modern.
- Tidak ada yang diuji di dalam Minecraft.

## 12. Sumber
- Uno Takao (宇野隆夫, 2008), 明清北京城の方位と尺度, 日文研叢書 42, hlm. 179–191, https://doi.org/10.15055/00005195. Dibaca dari pindaian halaman.
- 精繪北京圖, 1747–1776, dan 京城全圖, 1830–1870, Academia Sinica; lihat `HISTORIC_TO_GAME_COORDINATE_REPORT.md`.
- OpenStreetMap © kontributor OpenStreetMap, ODbL 1.0, termasuk way 439956436 (menara panah Zhengyangmen).
