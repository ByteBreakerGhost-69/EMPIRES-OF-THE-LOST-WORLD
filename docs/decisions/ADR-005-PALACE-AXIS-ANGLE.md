# ADR-005 — Sudut poros istana dan orientasi grid kota

- Status: **Proposed**. Pemilik memilih 2,2° sebagai dasar draf pada 23 Desember 2026; belum disetujui sebagai keputusan
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 00 (D-007), 02, 03, 14; ADR-002, ADR-012, ADR-015

## Konteks
D-007 memakai sekitar 2,5° ke barat dari utara geografis sebagai arah desain, "sambil menunggu sumber dan pencocokan peta". Pencocokan itu kini tersedia dan memberi angka lebih kecil. Sudut ini menentukan letak semua gerbang di poros, jadi harus dipilih sebelum gerbang selatan digambar.

## Pilihan yang dipertimbangkan

| | A. 2,2° (dasar draf) | B. 2,5° |
|---|---|---|
| Dasar | 19 titik kontrol proyek; pengukuran citra Sparavigna (2017) | Makalah Baratta & Magli (2021); arah desain D-007 |
| Simpangan terhadap 19 titik, RMS / terbesar | 2,95 m / 6,92 m | 9,54 m / 22,57 m |
| Simpangan terhadap 11 titik istana, RMS / terbesar | 0,94 m / 1,63 m | 1,89 m / 3,65 m |
| Garis miring bergeser satu blok setiap | 26 blok | 23 blok |
| Jarak istana dan parit ke Taman Timur | 38,9 blok | 34,5 blok |
| Jarak Wumen ke Vault lama | 37,0 blok | 36,6 blok |
| Tumpang tindih dengan situs lama yang dipertahankan | 1: Qianmen dengan Pasar | 1: sama |

## Usulan keputusan
1. Istana dan poros upacara memakai **2,2° ke barat dari utara geografis**, dengan titik putar di pusat Kandidat C, lokal (2378, 3033).
2. Grid jalan kota tetap **0°**.
3. Garis miring dirasterkan dengan perbandingan 1:26, setara 2,203°. Selisihnya 0,07 blok sepanjang 1.550 blok. Aturan pembulatan disahkan di ADR-012.

## Tiga kerangka orientasi

| Kerangka | Sudut | Berlaku untuk | Tidak berlaku untuk |
|---|---:|---|---|
| `PALACE` | 2,2° | Tembok istana, parit, empat gerbang istana, dan semua bangunan di dalamnya | Apa pun di luar parit |
| `AXIS` | Garis 2,2° | Titik pusat Duanmen, Tian'anmen, Daqingmen, Zhengyangmen, Yongdingmen, plaza T, dan jalan Qianmen | Jalan kota lain |
| `CITY_GRID` | 0° | Tembok Inner City dan Outer City, garis Imperial City, Xuanwumen, Chongwenmen, jalan distrik, dan parcel | Istana dan poros |

- Zhengyangmen dan Yongdingmen memadukan dua kerangka: **letaknya** di poros, **badannya** sejajar tembok kota 0°.
- Delapan elemen grid diperiksa pada kedua sudut. Semuanya tetap di koordinat yang sama.
- Menurut catatan proyek atas R-010, grid jalan yang diukur di makalah itu mendekati mata angin, dalam 40 menit busur.

## Bukti

### Titik kontrol
- **Data:** 19 bangunan di poros, dari Yongdingmen sampai Menara Lonceng, sepanjang 7.768 m. Sumbernya garis bangunan OpenStreetMap, tersimpan di `CONTROL_POINTS.csv`.
- **Acuan:** meter terhadap 39,9168° LU dan 116,3908° BT. Koordinat berbasis WGS84, jadi utaranya geografis, bukan magnetik.
- **Metode:** garis lurus dengan kuadrat terkecil ortogonal; galat baku dari residual; uji keluarkan satu titik.

| Kelompok | Titik | Panjang | Sudut | Galat baku | Keluarkan satu titik | RMS | Terbesar |
|---|---:|---:|---:|---:|---|---:|---:|
| **Seluruh poros** | 19 | 7.768 m | **2,170°** | 0,025° | 2,079–2,192° | 2,83 m | 6,34 m |
| Dalam istana | 11 | 962 m | 2,166° | 0,063° | 2,076–2,213° | 0,93 m | 1,40 m |
| Wumen ke selatan | 5 | 4.575 m | 2,250° | 0,042° | 2,032–2,258° | 2,12 m | 4,21 m |
| Shenwumen ke utara | 5 | 2.232 m | 2,071° | 0,041° | 2,032–2,105° | 1,13 m | 1,50 m |
| Di luar istana saja | 8 | 7.768 m | 2,163° | 0,028° | 2,088–2,177° | 2,86 m | 5,45 m |

Hasil terbaik adalah **2,17°**. Angka 2,2° adalah pembulatannya. Residual setiap titik pada 2,17°, 2,2°, dan 2,5° ada di `AXIS_ANGLE_RESIDUALS.csv`. Pada 2,5°, simpangan membesar ke kedua ujung poros: −22,6 m di Yongdingmen dan +20,4 m di Menara Genderang.

### Sumber terpublikasi

| Sumber | Nilai | Cara ukur | Status baca |
|---|---|---|---|
| Sparavigna (2017), arXiv 1709.07056 | Istana 2 ± 0,15° ke barat; Temple of Heaven sekitar 2° | Citra Google Earth | Dibaca lewat ekstraksi teks; pracetak |
| Baratta & Magli (2021), R-010 | Istana dan sisa tembok Ming 2,5° ke barat | Citra satelit, menurut ringkasan pencarian | **Tidak bisa dibuka ulang**; angka dari catatan proyek |

### Mengapa kedua angka berbeda
Penyebabnya **belum terverifikasi**. Pengukuran proyek sebelumnya memberi sisi utara dan selatan istana 2,7°, sedangkan sisi timur dan barat 2,1°. Istana tidak persis siku, jadi hasilnya bergantung pada sisi yang diukur. Itu mungkin menjelaskan 2,5°, tetapi metode makalah perlu dibaca dulu.

## Ketidakpastian
- **Perkiraan kerja: 2,17° ± 0,1°.** Rentang ini mencakup beda antar-ruas (2,07–2,25°) dan lebih jujur daripada galat baku 0,025°. Nilai 2,2° masuk; 2,5° tidak.
- **Istana saja tidak cukup untuk memutuskan.** Bila setiap titik ujung meleset 2 m, sudut dari 962 m bisa bergeser 0,24°. Yang membedakan kedua pilihan adalah panjang poros kota. Angka 2 m ini asumsi, bukan ketelitian resmi OpenStreetMap.
- **Bangunannya bangunan masa kini.** Beberapa dibangun ulang setelah 1790, jadi ini bukan bukti langsung kondisi 1790.
- **Kedua peta periode tidak membantu.** Peta itu menggambar poros tegak lurus.
- **2,2° tidak boleh ditulis sebagai angka historis resmi** di teks permainan atau museum.

## Dampak koordinat

![Perbandingan poros 2,2° dan 2,5°](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/11_MAP_GEOREFERENCE/AXIS-ANGLE-COMPARISON.svg)

Koordinat lokal kota (X, Z). Dunia = X + 21500, Z − 5000. Daftar lengkap beserta koordinat dunia ada di `AXIS_ANGLE_COORDINATES.csv`.

| Titik | 2,2° | 2,5° | Perubahan | Kerangka |
|---|---|---|---|---|
| Pusat istana | (2378, 3033) | (2378, 3033) | tetap | `PALACE` |
| Tembok istana, barat laut | (1749, 2282) | (1745, 2285) | (+4, −3) | `PALACE` |
| Tembok istana, timur laut | (2948, 2236) | (2944, 2233) | (+4, +3) | `PALACE` |
| Tembok istana, tenggara | (3007, 3784) | (3011, 3781) | (−4, +3) | `PALACE` |
| Tembok istana, barat daya | (1808, 3830) | (1812, 3833) | (−4, −3) | `PALACE` |
| Parit luar, tenggara | (3111, 3880) | (3116, 3877) | (−5, +3) | `PALACE` |
| Shenwumen, garis tembok | (2348, 2259) | (2344, 2259) | (+4, 0) | `PALACE` |
| Wumen, garis tembok | (2408, 3807) | (2412, 3807) | (−4, 0) | `PALACE` |
| Donghuamen, garis tembok | (2999, 3574) | (3002, 3570) | (−3, +4) | `PALACE` |
| Xihuamen, garis tembok | (1800, 3615) | (1803, 3618) | (−3, −3) | `PALACE` |
| Taihe Dian | (2381, 3177) | (2382, 3177) | (−1, 0) | `PALACE` |
| Qianqing Gong | (2359, 2668) | (2357, 2668) | (+2, 0) | `PALACE` |
| Duanmen, pusat | (2426, 4285) | (2433, 4285) | (−7, 0) | `AXIS` |
| Tian'anmen, pusat | (2432, 4448) | (2440, 4448) | (−8, 0) | `AXIS` |
| Daqingmen, pusat | (2461, 5182) | (2472, 5182) | (−11, 0) | `AXIS` |
| Zhengyangmen, pusat | (2473, 5501) | (2486, 5501) | (−13, 0) | `AXIS` |
| Yongdingmen, pusat | (2541, 7265) | (2563, 7265) | (−22, 0) | `AXIS` |
| Jalan Qianmen, ujung utara | (2474, 5519) | (2487, 5519) | (−13, 0) | `AXIS` |
| Jalan Qianmen, ujung selatan | (2540, 7250) | (2562, 7250) | (−22, 0) | `AXIS` |
| Poros di tembok utara Inner City | (2315, 1400) | (2307, 1400) | (+8, 0) | `AXIS` |
| Xuanwumen dan Chongwenmen | X 1466 dan 3584 | sama | tetap | `CITY_GRID` |
| Tembok Inner City dan Outer City | – | – | tetap | `CITY_GRID` |

- **Di dalam istana**, tidak ada bangunan yang bergeser lebih dari 4 blok per sumbu.
- **Tembok kota tidak bergeser**, tetapi bukaan Zhengyangmen dan Yongdingmen di tembok itu ikut bergeser.
- **Altar** ikut bergeser bila letaknya dihitung terhadap poros: Hall of Prayer −19, Circular Mound −21, dan Altar of Agriculture −21 blok. Letaknya sendiri masih `UNRESOLVED`.
- **Menara Genderang dan Lonceng** `UNPLACED`. Indikasinya di sekitar X 2325, Z 1624–1676. Jalan utara usulan (Z 1640) jatuh di antaranya, jadi jalan itu perlu ditinjau.

## Hal yang masih terbuka
1. **Arah badan Duanmen dan Tian'anmen.** Denah sekarang menggambarnya sejajar grid. Bila diputar 2,2° mengikuti istana, jarak Duanmen ke Vault lama turun dari 32,0 menjadi 28,4 blok dan melanggar batas 32. Pada 2,5° menjadi 27,9.
2. Makalah R-010 perlu dibaca ulang untuk mengetahui sisi mana yang diukur.
3. Pembulatan dan ukuran ganjil atau genap (ADR-012).

## Migrasi dan rollback
**Belum ada yang diubah.** Data kanonis, blueprint lama, D-007, dan file usulan paket masih memakai nilai semula.

Bila disetujui, perubahan ini dibuat dalam satu commit terpisah:
- `CAPITAL_MASTERPLAN_PROPOSAL.json`, `PALACE_GATE_COORDINATE_EXAMPLE.json`, dan `transform_palace_coordinates.py`
- PRD 03 dan 14, legenda blueprint, serta catatan D-007
- nilai bawaan `--theta` di skrip `11_MAP_GEOREFERENCE`, lalu gambar Kandidat C dan denah ibu kota dibuat ulang

Kandidat C tetap `PROVISIONAL` sampai ADR-002 disetujui. Rollback: `git revert` commit tersebut dan status ADR ini menjadi `Rejected` atau `Superseded`.

## Kriteria penerimaan
- Pusat semua gerbang di poros berjarak paling jauh 1 blok dari garis 2,2°.
- Tidak ada elemen `CITY_GRID` yang bergeser.
- Jarak minimal 32 blok terpenuhi, termasuk untuk arah badan Duanmen yang dipilih.
- Segmen tembok miring 1:26 lolos uji di game: tanpa celah, dan parit tidak bocor.

## Rujukan
- `11_MAP_GEOREFERENCE/axis_angle_comparison.py`, `AXIS_ANGLE_COORDINATES.csv`, `AXIS_ANGLE_RESIDUALS.csv`, `AXIS-ANGLE-COMPARISON.svg`
- `11_MAP_GEOREFERENCE/HISTORIC_TO_GAME_COORDINATE_REPORT.md`, bagian 5
- Sparavigna, A. C. (2017), *Magnetic Compasses and Chinese Architectures*, https://arxiv.org/abs/1709.07056
- Baratta, N. C. & Magli, G. (2021), https://doi.org/10.1007/s00004-021-00555-y
- OpenStreetMap © kontributor OpenStreetMap, ODbL 1.0. Kedua CSV memuat data turunannya.
