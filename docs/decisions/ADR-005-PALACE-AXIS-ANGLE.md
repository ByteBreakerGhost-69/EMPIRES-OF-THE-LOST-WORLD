# ADR-005 — Sudut poros istana dan orientasi grid kota

- Status: **Proposed**. Pemilik memilih 2,2° sebagai dasar draf pada 23 Desember 2026; belum disetujui sebagai keputusan. Direvisi pada hari yang sama setelah rekonsiliasi bukti
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 00 (D-007), 02, 03, 14; ADR-002, ADR-012, ADR-015

## Konteks
D-007 memakai sekitar 2,5° ke barat dari utara geografis sebagai arah desain, "sambil menunggu sumber dan pencocokan peta". Pencocokan itu kini tersedia dan memberi angka lebih kecil. Sudut ini menentukan letak semua gerbang di poros, jadi harus dipilih sebelum gerbang selatan digambar.

## Pilihan yang dipertimbangkan

| | A. 2,2° (dasar draf) | B. 2,5° | C. 2,33° |
|---|---|---|---|
| Dasar | Garis lewat titik tengah gerbang dan aula | Angka di teks Baratta & Magli (2021); arah desain D-007 | Tabel 2 makalah yang sama, azimut 177°40′ |
| Kecocokan dengan garis sumbu yang diukur (2,08–2,25°) | Di dalam rentang | Di luar rentang | Sedikit di luar rentang |
| Kecocokan dengan rata-rata tembok istana (2,38°) | Selisih 0,18° | Selisih 0,12° | Selisih 0,05° |
| Yongdingmen dibanding pilihan A | – | 22 blok ke timur | 9 blok ke timur |
| Jarak istana dan parit ke Taman Timur | 38,9 blok | 34,5 blok | 37,0 blok |
| Tumpang tindih dengan situs lama yang dipertahankan | 1: Qianmen dengan Pasar | 1: sama | 1: sama |

Pilihan C ditambahkan setelah rekonsiliasi. Pilihan ini lebih cocok bila yang ditiru adalah tembok, bukan garis poros.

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
- **Grid 0° adalah keputusan desain, bukan fakta historis.** Jalan utama utara–selatan modern miring sekitar 1,65° ke barat; hanya sebagian jalan timur–barat yang mendekati mata angin. Teks permainan tidak boleh menyebut grid 0° sebagai grid Beijing yang asli.

## Bukti

Rincian, metode, dan data mentah ada di `11_MAP_GEOREFERENCE/AXIS_EVIDENCE_RECONCILIATION_REPORT.md`.

![Rekonsiliasi sudut poros](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/11_MAP_GEOREFERENCE/AXIS-EVIDENCE-RECONCILIATION.svg)

### Publikasi, dibaca lengkap

| Sumber | Nilai istana | Metode | Garis yang diukur |
|---|---|---|---|
| Sparavigna (2017) | 2 ± 0,15° | Google Earth, utara geografis | Tidak disebutkan |
| Baratta & Magli (2021), teks | 2,5° | Google Earth, utara geografis | Tidak disebutkan |
| Baratta & Magli (2021), Tabel 2 | **177°40′ = 2,33°** | Sama | Gambar 6 menampilkan persegi panjang tembok dan garis tengah pendek |

### Pengukuran proyek dengan satu metode

| Definisi | Sudut |
|---|---:|
| Garis sumbu 19 titik, 7,8 km | 2,17° |
| Garis sumbu tanpa Yongdingmen, bangunan 2004 | 2,08° |
| Garis sumbu di dalam istana | 2,17° |
| Ruas selatan / ruas utara | 2,25° / 2,07° |
| Dinding istana timur dan barat | 2,08° |
| Dinding istana utara dan selatan | 2,67° |
| Rata-rata keempat dinding | 2,38° |
| Sisa tembok Ming | 2,40° |

- **Data:** titik berat garis bangunan OpenStreetMap, WGS84, utara geografis. Ke-19 titik dihitung ulang dari koordinat mentah dan cocok dalam 0,18 m.
- **Uji tanpa kuadrat terkecil:** median 121 pasangan titik memberi 2,11°.
- **Proyeksi:** Web Mercator dan GCJ-02 tidak mengubah sudut secara berarti. Utara grid UTM akan memberi 1,78°, jadi tidak boleh dipakai.

### Mengapa kedua angka berbeda
1. Teks makalah menulis 2,5°, sedangkan tabelnya 2,33°. Selisih yang perlu dijelaskan tinggal 0,16°.
2. Istana tidak siku. Mengukur tembok memberi sekitar 2,4°; mengukur garis sumbu memberi sekitar 2,2°. Tabel makalah cocok dengan tembok, tetapi penulis tidak menyebut garisnya. **Penjelasan ini berkeyakinan sedang.**
3. Untuk bangunan yang sama, kedua makalah berselisih 0,3–1,2°. Beda sebesar itu wajar untuk pengukuran di layar.

### Alasan memilih 2,2°
1. Yang dibangun adalah garis lewat titik tengah gerbang dan aula. Semua pengukuran garis itu memberi 2,08–2,25°.
2. Nilainya berada di antara Sparavigna dan tabel Baratta & Magli.
3. Garis 7,8 km lebih tahan terhadap kesalahan posisi daripada istana 962 m.
4. Angka 2,5° tidak didukung data untuk garis sumbu, termasuk di makalah asalnya.

Simpangan RMS yang lebih kecil **bukan** dasar tunggal, karena semua titik berasal dari satu basis data.

## Ketidakpastian
- **Perkiraan kerja: 2,17° ± 0,1°.** Rentang wajar dengan semua sumber: 2,0–2,35°.
- **Keyakinan:** tinggi bahwa 2,5° terlalu besar untuk garis poros; sedang bahwa nilai terbaiknya tepat 2,2° dan bukan 2,1° atau 2,3°.
- **Yongdingmen paling berpengaruh** dan merupakan bangunan 2004 di fondasi lama.
- **Bangunannya bangunan masa kini**, jadi ini bukan bukti langsung kondisi 1790. Kedua peta periode menggambar poros tegak lurus dan tidak membantu.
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
1. **Arah badan Duanmen dan Tian'anmen, `UNRESOLVED`.** Denah sekarang menggambarnya sejajar grid. Bila diputar 2,2° mengikuti istana, jarak Duanmen ke Vault lama turun dari 32,0 menjadi 28,4 blok dan melanggar batas 32. Badan bangunan modern miring sekitar 1,8°, jadi bukti lebih mendukung versi yang diputar.
2. **Jalan utara usulan Z 1640, `UNRESOLVED`.** Jalan ini jatuh di antara perkiraan letak Menara Genderang (Z 1676) dan Menara Lonceng (Z 1624).
3. **Bentuk tembok istana, `UNRESOLVED`.** Rencana memakai persegi panjang siku; tembok aslinya tidak siku, dengan selisih sekitar 0,6°.
4. Pembulatan dan ukuran ganjil atau genap (ADR-012).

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
- `11_MAP_GEOREFERENCE/AXIS_EVIDENCE_RECONCILIATION_REPORT.md`, `axis_evidence_audit.py`, `AXIS_EVIDENCE_RAW.json`, `AXIS_CONTROL_POINTS_AUDIT.csv`, `AXIS_DEFINITIONS_COMPARISON.csv`
- `11_MAP_GEOREFERENCE/HISTORIC_TO_GAME_COORDINATE_REPORT.md`, bagian 5
- Sparavigna, A. C. (2017), *Magnetic Compasses and Chinese Architectures*, https://arxiv.org/abs/1709.07056
- Baratta, N. C. & Magli, G. (2021), https://doi.org/10.1007/s00004-021-00555-y
- OpenStreetMap © kontributor OpenStreetMap, ODbL 1.0. Berkas CSV dan JSON memuat data turunannya.
