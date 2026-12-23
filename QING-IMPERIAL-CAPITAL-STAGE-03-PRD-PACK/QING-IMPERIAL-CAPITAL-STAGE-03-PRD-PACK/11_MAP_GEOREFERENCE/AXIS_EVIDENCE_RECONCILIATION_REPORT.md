# Rekonsiliasi Bukti Sudut Poros: 2,2° dan 2,5°

**Tanggal:** 23 Desember 2026
**Status:** laporan pendukung. ADR-005 tetap `PROPOSED`; tidak ada koordinat kanonis yang berubah.
**Konvensi:** derajat ke barat dari utara geografis. Azimut 177°40′ berarti 2,33° ke barat.
**Hitung ulang:** `python axis_evidence_audit.py`. Data mentah ada di `AXIS_EVIDENCE_RAW.json`.

![Rekonsiliasi sudut poros](AXIS-EVIDENCE-RECONCILIATION.svg)

## 1. Kesimpulan

1. **Angka 2,5° tidak sama dengan data makalahnya sendiri.** Teks Baratta & Magli menyebut 2,5°, tetapi Tabel 2 mereka mencantumkan azimut 177°40′, yaitu 2,33°.
2. **Istana tidak siku.** Dinding timur dan barat miring 2,08°, dinding utara dan selatan 2,67°. Jawabannya bergantung pada garis yang diukur.
3. **Selisih yang perlu dijelaskan hanya 0,16°**, yaitu 2,33° dengan 2,17°, bukan 0,33°.
4. **Rekomendasi tetap 2,2°**, dengan rentang wajar 2,0–2,35°. Semua nilai terukur untuk garis poros berada di bawah 2,5°, yaitu 2,07–2,25°.
5. **Dua koreksi atas draf sebelumnya:** Yongdingmen bukan bangunan bertahan, dan grid jalan 0° bukan fakta historis yang terbukti.

## 2. Isi kedua publikasi

Keduanya dibaca dari awal sampai akhir pada 23 Desember 2026.

| | Sparavigna (2017) | Baratta & Magli (2021) |
|---|---|---|
| Jenis | Artikel singkat di Philica; arXiv dan Zenodo | Artikel jurnal, *Nexus Network Journal*, akses terbuka |
| Alat | Citra Google Earth, beberapa tanggal | Citra Google Earth. Ada pengukuran di lokasi, tetapi angkanya tidak dilaporkan |
| Nilai istana | 2 ± 0,15° | Teks 2,5°; **Tabel 2: 177°40′ = 2,33°** |
| Ketelitian | ±0,15°, cara menghitungnya tidak dijelaskan | Tidak dinyatakan. Semua azimut kelipatan 10′, jadi pembulatannya sekitar ±0,08° |
| Garis yang diukur | **Tidak disebutkan**; hanya "tata letak" istana | **Tidak disebutkan** untuk angka istana. Gambar 6 menggambar persegi panjang tembok dan garis tengah pendek |
| Tembok kota | Tidak diukur | Sisa tembok Ming dekat stasiun, 177°40′, "sama" dengan istana |
| Utara | Geografis, dari citra | Geografis, dari citra |
| Poros 7,8 km | Tidak diukur | Tidak diukur |

Artikel Sparavigna punya versi kedua di Zenodo dengan tanggal dan abstrak yang sama; isi lengkapnya tidak dibandingkan.

### Seberapa cocok kedua studi satu sama lain

| Kompleks | Sparavigna | Baratta & Magli, Tabel 2 | Selisih |
|---|---:|---:|---:|
| Kota Terlarang | 2,0° | 2,33° | −0,3° |
| Temple of Heaven | sekitar 2° | 2,33° | −0,3° |
| Temple of the Earth | 6° | 5,33° | +0,7° |
| Temple of the Sun | sekitar 4,5° | 3,33° | +1,2° |
| Temple of the Moon | sekitar 4° | 3,33° | +0,7° |

Untuk bangunan yang sama, keduanya berselisih 0,3–1,2°, dengan arah yang tidak konsisten. Jadi beda 0,3° untuk istana masih wajar bagi pengukuran layar, dan tidak menandakan kesalahan utara yang tetap.

## 3. Apakah garis yang diukur sama?

**Tidak bisa dipastikan, dan kemungkinan besar tidak.** Gambar 6 Baratta & Magli menunjukkan apa yang mereka tarik: persegi panjang tembok istana, garis tengah dari utara Jingshan sampai Tian'anmen, Chang'an Jie, dan tembok kota selatan. Pengukuran proyek memakai garis lain, yaitu titik tengah 19 bangunan sepanjang 7,8 km.

Garis di Gambar 6 diukur ulang dari pikselnya:

| Garis di gambar | Sudut di gambar | Pembanding OpenStreetMap |
|---|---:|---:|
| Garis tengah istana | 1,95° | 2,14° |
| Tembok kota selatan | 2,11° | 1,85° |
| Jalan utara–selatan kedua | 1,43° | 1,67° |

Dua garis terakhir berselisih +0,26° dan −0,24° dari OpenStreetMap, jadi gambar itu menghadap utara dalam sekitar ±0,3°. Dengan ketelitian itu, garis tengah yang mereka gambar mendukung sekitar 2°, bukan 2,5°. Sisi persegi panjangnya terlalu pendek untuk diukur dari gambar.

## 4. Utara dan proyeksi

Satu set titik yang sama dihitung dalam beberapa sistem:

| Sistem | Sudut | Arti |
|---|---:|---|
| **WGS84, utara geografis** | **2,17°** | Dipakai proyek |
| Web Mercator | 2,16° | Beda dapat diabaikan |
| GCJ-02 (peta Tiongkok) | 2,17° | Bergeser 556 m, tetapi sudut tetap |
| UTM zona 50, utara grid | 1,78° | Konvergensi 0,39° |
| Derajat mentah tanpa koreksi lintang | 2,82° | Kesalahan umum yang harus dihindari |
| Utara magnetik sekarang | −4,7° | Deklinasi 6,8° ke barat menurut Sparavigna |

- Kedua makalah memakai utara geografis. Deklinasi magnetik hanya dibahas sebagai **penjelasan** kemiringan, bukan koreksi.
- Model Baratta & Magli memberi deklinasi sekitar 0,4° pada 1405, jauh lebih kecil daripada kemiringan bangunan. Mereka sendiri mencatat ketidakcocokan ini. Jadi hipotesis kompas belum bisa dipakai untuk menentukan sudut.
- Tidak ada pilihan utara atau proyeksi di tabel ini yang menghasilkan 2,5° atau 2,33°.

## 5. Audit 19 titik kontrol

**Metode asli terkonfirmasi.** Setiap titik adalah titik berat luas dari garis bangunan OpenStreetMap. Perhitungan ulang dari lintang dan bujur mentah cocok dalam 0,18 m, dan sudutnya 2,172°.

| ID | Bangunan | Timur (m) | Utara (m) | Sisa pada 2,17° (m) | Pada 2,5° (m) | Tanpa titik ini |
|---|---|---:|---:|---:|---:|---:|
| 01 | Yongdingmen | 198,1 | −5078,7 | +6,4 | −22,4 | **2,08°** |
| 02 | Zhengyangmen | 69,9 | −1955,9 | −3,3 | −14,2 | 2,18° |
| 03 | Tian'anmen | 39,7 | −1050,6 | +0,8 | −4,9 | 2,17° |
| 04 | Duanmen | 32,6 | −865,8 | +0,7 | −4,0 | 2,17° |
| 05 | Wumen | 17,8 | −504,0 | −0,5 | −3,0 | 2,17° |
| 06 | Taihemen | 7,9 | −315,3 | −3,2 | −4,6 | 2,17° |
| 07 | Taihe Dian | 1,2 | −100,4 | −1,7 | −1,9 | 2,17° |
| 08 | Zhonghe Dian | −0,8 | −36,0 | −1,3 | −1,1 | 2,17° |
| 09 | Baohe Dian | −2,6 | 22,8 | −0,8 | −0,4 | 2,17° |
| 10 | Qianqingmen | −8,2 | 115,4 | −2,9 | −1,9 | 2,17° |
| 11 | Qianqing Gong | −11,5 | 216,2 | −2,4 | −0,8 | 2,17° |
| 12 | Jiaotai Dian | −13,2 | 253,4 | −2,7 | −0,9 | 2,17° |
| 13 | Kunning Gong | −13,5 | 285,5 | −1,8 | +0,2 | 2,17° |
| 14 | Qin'an Dian | −17,1 | 392,4 | −1,3 | +1,3 | 2,17° |
| 15 | Shenwumen | −18,6 | 457,9 | −0,4 | +2,6 | 2,17° |
| 16 | Wanchun Ting | −26,2 | 746,5 | +3,0 | +7,6 | 2,18° |
| 17 | Shouhuang Dian | −39,8 | 1079,2 | +2,0 | +8,6 | 2,18° |
| 18 | Menara Genderang | −90,2 | 2503,8 | +5,6 | +20,3 | 2,19° |
| 19 | Menara Lonceng | −99,1 | 2689,4 | +3,8 | +19,5 | 2,19° |

Lintang dan bujur mentah, nomor objek, versi, dan tanggal suntingan ada di `AXIS_CONTROL_POINTS_AUDIT.csv`.

**Temuan audit:**
- **Yongdingmen dibangun ulang pada 2004** di fondasi lamanya, setelah gerbang asli dibongkar pada 1957. `CONTROL_POINTS.csv` masih menandainya `SURVIVING STRUCTURE`; label itu perlu dikoreksi. Titik ini juga paling berpengaruh: tanpanya hasil turun ke 2,08°.
- **Garisnya tidak lurus sempurna.** Sisa kesalahan berpola: positif di kedua ujung dan negatif di dalam istana. Ruas selatan 2,25° dan ruas utara 2,07°.
- **Titiknya tidak sepenuhnya independen.** Semua berasal dari satu basis data dan kemungkinan dari citra yang serupa. Kesalahan posisi citra bersama tidak terlihat di sisa kesalahan.

### Uji yang tidak bergantung pada RMS

| Uji | Hasil |
|---|---|
| Median 121 pasangan titik berjarak lebih dari 500 m | 2,11° |
| Titik dibagi dua kelompok berselang | 2,21° dan 2,06° |
| Buang Yongdingmen | 2,08° |
| Kesalahan acak 2 m tiap titik, 95% hasil | 2,14–2,20° |
| Kesalahan acak 5 m tiap titik, 95% hasil | 2,10–2,25° |

Rentang kerja **2,17° ± 0,1°** masih layak. Tidak satu pun uji mencapai 2,33° atau 2,5°.

## 6. Perbandingan dengan definisi yang seragam

Semua baris selain publikasi diukur dengan metode dan data yang sama.

| Kelompok | Definisi | Sudut |
|---|---|---:|
| Garis sumbu | 19 titik, Yongdingmen–Menara Lonceng | 2,17° |
| | 18 titik, tanpa Yongdingmen | 2,08° |
| | Dalam istana, Wumen–Shenwumen | 2,17° |
| | Tian'anmen–Shouhuang Dian, serupa garis Gambar 6 | 2,14° |
| | Temple of Heaven, Qiniandian–Yuanqiu | 2,21° |
| Tembok istana | Dinding timur / barat | 2,11° / 2,04° |
| | Dinding utara / selatan | 2,65° / 2,69° |
| | **Rata-rata keempat dinding** | **2,38°** |
| Tembok kota | Sisa tembok Ming dekat stasiun | 2,40° |
| | Zhengyangmen–menara sudut tenggara | 1,85° |
| Jalan utara–selatan | Yonghegong–Chongwenmen | 1,67° |
| | Xinjiekou–Xuanwumen | 1,65° |
| | Nanluoguxiang | 0,22° |
| Jalan timur–barat | Empat ruas | 0,36–1,48° |

Ketidakpastian tiap baris ada di `AXIS_DEFINITIONS_COMPARISON.csv`. Istana hanya sepanjang 962 m, jadi satu dinding tidak bisa diketahui lebih baik dari sekitar ±0,25° bila ujungnya meleset 2 m.

## 7. Mengapa Baratta & Magli berbeda

| Sebab | Besar | Keyakinan |
|---|---|---|
| Teks membulatkan 2°20′ menjadi 2,5° | 0,17° | Tinggi: kedua angka ada di makalah yang sama. Alasan pembulatannya tidak ditulis |
| Mengukur tembok, bukan sumbu bangunan | sekitar 0,2° | Sedang: rata-rata tembok istana 2,38° dan tembok Ming 2,40° cocok dengan tabel mereka. Makalah tidak menyebut garisnya |
| Ketelitian ukur di layar | 0,1–0,3° | Tinggi, dari perbandingan antarstudi |
| Utara magnetik atau proyeksi | tidak ada | Tinggi |

Sparavigna lebih dekat ke dinding panjang (2,08°) dan sumbu bangunan. Garis yang ia pakai juga tidak dijelaskan, jadi kecocokan ini tidak boleh dianggap bukti kuat.

## 8. Orientasi yang harus dipisahkan

| Elemen | Bukti modern | Perlakuan di rencana | Status |
|---|---|---|---|
| Sumbu istana dan gerbang upacara | 2,08–2,25° | 2,2° | `PROPOSED` |
| Tembok istana | 2,08° dan 2,67°, tidak siku | Persegi panjang siku pada 2,2° | `PROPOSED`, penyederhanaan |
| Badan gerbang | Yongdingmen 2,3°, Zhengyangmen 1,4°, Tian'anmen 1,7°, Duanmen 1,8°, Wumen 1,7° | Belum seragam | `UNRESOLVED` |
| Tembok kota | 1,85–2,40° | 0° | Penyesuaian permainan, `EXPANDED_CANON` |
| Jalan utara–selatan | Sekitar 1,65° | 0° | Penyesuaian permainan |
| Jalan timur–barat | Sekitar 0,4–1,5° | 0° | Penyesuaian permainan |

**Koreksi penting.** Baratta & Magli menulis bahwa grid jalan rata-rata mendekati mata angin dalam 40′. Pengukuran proyek hanya mendukungnya untuk sebagian jalan timur–barat. Dua jalan utama utara–selatan miring sekitar 1,65°, dan garis merah di Gambar 6 mereka juga miring 1,4–1,7°. Grid 0° tetap sah sebagai **keputusan desain**, tetapi tidak boleh ditulis sebagai fakta historis.

## 9. Rekomendasi akhir

**Pakai 2,2° untuk kerangka istana dan garis poros upacara.** Alasannya, tanpa bersandar pada RMS:

1. **Definisi.** Yang dibangun proyek adalah garis lewat titik tengah gerbang dan aula. Semua pengukuran garis itu memberi 2,08–2,25°.
2. **Kesepakatan independen.** Angka 2,2° berada di antara Sparavigna (2,0°) dan tabel Baratta & Magli (2,33°).
3. **Panjang garis.** Sumbu 7,8 km jauh lebih tahan terhadap kesalahan posisi daripada istana sepanjang 962 m.
4. **Angka 2,5° tidak punya data pendukung** untuk garis sumbu, termasuk di makalah asalnya.
5. **Akibat kecil bila keliru.** Dibanding 2,33°, sudut istana bergeser sekitar 2 blok, Zhengyangmen 6 blok, dan Yongdingmen 9 blok.

**Keyakinan:** tinggi bahwa 2,5° terlalu besar untuk garis poros; sedang bahwa nilai terbaiknya tepat 2,2° dan bukan 2,1° atau 2,3°.

**Yang bisa mengubah kesimpulan:** survei resmi Beijing atas titik poros, atau penjelasan penulis tentang garis yang mereka ukur.

## 10. Isu implementasi yang tetap terbuka

| Isu | Status |
|---|---|
| **Arah badan Duanmen.** Sejajar grid: 32,0 blok dari Vault lama. Diputar 2,2°: 28,4 blok, melanggar batas 32. Badan bangunan modern miring sekitar 1,8°, jadi bukti lebih mendukung versi yang diputar | `UNRESOLVED` |
| **Jalan utara Z 1640.** Jatuh di antara perkiraan letak Menara Genderang (Z 1676) dan Menara Lonceng (Z 1624) | `UNRESOLVED` |
| Tembok istana siku atau mengikuti kemiringan asli yang tidak siku | `UNRESOLVED`, baru |
| Label Yongdingmen di `CONTROL_POINTS.csv` dan catatan R-010 di daftar rujukan | Menunggu izin mengubah |

## 11. Batas laporan
- Garis bangunan dan jalan adalah kondisi modern. Jalan telah dilebarkan, dan sebagian bangunan dibangun ulang.
- Asumsi kesalahan 2 m dan 5 m bukan ketelitian resmi OpenStreetMap.
- Angka dari Gambar 6 berasal dari gambar beresolusi rendah dan hanya dipakai sebagai pemeriksa.

## 12. Sumber
- Baratta, N. C. & Magli, G. (2021), *The Role of Astronomy and Feng Shui in the Planning of Ming Beijing*, https://doi.org/10.1007/s00004-021-00555-y, termasuk Tabel 1, Tabel 2, dan Gambar 6.
- Sparavigna, A. C. (2017), *Magnetic Compasses and Chinese Architectures*, https://arxiv.org/abs/1709.07056 dan https://doi.org/10.5281/zenodo.1250461.
- Pembangunan ulang Yongdingmen: https://www.visitbeijing.com.cn/article/4OfhKUBLqHP dan https://news.bjd.com.cn/2022/08/09/10130975.shtml, dibaca lewat ringkasan pencarian.
- OpenStreetMap © kontributor OpenStreetMap, ODbL 1.0, dibuka 23 Desember 2026.
