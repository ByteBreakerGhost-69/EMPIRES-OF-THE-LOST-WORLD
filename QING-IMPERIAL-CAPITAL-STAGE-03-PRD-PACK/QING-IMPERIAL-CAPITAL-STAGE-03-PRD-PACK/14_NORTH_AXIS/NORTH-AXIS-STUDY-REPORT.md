# Studi Ruang Utara Istana

**Status:** `PROPOSED`, bahan untuk ADR-008. Diwajibkan oleh ADR-002. Usulan utama pilihan pemilik: Jingshan **+18, lereng 1:2**, dengan tata ruang **Alternatif 2**.
**Tanggal:** 23 Desember 2026
**Batas:** tidak mengubah data kanonis, tidak memindahkan situs lama, bukan izin membangun.

## 1. Jawaban singkat
- **Bangunan utamanya muat.** Menara Lonceng, Menara Genderang, jalan lingkar, Di'anmen, Shouhuang Dian, dan Jingshan bisa berdiri berurutan di utara istana. Jarak antarbangunan memenuhi batas, untuk badan sejajar grid maupun yang mengikuti sumbu.
- **Ruang yang benar-benar tersedia 751 blok**, bukan 859. Moat mengambil sisanya. ADR-002 menulis 858 dari hitungan titik; pada blok di lajur sumbu angkanya 859.
- **Jingshan +18 dengan lereng 1:2 muat bersama semua bangunan yang dihitung**, termasuk halaman 24, akses 9, dan pelebaran moat 6 sekaligus. Caranya dua ceruk dengan dinding penahan 7 dan 5 blok.
- **Enam blok di selatan dijaga sebagai cadangan**, bukan lahan bangunan.
- **+24 dan +46 menjadi pembanding.** Dengan ceruk yang sama, dindingnya perlu 13 dan 11 blok, atau 35 dan 33 blok; batasnya 8.
- **Tiga bangunan belum tercatat di data proyek:** Di'anmen, gerbang Shouhuang, dan Qiwang Lou. Ketiganya berdiri pada tahun 1790.

![Denah uji](NORTH-AXIS-PLAN.svg)

## 2. Dasar perhitungan

| Hal | Nilai | Status |
|---|---|---|
| Titik pusat istana | (2378, 3033) | `ACCEPTED`, ADR-002 |
| Ukuran istana dan aturan grid | 1.201 × 1.551 | `ACCEPTED`, ADR-012 |
| Sumbu utama | 2,2° | `ACCEPTED`, ADR-005 |
| Skala bangunan monumental di poros | 1,6 blok/m, jarak dimampatkan | `ACCEPTED`, ADR-001 |
| Arah jalan lingkar utara | Z 1792 | Diterima sebagai arah, ADR-002 |
| Lebar jalan dan koridor | 25 dan 33 | Usulan |
| Tembok utara Inner City | Z 1400 | `PROPOSED` |
| Garis utara Imperial City | Z 1880 | `PROPOSED` |
| Tepi moat di lajur bukit | Z 2151 | `WORKING VALUE` |

ADR-001 tidak menyebut skala bukit. Karena itu tingginya dibandingkan sebagai pilihan.

## 3. Bukti sejarah
Semua ukuran denah berasal dari garis bangunan **modern**, bukan survei tahun 1790.

| Objek | Keadaan sekitar 1790 | Ukuran modern | Mutu bukti |
|---|---|---|---|
| Jingshan | Bukit buatan dengan lima paviliun, dibangun 1750 [6] | Tinggi relatif 45,7 m [1, 2] | Tinggi relatif seragam. Tinggi mutlak berbeda antarsumber: 94,2 m dan 89,2 m |
| Shouhuang Dian | Di poros sejak 1749 [2] | 90,0 × 25,7 m | Denah dari OpenStreetMap |
| Gerbang Shouhuang (寿皇门) | Bagian kompleks yang dibangun 1749–1751 [6, 8] | 26,5 × 14,8 m; 50,2 m di selatan aula | Denah dari OpenStreetMap |
| Qiwang Lou (绮望楼) | Dibangun 1750 di kaki selatan bukit [7] | 20,8 × 11,2 m | Situs resmi pengelola taman |
| Di'anmen | Dibangun ulang 1652, tujuh ruang; dibongkar 1954–1955 [3] | **Tidak ditemukan** | Hanya sumber sekunder |
| Menara Genderang | Berdiri | 53,4 × 35,7 m; tinggi 46,7 m [4] | Tinggi dari ringkasan pencarian; halamannya gagal dibuka |
| Menara Lonceng | Dibangun ulang 1745–1747 | 33,2 × 35,3 m; tinggi 47,9 m [4] | Sama |

**Urutan** dari utara: Menara Lonceng, Menara Genderang, Di'anmen, Shouhuang Dian, gerbang Shouhuang, Jingshan, Qiwang Lou, Shenwumen. Denah ini mempertahankannya.

## 4. Denah uji
Badan digambar sejajar grid. Arah sebenarnya belum diputuskan.

| Objek | Ukuran X × Z | Blok pusat lokal | Dunia | Z lokal |
|---|---:|---|---|---|
| Menara Lonceng | 53 × 57 | (2321, 1559) | (23821, −3441) | 1531–1588 |
| Menara Genderang | 85 × 57 | (2327, 1697) | (23827, −3303) | 1669–1726 |
| Koridor jalan lingkar | lebar 33 | sumbu Z 1792 | Z −3208 | 1776–1809 |
| Di'anmen (perkiraan) | 61 × 21 | (2334, 1880) | (23834, −3120) | 1870–1891 |
| Shouhuang Dian | 143 × 41 | (2336, 1947) | (23836, −3053) | 1927–1968 |
| Gerbang Shouhuang | 43 × 23 | (2338, 2003) | (23838, −2997) | 1992–2015 |
| **Jingshan +18** | 247 × 95 | (2341, 2062) | (23841, −2938) | 2015–2110 |
| Qiwang Lou | 33 × 17 | (2343, 2113) | (23843, −2887) | 2105–2122 |
| Muka dinding penahan, utara dan selatan | panjang 57 | X 2341 | X 23841 | 2027 dan 2102 |

### Jarak bersih

| Dari – ke | Sejajar grid | Mengikuti sumbu | Batas |
|---|---:|---:|---:|
| Tembok kota – Menara Lonceng | 131 | 130 | 32 |
| Menara Lonceng – Menara Genderang | 81 | 78 | 64 |
| Menara Genderang – koridor jalan | 50 | 48 | 32 |
| Koridor jalan – Di'anmen | 61 | 60 | 32 |
| Di'anmen – Shouhuang Dian | 36 | 35 | 32 |
| Shouhuang Dian – gerbang Shouhuang | 24 | 23 | 23, usulan pengecualian |
| Gerbang Shouhuang – dinding utara | 12 | 11 | 12, asumsi pada grid |
| Dinding selatan – Qiwang Lou | 3 | 2 | 3, asumsi pada grid |
| Qiwang Lou – moat sekarang | 36 | 35 | 36, asumsi pada grid |

- Kolom kedua untuk pasangan lain memakai rentang Z terluar, jadi sedikit lebih kecil daripada jarak sebenarnya. Dua pasangan Shouhuang sudah diukur ulang sebagai jarak antarbadan.
- Batas 32 dan 64 berasal dari `WORLD_LAYOUT_MASTER.json`. Batas lain adalah kebutuhan saluran, jalur, dan halaman yang diasumsikan.
- **Aula dan gerbang Shouhuang berjarak di bawah 32 blok.** Pengecualian khusus untuk pasangan itu diusulkan di ADR-008; aturan umum tidak berubah.
- **Di'anmen paling dalam 25 blok** agar jaraknya ke Shouhuang Dian tetap 32 pada badan sejajar grid.
- Situs lama terdekat berada 1.499 blok di selatan. Tidak ada yang tersentuh.

### Yang berubah dari perkiraan lama
- Menara Genderang Z 1676 dan Menara Lonceng Z 1624 hanya berjarak 52 blok antarpusat, sehingga badannya bertumpuk. Letak baru menggantikannya.
- Zona Jingshan lama Z 1920–2090 bertumpuk dengan Shouhuang Dian. Lahan baru Z 2015–2110.

## 5. Tinggi dan bentuk Jingshan
Usulan utama: **+18 blok, puncak Y 82, lereng 1:2.** +24 dan +46 dipertahankan sebagai pembanding.

![Perbandingan](JINGSHAN-HEIGHT-COMPARISON.svg)

![Penampang](JINGSHAN-HEIGHT-SECTION.svg)

| | **+18 (usulan)** | +24 | +46 |
|---|---:|---:|---:|
| Puncak | **Y 82** | Y 88 | Y 110 |
| Kedalaman bukit di luar ceruk | **95** | 119 | 207 |
| Dinding penahan utara / selatan; batas 8 | **7 / 5** | 13 / 11 | 35 / 33 |
| Blok² di aula Shouhuang / moat | **0 / 0** | 0 / 0 | 122 / 125 |
| Lebar bukit | **247** | 263 | 315 |
| Tanah timbunan | **144.334** | 240.970 | 771.376 |
| Lima puncak | **10/14/18/14/10** | 14/19/24/19/14 | 27/36/46/36/27 |
| Pelana, luar / dalam | **7 / 9** | 11 / 14 | 26 / 34 |
| Blok per meter tegak | **0,39** | 0,53 | 1,01 |
| Batas relief 6 per 128 | Perlu pengecualian | Perlu pengecualian | Perlu pengecualian |

Ketiganya memakai letak dan ceruk Alternatif 2.

**Skala.** Tinggi relatif asli 45,7 m. Angka +18 setara sekitar 0,39 blok per meter. Ini **skala desain yang dimampatkan**, bukan rekonstruksi 1:1 (46 blok) dan bukan skala istana 1,6 (73 blok).

### Lima puncak menjadi satu bukit

| Jarak dari Wanchun, dalam / luar | Pelana dalam / luar | Tanjakan tertinggi | Lebar bukit |
|---|---:|---:|---:|
| 79 / 149, jarak modern 1 blok per meter | 2 / 0 | 16 | 355 |
| 63 / 119 | 6 / 3 | 12 | 295 |
| 55 / 104 | 8 / 5 | 10 | 265 |
| **53 / 95, dipilih** | **9 / 7** | **9** | **247** |
| 49 / 91 | 10 / 7 | 8 | 239 |

Jarak 53 / 95 dipilih karena pelananya lebih tinggi dari setengah puncak tetangganya, dan setiap tanjakan paling tinggi 9 blok. Standar proyek meminta bordes setiap 7–9 blok (`docs/blueprints/00`), jadi pelana berfungsi sebagai bordes.

| Dari barat ke timur | Blok pusat lokal | Tinggi | Ukuran modern | Paviliun | Puncak datar |
|---|---|---:|---:|---:|---:|
| Fulan Ting 富览亭 | (2246, 2062) | +10 | 9,1 m | 15 × 15 | 21 × 21 |
| Jifang Ting 辑芳亭 | (2288, 2062) | +14 | 10,5 m | 19 × 19 | 25 × 25 |
| **Wanchun Ting 万春亭** | **(2341, 2062)** | **+18** | 12,0 × 13,2 m | 21 × 21 | 27 × 27 |
| Guanmiao Ting 观妙亭 | (2394, 2062) | +14 | 12,3 m | 19 × 19 | 25 × 25 |
| Zhoushang Ting 周赏亭 | (2436, 2062) | +10 | 9,0 m | 15 × 15 | 21 × 21 |

Urutan dan nama paviliun bersumber [6]. Jarak yang dirapatkan adalah penyesuaian desain. Tinggi relatif puncak samping adalah **asumsi**. Pada peta modern, puncak samping berada 13–41 m lebih ke selatan daripada Wanchun; di sini kelimanya segaris.

## 6. Uji teknis untuk +18

![Denah lereng dan drainase](JINGSHAN-SITE-PLAN.svg)

Semua dihitung pada peta ketinggian. Tidak ada yang diuji di Minecraft.

| Uji | Hasil | Penilaian |
|---|---|---|
| **Lereng, di luar dinding** | Satu blok naik tiap dua blok, 26,6°. Beda tinggi antarblok paling besar 1 | Lolos |
| **Tanah di Minecraft** | Tanah biasa tidak longsor. Pasir, kerikil, dan bubuk beton jatuh bila tidak ditopang | Lolos, dengan larangan tiga bahan itu di lereng |
| **Tanah, padanan dunia nyata** | Faktor keamanan 1,15–1,40 saat kering dan 0,87–1,05 saat berair. Patokan asumsi 1,3 | **Tidak lolos tanpa perkuatan** |
| **Drainase permukaan** | Semua 16.755 blok bukit punya jalan turun; tidak ada cekungan | Lolos |
| **Saluran** | Lebar 3, satu jaringan sampai moat. Jalur terpanjang 265 blok, turun dari Y 64 ke Y 62 | Bisa, tetapi landai (1:132) dan bergantung pada muka air moat |
| **Dinding penahan** | Utara 7 blok, selatan 5 blok | Rancangan awal, belum diverifikasi; lihat `ALTERNATIVE-2-FINAL-AUDIT.md` |
| **Tangga** | Empat tangga lewat pelana di kiri dan kanan Wanchun, lebar 5, ruas tertinggi 9 blok. Tiga anak tangga pertama di utara memakai balok penuh | Lolos; galian samping paling besar 1 blok |
| **Jalur punggung bukit** | Menghubungkan kelima paviliun, 190 blok | Lolos |
| **Akses** | Di'anmen ke Wanchun 266 blok; tepi moat ke Wanchun 126 blok | Lolos |

- **Letak tangga berubah.** Tangga lurus di selatan Wanchun tidak mungkin, karena Qiwang Lou berdiri 3 blok dari kaki bukit.
- **Saluran ditutup** di bawah tangga dan jalan.
- **Batas jalan 1:16 tidak berlaku untuk tangga**, tetapi berarti tidak ada jalan kereta atau kuda sampai puncak.

### Garis pandang

| Dari puncak ke | **+18** | +24 | +46 |
|---|---|---|---|
| Taihe Dian, dari Wanchun | **Tidak** | Tidak | Tidak |
| Taihe Dian, dari sudut timur Guanmiao | **Ya** | Ya | Ya |
| Taihe Dian dan Kunning Gong, dari Zhoushang | **Ya** | Ya | Ya |
| Menara Genderang, dari Wanchun | **Tidak** | Ya | Ya |
| Menara Lonceng, dari Wanchun | **Tidak** | Tidak | Tidak |

| Paviliun Wanchun terlihat dari | **+18** | +24 | +46 |
|---|---|---|---|
| Halaman dalam istana, di poros | **Tidak** | Tidak | Tidak |
| Halaman dalam istana, 300 blok ke timur | **Ya** | Ya | Ya |
| Tepi moat utara, di poros | **Tidak** | Tidak | Tidak |
| Jalan di kaki selatan, 150 blok ke timur | **Ya** | Ya | Ya |
| Jalan lingkar, 300 blok ke timur | **Ya** | Ya | Ya |
| Halaman depan Di'anmen | **Tidak** | Tidak | Tidak |

- **Wanchun tidak melihat aula istana.** Badan tengah Shenwumen, sekitar 50 blok tinggi dan paling lebar 91 blok, tepat di porosnya. Taihe Dian baru terlihat dari puncak tengah pada **+48**.
- **Penyebabnya perbedaan skala.** Aslinya bukit (45,7 m) lebih tinggi daripada Shenwumen (31 m). Di sini Shenwumen memakai skala 1,6, sedangkan bukit dimampatkan.
- **Qiwang Lou menutup pandangan dari tepi moat di poros.** Tingginya, 24 blok, adalah asumsi.
- **Merapatkan puncak ada harganya:** dari tengah puncak Guanmiao, Taihe Dian tidak lagi terlihat; hanya dari sudut timurnya.
- **Jarak ke Taihe Dian sekitar 1.100 blok**, di luar jarak pandang 32 chunk (512 blok). Kunning Gong dari Zhoushang berjarak 489 blok, masih di dalamnya.
- Tinggi Shenwumen, Taihe Dian, dan Baohe Dian dari angka resmi × 1,6. Tinggi Di'anmen, Shouhuang, Qiwang Lou, tembok, dan paviliun adalah asumsi.

## 7. Audit ruang

### Dengan Alternatif 2
Blok tersisa setelah kebutuhan dipenuhi, urutannya halaman / jalur utara / jalan selatan.

| Kebutuhan | Sisa |
|---|---:|
| Kondisi dasar | 8 / 4 / 16 |
| Moat melebar 6 | 8 / 4 / 10 |
| Akses 9, jalan selatan 21 | 8 / 0 / 12 |
| Halaman 24 | 0 / 4 / 16 |
| **Ketiganya sekaligus** | **0 / 0 / 6** |

Enam blok terakhir adalah **cadangan, bukan lahan bangunan**. Rinciannya di `NORTH-LAYOUT-OPTIMIZATION.md`.

### Sebelum Alternatif 2
Tabel ini menjelaskan mengapa ceruk diperlukan. Tanpa ceruk, sisa ruang +18 hanya 8 blok dan setiap baris hanya berlaku sendiri. Negatif berarti tidak muat.

![Ketahanan lahan tanpa ceruk](JINGSHAN-TOLERANCE.svg)

| Keadaan tanpa ceruk | **+18** | +16 | +20 | +24 | +46 |
|---|---:|---:|---:|---:|---:|
| Kondisi dasar | **8** | 16 | 0 | −16 | −104 |
| Moat melebar 6, batas dari Taman Timur | **2** | 10 | −6 | −22 | −110 |
| Akses pemeliharaan 9, jalan selatan 21 | **0** | 8 | −8 | −24 | −112 |
| Halaman Shouhuang 24 | **0** | 8 | −8 | −24 | −112 |
| Ketiganya | **−14** | −6 | −22 | −38 | −126 |
| Moat dan jalur tanah skala penuh, melebar 18 | **−10** | −2 | −18 | −34 | −122 |

- Sisi timur dan barat longgar. Kekurangan hanya terjadi di arah utara–selatan.
- Kompleks Shouhuang pada skala penuh berukuran 224 × 245 blok dan tidak mungkin muat.
- Lebar halaman, jalur, dan jalan adalah asumsi.

## 8. Yang belum selesai

| Hal | Status |
|---|---|
| Ukuran Di'anmen dan kedua bangunan sampingnya (雁翅楼) | `UNRESOLVED`; belum ada ukuran bersumber |
| Tinggi relatif puncak samping, dan letaknya yang aslinya lebih ke selatan | Tahap blueprint |
| Pengecualian jarak aula–gerbang Shouhuang | Diusulkan; diff belum diterapkan |
| Fondasi dan rancangan struktur dinding penahan | Menunggu survei tanah |
| Tinggi Qiwang Lou | Sumber berbeda-beda; angka gambar 24 blok adalah asumsi |
| Gerbang selatan Jingshan dan Beishangmen (北上门), yang dibongkar 1956 | Belum masuk hitungan |
| Danau Shichahai dan Jembatan Wanning di antara Di'anmen dan Menara Genderang | `UNRESOLVED`; bergantung pada ADR-007 |
| Kompleks Shouhuang | Belum lengkap; halaman luar selatan, gapura selatan, aula samping, paviliun prasasti, dan aula sayap tidak tertampung. Lihat `ALTERNATIVE-2-FINAL-AUDIT.md` |
| Arah badan semua bangunan | `UNRESOLVED` |
| Persimpangan jalan lingkar dengan poros | ADR jalan |
| Longsoran menyeluruh lereng dan pencahayaan | Tahap blueprint |
| Uji di Minecraft | Belum pernah dilakukan |

## 9. Mengulang perhitungan

```powershell
python north_axis_study.py --out .
```
```powershell
python jingshan_checks.py --out .
```
```powershell
python jingshan_tolerance_audit.py --out .
```
```powershell
python -m unittest test_north_axis
```

Semua skrip hanya membaca data proyek. Keluaran skrip tata ruang dan dinding dijelaskan di `NORTH-LAYOUT-OPTIMIZATION.md`.

## 10. Rujukan
1. China Daily, *Prospect Hill (Jingshan)*: https://govt.chinadaily.com.cn/s/202206/07/WS629eae1d498e6a12c122e380/prospect-hill-jingshan-imperial-citys-highest-point.html
2. Wikipedia, 景山公园 dan Jingshan Park: https://zh.wikipedia.org/wiki/景山 dan https://en.wikipedia.org/wiki/Jingshan_Park (sumber sekunder)
3. Wikipedia, 地安门 dan Di'anmen: https://zh.wikipedia.org/wiki/地安门 dan https://en.wikipedia.org/wiki/Di%27anmen (sumber sekunder)
4. Visit Beijing, menara genderang dan lonceng: https://www.visitbeijing.com.cn/article/47QkX50mMao (isi hanya lewat ringkasan pencarian)
5. Garis bangunan: © OpenStreetMap contributors, ODbL 1.0, tersimpan di `11_MAP_GEOREFERENCE/AXIS_EVIDENCE_RAW.json`
6. Visit Beijing, 景山公园 dan paviliunnya: https://www.visitbeijing.com.cn/article/47QkX2rMq71 (isi hanya lewat ringkasan pencarian)
7. Pusat Pengelolaan Taman Beijing, 景山绮望楼: https://gygl.beijing.gov.cn/whgy/whgy_wsgc/201912/t20191206_885492.html (isi hanya lewat ringkasan pencarian)
8. Visit Beijing, 寿皇殿: https://www.visitbeijing.com.cn/article/47Qt5LMw2AR (isi hanya lewat ringkasan pencarian; sumber menyebut 1749 dan 1750–1751)
9. Garis paviliun, gerbang, dan Qiwang Lou: © OpenStreetMap contributors, ODbL 1.0, tersimpan di `JINGSHAN_OSM_OUTLINES.json`
