# ADR-008 — Jingshan dan ruang utara istana

- Status: **Proposed**, menunggu persetujuan pemilik proyek
- Riwayat, 23 Desember 2026: draf +6; +24 pilihan pemilik; audit toleransi; **+18 dengan lereng 1:2** dipilih sebagai usulan utama; optimasi tata ruang; pemilik memilih **Alternatif 2**; audit penyelesaian; pemilik menyetujui **halaman luar samping Shouhuang** masuk rancangan. Belum Accepted
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 02 §6; ADR-001, 002, 005, 012; `docs/00`, `docs/02`

## Konteks
ADR-002 mewajibkan uji ruang utara untuk Jingshan, Menara Genderang, dan Menara Lonceng. Dari tembok kota ke tembok istana ada 859 blok, tetapi hanya 751 blok sampai moat.

Jingshan (景山) adalah **bukit buatan** dengan tinggi relatif asli 45,7 m. Proyek membatasi relief alami 6 blok per 128 dan pad lokal sampai Y 72, jadi tingginya memerlukan keputusan tegas.

Tiga bangunan yang berdiri pada 1790 belum ada di data proyek: **Di'anmen**, **gerbang Shouhuang** (寿皇门), dan **Qiwang Lou** (绮望楼).

## Pilihan yang dipertimbangkan

### Tinggi bukit, dengan letak Alternatif 2

| | **+18 (usulan)** | +24 | +46 |
|---|---|---|---|
| Puncak | **Y 82** | Y 88 | Y 110 |
| Dinding penahan utara / selatan; batas 8 | **7 / 5** | 13 / 11 | 35 / 33 |
| Bangunan yang tertimpa | **Tidak ada** | Tidak ada | Aula Shouhuang dan moat |
| Tanah timbunan, blok | **144.334** | 240.970 | 771.376 |
| Blok per meter tegak | **0,39** | 0,53 | 1,01 |

### Tata ruang di selatan aula Shouhuang

| | 0, tanpa ceruk | 1, satu ceruk | **2, dua ceruk (dipilih)** | 3, dua ceruk, halaman 32 |
|---|---:|---:|---:|---:|
| Halaman, akses, dan moat sekaligus | Tidak | Ya | **Ya** | Ya |
| Halaman aula–gerbang | 16 | 24 | **24** | 32 |
| Dinding penahan utara / selatan | 0 / 0 | 0 / 9 | **7 / 5** | 7 / 7 |
| Sisa di selatan setelah ketiganya | −2 | 2 | **6** | 2 |
| Bukit bergeser | 0 | 12 | **0** | 8 |

![Perbandingan tinggi](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/14_NORTH_AXIS/JINGSHAN-HEIGHT-COMPARISON.svg)

![Perbandingan tata ruang](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/14_NORTH_AXIS/LAYOUT-OPTIONS-MAP.svg)

## Usulan keputusan

### 1. Tinggi +18 blok, puncak Y 82, lereng 1:2
- **Skala desain yang dimampatkan**, sekitar 0,39 blok per meter. Bukan rekonstruksi 1:1 dari 45,7 m (46 blok), dan bukan skala istana 1,6 (73 blok).
- Tidak boleh ditulis sebagai tinggi historis.
- Posisi bukit tidak bergeser: Wanchun di (2341, 2062).

### 2. Lima puncak yang menyatu, lima paviliun

| Dari barat ke timur | Blok pusat lokal | Tinggi | Puncak datar |
|---|---|---:|---:|
| Fulan Ting 富览亭 | (2246, 2062) | +10 | 21 × 21 |
| Jifang Ting 辑芳亭 | (2288, 2062) | +14 | 25 × 25 |
| **Wanchun Ting 万春亭** | **(2341, 2062)** | **+18** | 27 × 27 |
| Guanmiao Ting 观妙亭 | (2394, 2062) | +14 | 25 × 25 |
| Zhoushang Ting 周赏亭 | (2436, 2062) | +10 | 21 × 21 |

Pelana di antaranya 7, 9, 9, dan 7 blok, sehingga terbaca sebagai satu bukit. Jarak antarpuncak dirapatkan dari jarak modern; tinggi puncak samping adalah asumsi.

### 3. Dua ceruk dengan dinding penahan

| | Utara | Selatan |
|---|---:|---:|
| Letak muka dinding, Z lokal | 2027 | 2102 |
| Tinggi terbesar | **7** | **5** |
| Tinggi di ujung, dekat tangga | 4 | 2 |
| Panjang | 57 | 57 |
| Badan batu | 3 | 2 |
| Telapak di bawah bukit, lebar × tebal | 11 × 2 | 9 × 2 |
| Dasar telapak | Y 62 | Y 62 |

- Tinggi 7 dan 5 adalah **batas maksimum**. Dinding hanya boleh ada di dua ceruk itu.
- **Wajib ada:** saluran bibir, lapisan kedap, lapisan pengering, pipa pengumpul, lubang air tiap 4 blok, dan dua keluaran ke moat.
- Dasar saluran di kaki dinding Y 63, satu blok di atas dasar telapak.
- **Status dinding: rancangan awal, belum terbukti aman.** Tanah, daya dukung, dan muka air belum diverifikasi.

![Rincian dinding](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/14_NORTH_AXIS/RETAINING-WALL-DETAIL.svg)

### 4. Letak kerja objek

| Objek | Ukuran X × Z | Blok pusat lokal | Dunia | Keadaan |
|---|---:|---|---|---|
| Menara Lonceng | 53 × 57 | (2321, 1559) | (23821, −3441) | Tidak digeser |
| Menara Genderang | 85 × 57 | (2327, 1697) | (23827, −3303) | Tidak digeser |
| Jalan lingkar utara | koridor 33 | Z 1792 | Z −3208 | Tidak digeser |
| Di'anmen | 61 × 21, perkiraan | (2334, 1880) | (23834, −3120) | Tidak digeser |
| Shouhuang Dian | 143 × 41 | (2336, 1947) | (23836, −3053) | Tidak digeser |
| **Gerbang Shouhuang** | 43 × 23 | **(2338, 2003)** | (23838, −2997) | Letak kerja Alternatif 2 |
| **Qiwang Lou** | 33 × 17 | **(2343, 2113)** | (23843, −2887) | Letak kerja Alternatif 2 |

Forbidden City tetap di (2378, 3033).

![Denah Alternatif 2](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/14_NORTH_AXIS/JINGSHAN-SITE-PLAN.svg)

### 5. Ruang yang dijaga

| Kebutuhan | Ukuran | Keadaan |
|---|---:|---|
| Halaman Shouhuang | 24 | Terpenuhi, tanpa cadangan |
| Jalur pemeliharaan keliling bukit | 9 | Terpenuhi, tanpa cadangan |
| Jalan selatan | 21 | Terpenuhi |
| Pelebaran moat | 6 | Tempatnya disediakan; pelebarannya diputuskan di ADR-007 |
| **Cadangan selatan** | **6** | **Tidak boleh dipakai untuk bangunan baru** |

Cadangan 6 blok hanya untuk koreksi: lebar moat, arah badan bangunan, atau dinding. Pemakaiannya memerlukan persetujuan pemilik.

### 6. Pengecualian relief, khusus Jingshan
- Berlaku **hanya** untuk lahan X 2218–2465, Z 2015–2110 (dunia X 23718–23965, Z −2985 sampai −2890).
- Relief alami maksimum **6 blok per 128 dan 12 per 512 tetap berlaku** untuk semua terrain lain. Batas pad Y 58–72 juga tetap.
- Lereng 1:2 boleh terputus hanya oleh dua dinding di bagian 3.
- Bukan preseden.

### 7. Pengecualian jarak, khusus aula dan gerbang Shouhuang
> Jarak bersih antara aula Shouhuang dan gerbang Shouhuang boleh kurang dari 32 blok, paling sedikit **23 blok kosong** antara muka luar kedua footprint setelah rotasi dan rasterisasi.

- **Aturan umum 32 blok tidak berubah.** Aturan itu tetap berlaku untuk semua pasangan lain, termasuk kompleks Shouhuang terhadap Di'anmen dan Qiwang Lou.
- **Dasarnya:** `docs/29` menulis jarak 32 blok untuk bangunan besar yang **berdiri sendiri**. Aula dan gerbang adalah satu kompleks bertembok dengan satu halaman. Jarak aslinya 50,2 m, dan pemampatan jarak di luar istana sudah ditetapkan ADR-001.
- **Pembanding di dalam proyek:** pada ukuran usulan ADR-014, Qianqing Gong ke Jiaotai Dian 20 blok dan Jiaotai Dian ke Kunning Gong 15 blok.
- **Alternatif tanpa pengecualian** adalah tata ruang 3.

| Pasangan | Arah badan | Jarak antarbatas footprint | Blok kosong |
|---|---|---:|---:|
| **Aula – gerbang** | Sejajar grid | 24,00 | 24 |
| | Keduanya mengikuti sumbu | 24,04 | 23 |
| | Hanya aula diputar | 23,22 | 23 |
| | Hanya gerbang diputar | 23,18 | 23 |
| Di'anmen – aula | Sejajar grid / paling kecil setelah rotasi | 36,00 / 34,84 | 36 / 35 |
| Gerbang – Qiwang Lou | Sejajar grid / paling kecil setelah rotasi | 90,00 / 89,37 | 90 / 89 |

Kedua pengecualian baru berlaku setelah ADR ini `Accepted` **dan** diff masing-masing disetujui terpisah.

### 8. Kompleks Shouhuang: sebagian, belum lengkap
**Kompleks Shouhuang belum selesai dirancang.** Rancangan ini memuat aula, gerbang, halaman dalam, dan halaman luar di sisi barat, timur, serta utara. Sisi selatannya tidak tertampung.

**Masuk rancangan**
- **Halaman luar samping:** barat dan timur, masing-masing 27 blok lebar, dihubungkan jalur utara 13 blok. Tembok luarnya 239 × 93 blok, X 2217–2456, Z 1912–2005.
- **Tujuh bangunan pendukung** dan **dua pintu samping** di tembok selatan:

| No. | Bagian | Ukuran | Pusat lokal | Dasar nama | Dasar ukuran | Dasar letak |
|---:|---|---:|---|---|---|---|
| 1 | Dapur suci (神厨) | 9 × 35 | (2226, 1949) | Sumber sekunder | Peta modern | Sumber sekunder |
| 2 | Gudang suci (神库) | 9 × 35 | (2446, 1949) | Sumber sekunder | Peta modern | Sumber sekunder |
| 3 | Paviliun sumur barat (井亭) | 9 × 9 | (2226, 1922) | Sumber sekunder | **Asumsi desain** | Sumber sekunder |
| 4 | Paviliun sumur timur (井亭) | 9 × 9 | (2446, 1922) | Sumber sekunder | **Asumsi desain** | Sumber sekunder |
| 5 | "Bangunan sudut barat daya" | 13 × 29 | (2226, 1985) | **Asumsi desain** | Peta modern | Peta modern |
| 6 | "Bangunan sudut tenggara" | 13 × 29 | (2446, 1985) | **Asumsi desain** | Peta modern | Peta modern |
| 7 | Paviliun kurban (宰牲亭) | 9 × 9 | (2466, 1984) | Sumber sekunder | **Asumsi desain** | Sumber sekunder |
| – | Dua pintu samping | lebar 5 | X 2238 dan 2434 | Sumber sekunder | **Asumsi desain** | **Asumsi desain** |

- **Tidak satu pun dasar itu bukti langsung dari tahun 1790.** "Sumber sekunder" dibaca lewat ringkasan pencarian. "Peta modern" adalah garis OpenStreetMap yang dicocokkan dari letak dan bentuk.
- Nama dan ukuran bertanda **asumsi desain** boleh diganti bila ada sumber, tanpa membuka kembali keputusan tata ruang.
- Tidak ada bangunan atau fasilitas lain yang digeser.

**Jarak.** Ketujuh bangunan berjarak 32 blok atau lebih dari aula, gerbang, Di'anmen, dan Qiwang Lou. **Aturan umum 32 blok tidak berubah dan pengecualian 23 blok tidak diperluas.** Antarsesamanya ada yang hanya 4–5 blok; mereka diperlakukan sebagai bangunan pendukung kecil di dalam satu kompleks, dan klasifikasi itu asumsi desain.

**Pengorbanan desain yang terdokumentasi (`EXPANDED_CANON`)**

| Bagian yang tidak tertampung | Sebab |
|---|---|
| Halaman luar selatan dan lapangan gapura | Perlu 138 blok di selatan gerbang; yang ada jalur 9 dan saluran 3 |
| Gapura selatan (牌坊) dan pintu utama selatan (砖城门) | Sama |
| Dua aula samping (配殿) | Perlu halaman 39 blok; tersedia 34 |
| Dua paviliun prasasti (碑亭) | Hanya 3–4 blok dari aula; perlu pengecualian baru |
| Dua aula sayap (朵殿) | Menempel pada aula; perlu pengecualian baru |

Halaman dalam juga dimampatkan menjadi 24 blok, 30% dari 80 blok pada skala istana.

**Gapura barat dan timur (牌坊): `OPTIONAL / UNRESOLVED`**
- Keputusan pemilik, 23 Desember 2026: keduanya **bukan bagian rancangan utama**.
- Tidak ada lahan yang dialokasikan, dan tidak ada bangunan yang boleh digeser demi keduanya.
- Boleh dipertimbangkan kembali bila ditemukan bukti historis atau kebutuhan tata ruang yang kuat, lewat persetujuan pemilik.
- Kedua pintu samping tetap masuk rancangan dan tidak bergantung pada gapura.

![Denah akhir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/14_NORTH_AXIS/ALTERNATIVE-2-FINAL-PLAN.svg)

### 9. Syarat yang diminta dari ADR-007
1. Muka air normal moat tidak lebih dari Y 62. Pada Y 62 saluran **tidak punya ruang bebas**; Y 61 memberi 1 blok.
2. Muka air tertinggi saat banjir tidak lebih dari Y 63.
3. Katup satu arah di kedua keluaran, dan pelimpah moat.

Bila tidak bisa dipenuhi, bagian 3 dan drainase ditinjau kembali.

### Yang tidak diputuskan di sini
Arah badan bangunan, ukuran akhir Di'anmen, tembok Imperial City dan tembok kompleks Shouhuang, tembok utara Inner City, rincian jalan lingkar, gerbang barat Z 3465, Beishangmen, danau, lebar akhir, muka air, dan kedalaman moat. Keputusan ini bukan izin membangun.

## Alasan dan bukti

| Uji | Hasil |
|---|---|
| Lereng | 1:2 di luar dinding; beda tinggi antarblok paling besar 1 |
| Jalur pemeliharaan | Lebar 9 blok, **menerus** mengelilingi bukit di sisi barat dan timur |
| Jalur pengunjung | Keempat tangga terjangkau dari jalan selatan lewat jalur selebar 5 blok atau lebih |
| Tangga | Lebar 5, ruas tertinggi 9 blok; tiga anak tangga pertama di utara memakai balok penuh |
| Drainase | Tidak terputus dan tidak ada cekungan; jalur terpanjang 265 blok turun 2 blok |
| Dinding, pengering bekerja | Geser 1,72 dan 1,71; guling 5,05 dan 5,12 (utara dan selatan); patokan 1,5 dan 2,0 |
| Dinding, pengering tersumbat penuh | Geser 1,10 dan 1,12; patokan ekstrem 1,1. **Tepat di batas** |
| Longsoran di bawah dinding, tanah basah | 1,17 dan 1,11 pada sudut geser 30°; bergantung pada mutu tanah |
| Tekanan di kaki dinding | 291–342 kPa utara dan 226–263 kPa selatan; **daya dukung tanah belum diketahui** |
| Pandangan | Dari Wanchun aula istana tertutup Shenwumen; Taihe Dian terlihat dari Zhoushang dan sudut timur Guanmiao |

Angka dinding adalah **hitungan dengan asumsi**, 1 blok = 1 m, bukan verifikasi. Yang terverifikasi hanya geometrinya: letak, tinggi, jarak, jalur, dan sambungan saluran. Di Minecraft dinding tidak menahan beban.

![Penampang akhir](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/14_NORTH_AXIS/ALTERNATIVE-2-FINAL-SECTION.svg)

![Penampang poros](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/14_NORTH_AXIS/JINGSHAN-HEIGHT-SECTION.svg)

![Denah ruang utara](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/14_NORTH_AXIS/NORTH-AXIS-PLAN.svg)

## Akibat
- Halaman dan jalur pemeliharaan tepat cukup. Memperbesar salah satunya memerlukan tinjauan ulang.
- Kompleks Shouhuang tidak lengkap dan dimampatkan. Pengorbanannya ada di bagian 8 dan tidak boleh ditulis sebagai susunan historis.
- Pandangan dari Wanchun ke atap Menara Genderang hilang, dan Qiwang Lou menutupi Wanchun dari tepi moat di poros.
- Moat hanya bisa melebar 6 blok, karena jaraknya ke Taman Timur 38 dan batasnya 32 (ADR-002).

## Migrasi dan rollback
Dua diff disiapkan terpisah. **Keduanya belum diterapkan** dan hanya menambah baris.

| Diff | Isi | File |
|---|---|---|
| `docs/reports/ADR-008-PROPOSED-JINGSHAN-EXCEPTION.patch` | Pengecualian relief dan dua dinding | `CLAUDE.md`, `WORLD_LAYOUT_MASTER.json` |
| `docs/reports/ADR-008-PROPOSED-SHOUHUANG-CLEARANCE.patch` | Pengecualian jarak aula–gerbang | `WORLD_LAYOUT_MASTER.json` |

- Aturan relief juga tertulis di `docs/00`, `docs/02`, dan `START_HERE_PROMPT.md`. Rujukan silangnya diusulkan terpisah.
- Rollback: `git apply -R` pada patch yang bersangkutan, lalu status `Superseded`. File studi tetap disimpan.

## Kriteria penerimaan
- Permukaan bukit tidak melebihi Y 82 dan tidak keluar dari lahan di bagian 6.
- Lereng tidak lebih curam dari 1:2, kecuali kedua dinding.
- Dinding utara tidak lebih dari 7 blok dan dinding selatan tidak lebih dari 5, keduanya dengan sistem pengering lengkap.
- Sebelum dinding dibangun: ADR-007 disahkan, tanah disurvei, dan air, jalur, serta bahannya diuji di dunia uji.
- Pelana antarpuncak paling rendah setengah tinggi puncak tetangganya yang lebih rendah.
- Jalur 9 blok mengelilingi bukit tanpa terputus, dan keempat tangga terjangkau.
- Saluran tersambung sampai moat, tanpa cekungan.
- Cadangan 6 blok di selatan bebas dari bangunan baru.
- Ketujuh bangunan pendukung tetap 32 blok atau lebih dari aula dan gerbang Shouhuang.
- Dokumen dan blueprint menandai setiap nama dan ukuran yang masih asumsi desain.
- Jarak minimal 32 blok antarbangunan besar, kecuali aula–gerbang Shouhuang, dan 64 blok antara kedua menara.
- Tidak ada blok jatuh tanpa penopang di lereng.
- Jalur naik bisa dilalui NPC, dibuktikan di dunia uji.
- Backup, prototipe, dan uji rollback sebelum pembangunan.
- Dibuka kembali bila lokasi istana, lebar moat, garis utara Imperial City, atau tembok utara Inner City berubah.

## Rujukan
- `14_NORTH_AXIS/ALTERNATIVE-2-FINAL-AUDIT.md`: dinding, moat, dan kompleks Shouhuang
- `14_NORTH_AXIS/NORTH-LAYOUT-OPTIMIZATION.md`: pilihan tata ruang, jarak, dan sirkulasi
- `14_NORTH_AXIS/NORTH-AXIS-STUDY-REPORT.md`: ruang utara, sumber sejarah, dan garis pandang
- ADR-001, ADR-002, ADR-005, ADR-012, ADR-014
- `13_SITE_SELECTION/NORTH-RING-REPLACEMENT-PLAN.md`
