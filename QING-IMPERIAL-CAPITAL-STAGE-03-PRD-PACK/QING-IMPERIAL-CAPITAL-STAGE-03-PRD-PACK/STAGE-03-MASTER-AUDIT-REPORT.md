# STAGE 03 — MASTER AUDIT REPORT

**Proyek:** EMPIRES OF THE LOST WORLD, Ibu Kota Kekaisaran Qing
**Tanggal audit:** 23 Desember 2026
**Commit yang diaudit:** `4c22697`, ditambah folder Stage 03 yang belum masuk Git
**Status laporan:** FINAL, dengan keputusan pemilik sampai 23 Desember 2026 (bagian 16)
**Sifat:** audit dan rekomendasi. Tidak ada file kanonis, PRD, aset, mod, atau blok dunia yang diubah. Satu-satunya file yang ditambahkan ke repository adalah laporan ini.

---

## 1. Ringkasan

### Status keseluruhan: BELUM SIAP DIBANGUN

Arah desain Stage 03 bisa dipakai, dan aritmetika pembagian zona 5.000 × 10.000 benar. Namun paket ini masih berupa konsep: dari 44 catatan bangunan, tidak satu pun punya koordinat, ukuran, atau sumber. Dua diagramnya juga memuat kesalahan tata letak.

| Bidang | Status | Alasan singkat |
|---|---|---|
| Amplop kota 5.000 × 10.000 | Lolos | Cocok persis dengan envelope Bedrock Qing |
| Pembagian 8 zona | Lolos aritmetika | 47.040.000 + 2.960.000 = 50.000.000 blok², tanpa tumpang tindih |
| Posisi Forbidden City | Konflik | Wumen jatuh tepat di atas Imperial Vault lama |
| Poros kota | Konflik | Poros jalan X=2500 meleset sekitar 134 blok dari Wumen |
| Blueprint kota | Gagal | Outer Court dan Imperial Garden terbalik utara–selatan |
| Blueprint Forbidden City | Gagal | Urutan aula, sungai, dan Enam Istana Timur salah |
| Registri bangunan | Gagal kontrak data | Memuat 8 field, sedangkan PRD 10 mewajibkan 20 lebih |
| Sistem air | Belum dirancang | Tidak ada geometri, inlet, atau outlet |
| Kompleks bawah tanah | Belum dirancang | Prinsipnya benar, tetapi tidak ada amplop atau penampang |
| Arsitektur multikultural | Baru aturan gaya | Tidak ada satu pun situsnya di data |
| 112 NPC, `.blend`, Stage 02 | Aman | Tidak disentuh, dan stack Fabric tidak perlu diganti |

### Lima keputusan yang paling menentukan

1. **Nasib Vault dan History Hall lama.** Rekomendasi: tandai `SUPERSEDED` dan simpan catatannya. Belum ada yang dibangun, jadi biayanya hanya perubahan dokumen.
2. **Poros kota.** Rekomendasi: jalan upacara mengikuti poros istana yang miring; jalan lain tetap kardinal.
3. **Skala.** Istana diusulkan sekitar 1,6 blok per meter, Inner City hanya sekitar 0,56. Perbedaan ini harus dipilih secara sadar.
4. **Bukit Jingshan.** PRD 02 mencantumkannya, tetapi tingginya bertentangan dengan aturan dataran rendah.
5. **Lebar jalan utama.** Ada empat angka berbeda. Rekomendasi: 41 blok, sesuai PRD 04 dan keputusan pemilik 16 Desember 2026.

---

## 2. Cakupan, metode, dan batas

**Dibaca:** `CLAUDE.md`, dokumen akar, PRD 00–32 (kecuali 07 Mongol dan 09 kuil/puzzle, di luar cakupan Qing), blueprint Qing 00–06 dan 11–13, tiga master JSON, registri struktur, skill lokal yang relevan, dan seluruh isi paket Stage 03. Untuk Stage 02 dibaca laporan penerimaan akhir, registri karakter, dan petunjuk mod.

**Dijalankan:**

| Pemeriksaan | Hasil |
|---|---|
| Validator Stage 03, pada salinan terpisah | PASS, isi keluaran sama dengan yang ada di paket |
| Validator V3 di repository kerja | **GAGAL**: 4 file `log.json` di `mod-java/build/prod/*/downloads/` bukan JSON valid. Pemeriksaan lain lolos (462) |
| Validator V3 pada salinan bersih dari Git (dokumen dan data) | PASS, 463 pemeriksaan |
| Validator V3 pada salinan bersih + paket Stage 03 | PASS, 463 pemeriksaan |
| Hitung ulang geometri, tabrakan poligon, dan poros | Lihat bagian 5 |
| Batas tinggi Minecraft 1.21.1, dibaca dari file game | `min_y` −64, tinggi 384, jadi Y −64 sampai 319 |

Kegagalan validator di repository kerja berasal dari sisa build yang diabaikan Git, bukan dari dokumen. Validatornya perlu mengecualikan folder `build/`.

**Batas audit:**

- Peta kuno belum digeoreferensi. Karena itu laporan ini tidak menetapkan koordinat historis baru.
- Dua rujukan, R-004 (UNESCO) dan R-006 (peta Qianlong 1750), menolak akses otomatis (HTTP 403). Isinya **belum diperiksa**.
- Tidak ada uji di dalam game untuk Stage 03.
- Tingkat bukti: **[H]** dihitung ulang atau dibaca langsung dari file; **[S]** didukung sumber yang dibuka; **[L]** sumber sekunder atau koordinat kasar, hanya indikasi; **[B]** belum terverifikasi.

### Catatan identitas paket

Permintaan menyebut `...-PRD-PACK-REVISED`. Yang ada di repository adalah `QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK`, versi 0.1.0, dengan folder bersarang ganda dan tanpa kata "REVISED" atau changelog. **Mohon pastikan ini memang versi revisi yang dimaksud.** [H]

---

## 3. Daftar konflik dan kesalahan

Tingkat: **K** kritis (menghalangi persetujuan masterplan), **T** tinggi, **S** sedang, **R** rendah.

### 3.1 Kritis

| ID | Temuan | Bukti | Rekomendasi |
|---|---|---|---|
| K-01 | **Wumen berada di atas Imperial Vault lama.** Jangkar Wumen (24134, −951) masuk ke denah vault X [23850,24151), Z [−1020,−779). Istana menutupi 22.600 dari 72.541 blok² vault (31%); dengan parit 85 blok menjadi 48.209 blok² (66%) [H] | `PALACE_GATE_COORDINATE_EXAMPLE.json`; `SITE_PLACEMENT`/registri | ADR-003 |
| K-02 | **Distrik Taman Timur lama juga menabrak istana, dan konflik ini tidak tercatat.** Tumpang tindih 28.166 blok², atau 74.216 blok² dengan parit. Sekitar 362 blok kanal taman masuk area istana dan parit [H] | `LEGACY_VS_PROPOSED_CONFLICT_MATRIX.csv` tidak memuat distrik lama | ADR-002; lengkapi matriks |
| K-03 | **Poros kota tidak bertemu gerbang istana.** Poros digambar di X=2500, sedangkan Wumen di X≈2634. Selisih di batas selatan Inner City menjadi sekitar 162 blok [H] | SVG masterplan; transform PRD 03 | ADR-005 |
| K-04 | **Blueprint kota terbalik.** Di dalam istana, Outer Court digambar di utara dan Imperial Garden di selatan [H] | `CAPITAL-OVERALL-MASTERPLAN-SCHEMATIC.svg`: y=306 Outer, 341 Inner, 378 Garden | Gambar ulang dari data |
| K-05 | **Urutan bangunan salah di blueprint Forbidden City.** Rinciannya di bagian 6.1 [H] | `FORBIDDEN-CITY-TOP-DOWN-SCHEMATIC.svg` | Gambar ulang dari data |
| K-06 | **Registri tidak memenuhi kontraknya sendiri.** Tidak ada koordinat, bounds, parent, sumber, atau status desain [H] | PRD 10 §2 dibanding JSON registri | ADR-009 |
| K-07 | **Kompleks bawah tanah tidak punya amplop.** PRD 01 menyebut "proposed larger envelope" dan legenda menyebut "underground reserved envelope", tetapi tidak ada angka dan tidak ada gambarnya [H] | PRD 01 §2, PRD 07 §4, legenda blueprint | ADR-004, sebelum G2 |
| K-08 | **Drainase gravitasi ruang bawah tanah tidak mungkin dengan level yang ada.** Air Y=62 dan dasar sungai terendah Y=54, sedangkan lantai konsep Y=48 sampai 0 [H] | PRD 07 §5, PRD 08 §5, `WORLD_LAYOUT_MASTER.json` | ADR-007: sump dengan pompa ekuivalen |

### 3.2 Tinggi

| ID | Temuan | Bukti | Rekomendasi |
|---|---|---|---|
| T-01 | **Tiga skala dalam satu kota.** Istana sekitar 1,60 blok/m, Inner City sekitar 0,56 blok/m: istana 2,85 kali lebih besar relatif terhadap kotanya [H, memakai keliling historis dari sumber sekunder] | Bagian 5.4 | ADR-001 |
| T-02 | **Imperial City sesak.** Istana mengambil 36% luasnya, atau 46% bersama parit. Sisa ruang utara dan selatan masing-masing sekitar 286 blok, untuk Jingshan di utara serta Duanmen, Tian'anmen, Taimiao, dan Shejitan di selatan [H] | Bagian 5.3 | ADR-001/002 |
| T-03 | **Jingshan melanggar aturan dataran rendah.** Tingginya sekitar 45,7 m [S/L]; proyek membatasi relief 6 blok per 128 [H] | PRD 02 §6; `CLAUDE.md` | ADR-008 |
| T-04 | **Batas zona membelah situs lama.** Forbidden City dan History Hall lama berada 83% di Outer City dan 17% di Inner City. Matriks menyebut History Hall hanya di Outer City [H] | Bagian 5.5 | Koreksi matriks |
| T-05 | **History Hall ganda dan kronologinya berbeda.** PRD 06 lama berlanjut sampai Tiongkok kontemporer (galeri 16–18); D-011 berhenti sekitar 1790 [H] | `docs/06` §3; PRD 00 D-011 | ADR-003 |
| T-06 | **Empat standar lebar jalan utama:** 41 (PRD 04), 21 (infrastruktur JSON), 17–25 (PRD 19), 48–64 (Stage 03) [H] | Empat file tersebut | ADR-006 |
| T-07 | **Sungai Timur lama kini berada di dalam kota baru.** Alurnya melewati zona ekspansi di X lokal 4650–4800 dan berhenti di Z=500 dan 9500, di dalam envelope tanpa outlet. PRD 08 tidak menyebutnya [H] | `qing:water/east_river_corridor` | ADR-007 |
| T-08 | **Jalan lingkar utara lama memotong istana baru** sepanjang sekitar 1.371 blok, termasuk paritnya [H] | `qing:road/north_inner_ring` | Masukkan ke matriks |
| T-09 | **Empat sistem ID untuk bangunan yang sama.** Contoh Taihe Dian: `qing:palace/hall_supreme_harmony` (V3), `.../hall_of_supreme_harmony` (contoh PRD 10), `.../court/taihedian` (registri), dan pola `eotlw:qing/...` (PRD 14 lama) [H] | File tersebut | ADR-009, tabel alias |
| T-16 | **Skema V3 menolak semua ID proyek.** Pola `^[a-z0-9_:-]+$` tidak mengizinkan garis miring, sehingga 38 dari 38 ID V3 dan 44 dari 44 ID Stage 03 tidak lolos. Validator V3 tidak memakai skema ini, jadi cacatnya tidak terlihat [H] | `docs/schemas/structure-blueprint.schema.json` | ADR-009; perbaiki pola ID |
| T-10 | **Bangunan wajib tidak ada di registri:** 4 menara sudut dan ke-12 istana Timur/Barat. `group_counts` tetap menyatakan 6 + 6 [H] | Registri JSON; PRD 03 §4; PRD 05 §4–5 | Tambahkan sebagai `UNPLACED` |
| T-11 | **Tidak ada situs multikultural di data.** Yonghe dan Niujie hanya disebut di Style Bible [H] | Pencarian di `08_DATA/`: 0 hasil | ADR-011 |
| T-12 | **Rotasi 2,5° membuat tembok bergerigi.** Satu lompatan tiap sekitar 23 blok: 68 lompatan di sisi panjang, 52 di sisi pendek, dan 6–7 pada fasad selebar 151 blok [H] | Bagian 5.6 | ADR-005, prototipe dulu |
| T-13 | **Stage 03 tidak menetapkan dimensi vertikal istana.** Tinggi dan tebal tembok, gerbang, serta aula belum ada [H] | PRD 03–06 | Isi sebelum G2 |
| T-14 | **Kota memenuhi seluruh envelope Bedrock.** Tidak tersisa pinggiran, ladang, atau alam seperti `density_policy` lama [H] | `WORLD_LAYOUT_MASTER.json` | ADR-001 |
| T-15 | **Sisa disk PC 4,1 GB dari 151 GB.** Tidak aman untuk dunia besar dan dua cadangan [H] | Pemeriksaan disk | Kosongkan ruang atau pakai disk luar |

### 3.3 Sedang dan rendah

| ID | Tingkat | Temuan | Rekomendasi |
|---|---|---|---|
| S-01 | S | PRD 03 §5 menaruh Sungai Air Emas Dalam "in front of Taihe Dian" sebelum Taihe Men. Sungai dan lima jembatannya berada di antara Wumen dan Taihe Men [L] | Tulis: Wumen → sungai → Taihe Men → Taihe Dian |
| S-02 | S | PRD 01 §5 menyebut origin gambar bangunan di sudut barat daya; istana memakai barat laut (`v` ke selatan). Standar V3 juga memakai barat daya padahal +Z ke selatan [H] | Satu aturan: origin barat laut-bawah |
| S-03 | S | `orientation_degrees: 2.5` didefinisikan sebagai bearing utara lokal. Dengan konvensi kompas, 2,5° ke barat adalah −2,5° atau 357,5° [H] | Pakai `degrees_west_of_north` |
| S-04 | S | Pembulatan "menjauhi nol" bergantung pada bingkai: Z lokal 4049,5 menjadi −950, sedangkan jalur dunia menghasilkan −951 [H] | Pakai `floor(x + 0.5)` di bingkai lokal, lalu translasi bilangan bulat |
| S-05 | S | Wumen berjangkar di v=1550, padahal batas itu eksklusif, jadi pusat gerbang ada di garis luar tembok [H] | Tetapkan jangkar di garis tengah tembok |
| S-06 | S | Lebar istana 1.200 genap, sehingga tidak ada blok tengah. Registri lama memakai 1.201 [H] | Pertimbangkan 1.201 × 1.551 |
| S-07 | S | Sel perencanaan 250 tidak sejajar chunk 16. Offset dunia pun tidak: 21500 mod 16 = 12, −5000 mod 16 = 8 [H] | Sel untuk manajemen; batch memakai kelipatan 16 dari koordinat dunia |
| S-08 | S | Tembok ekspansi: offset 80 (JSON), 80–100 (PRD 00), dan tepat di tepi (SVG) [H] | Tetapkan offset, tebal, dan jarak |
| S-09 | S | Tembok Inner/Outer City tidak punya jatah lahan di antara zona [H] | Buat koridor tembok sebagai parcel |
| S-10 | S | Gate G0–G5 di PRD 00 dan Gate 0–5 di PRD 12 berbeda isi. Peta historis baru muncul di Gate 1 PRD 12, sesudah pemetaan disetujui di G1 PRD 00 [H] | Satu daftar gate |
| S-11 | S | Kosakata berbeda: `class`/`classification`, `REF-*`/`R-001`, dan dua sistem confidence [H] | Satu skema JSON |
| S-12 | S | `migration_gate` merujuk `blueprints/06-...md`; lokasi sebenarnya `docs/blueprints/06-...md` [H] | Perbaiki path |
| S-13 | S | `validate_proposal.py` menulis ulang CSV registri dan laporan QA setiap dijalankan, dan tidak memeriksa situs lama, parit, atau jumlah istana [H] | Pisahkan validasi dan ekspor |
| S-14 | S | Istana di SVG kota tergambar sekitar 80 blok terlalu selatan; skala X dan Z di SVG istana berbeda 2,8% [H] | Hasilkan SVG dari JSON |
| R-01 | R | `ZANJIAN_DING` salah pinyin; 攒尖顶 dibaca *cuánjiān dǐng* | `CUANJIAN_DING` |
| R-02 | R | ID `juqinzhai` salah eja; seharusnya `juanqinzhai` [H] | Perbaiki sebelum ID dibekukan |
| R-03 | R | `yuhuage` berada di namespace `garden/`, padahal kuil Buddha di Inner Court barat [S] | Pindahkan namespace |
| R-04 | R | Nan San Suo dikelompokkan ke Inner Court | Verifikasi; kemungkinan sisi timur Outer Court [B] |
| R-05 | R | Museum Istana memakai "East/West Prosperity Gate"; registri memakai "Glorious" [S] | Pilih satu, simpan alias |
| R-06 | R | Nama laporan audit berbeda antara PRD 01, 12, dan 13 [H] | Satu daftar deliverable |
| R-07 | R | Teks Mandarin tampil sebagai kotak di PNG masterplan [H] | Render dengan font CJK |

---

## 4. Matriks keputusan

### 4.1 APPROVED: sudah diputuskan pemilik atau invarian proyek

| Keputusan | Dasar | Catatan audit |
|---|---|---|
| Kota 5.000 × 10.000 blok | D-001 | Batas lolos |
| Inti Beijing sekitar 1790 + perluasan terencana | D-002, D-003 | Label `EXPANDED_CANON` wajib |
| Pertahanan berlapis | D-004 | Geometri belum ada |
| Forbidden City monumental | D-005 | **Arah** disetujui, angka 1.200 × 1.550 belum |
| Kepadatan campuran, air terpadu, multikultural sesuai fungsi | D-006, D-008, D-009 | Belum ada datanya |
| Poros istana sekitar 2,5° ke barat | D-007 | Sebagai arah desain |
| Treasury, History Hall, Archive bawah tanah | D-010 | Belum ada amplop |
| Kronologi museum berhenti sekitar 1790 | D-011 | Bertentangan dengan PRD 06 lama |
| Dataran rendah, Y=64 | D-012 | Bertentangan dengan Jingshan |
| 112 NPC dan aset asli dipertahankan | D-013 | Terpenuhi |
| Vault dan History Hall lama dipertahankan dulu | Keputusan pemilik 23 Des 2026 | Posisi istana usulan belum bisa disetujui; lihat bagian 16 |
| Fabric 1.21.1, Java lebih dulu | Keputusan 16 Des 2026; Stage 02 | Tidak ada alasan teknis untuk mengganti |
| Jalan utama 41 blok | Keputusan 16 Des 2026; PRD 04 | Stage 03 perlu disesuaikan |

### 4.2 PROPOSED: usulan yang belum disetujui

| Usulan | Rekomendasi auditor |
|---|---|
| World = local + (21500, −5000) | Setujui |
| Delapan zona dan batasnya | Setujui sebagai zona kerja, bukan batas historis |
| Istana 1.200 × 1.550 | Setujui bersyarat, setelah ADR-001 |
| Pusat istana lokal (2600, 3275) | **Ditunda oleh pemilik** sampai peta historis dicocokkan; lihat bagian 16 |
| Parit 70–85 blok | Setujui; 52 m pada skala istana setara 83–84 blok |
| Tembok ekspansi, offset 80–100 | Tetapkan satu angka dan tebalnya |
| Kelas ukuran bangunan, PRD 09 | Pakai sebagai panduan |
| Empat level bawah tanah Y=48/32/16/0 | Jangan disetujui; lihat bagian 7.3 |

### 4.3 UNRESOLVED: belum bisa diputuskan

| Hal | Yang dibutuhkan |
|---|---|
| Nasib akhir Vault dan History Hall lama | Dipertahankan dulu sesuai keputusan pemilik 23 Des 2026; lihat bagian 16 |
| Posisi Donghuamen dan Xihuamen | Denah atau peta |
| Bentuk Imperial City, Inner City, dan Outer City | Georeferensi peta |
| Jingshan dan pulau di Beihai | Keputusan pemilik (ADR-008) |
| Inventaris 27 bangunan Taman Qianlong | Dokumentasi Museum Istana |
| Penghuni tiap istana tahun 1790 | Sumber bertanggal |
| Seluruh dimensi vertikal | Desain dan penampang |
| Sumber dan pembuangan air | Desain hidrologi |
| Profil Bedrock | Uji perangkat |

---

## 5. Koreksi koordinat dan perhitungan

Semua angka dihitung ulang. Batas memakai minimum inklusif dan maksimum eksklusif.

### 5.1 Yang sudah benar

- Pusat lokal (2500, 5000) menjadi global (24000, 0).
- Total zona 47.040.000 blok², margin 2.960.000 blok².
- Arah rumus rotasi benar: ujung utara bergeser ke barat.
- AABB istana lokal X [1966,3234), Z [2474,4076); dunia X [23466,24734), Z [−2526,−924).
- Wumen lokal (2633,81; 4049,26) dan Shenwumen (2566,19; 2500,74).

### 5.2 Istana bersama parit, yang belum ada di paket

| Cakupan | X lokal | Z lokal |
|---|---|---|
| Istana | 1966,8 – 3233,2 | 2474,6 – 4075,4 |
| + parit 70 | 1893,8 – 3306,2 | 2401,6 – 4148,4 |
| + parit 85 | 1878,1 – 3321,9 | 2385,9 – 4164,1 |

Angka parit 85 inilah yang sebaiknya menjadi area cadangan resmi.

### 5.3 Sisa ruang di dalam Imperial City usulan (parit 85)

| Sisi | Jarak | Harus memuat |
|---|---:|---|
| Barat | 478 | Danau Beihai, Zhonghai, Nanhai |
| Timur | 278 | Layanan dan kantor istana |
| Utara | 286 | Jingshan |
| Selatan | 286 | Duanmen, Tian'anmen, Taimiao, Shejitan, Sungai Air Emas Luar |

### 5.4 Skala

| Elemen | Historis | Blok usulan | Blok/m |
|---|---|---|---:|
| Istana, timur–barat | 753 m [S] | 1.200 | 1,594 |
| Istana, utara–selatan | 961 m [S] | 1.550 | 1,613 |
| Inner City, keliling | sekitar 24 km [L] | 13.500 | 0,56 |

Pada skala istana, Inner City akan butuh keliling sekitar 38.000 blok dan tidak muat di 5.000 × 10.000. Jadi pemampatan kota memang perlu, tetapi harus ditulis sebagai keputusan. Rasio denah istana (0,774) dekat dengan aslinya (0,784).

### 5.5 Letak situs lama dalam zona baru

| Situs lama | Bounds lokal X; Z | Zona | Tabrakan dengan istana + parit 85 |
|---|---|---|---:|
| Tembok luar | 500–4501; 3400–6601 | Lima zona | 1.006.787 blok² (area di dalam tembok) |
| Forbidden City | 1900–3101; 4550–5451 | Inner 17%, Outer 83% | 0 |
| History Hall | 3200–4401; 4550–5451 | Inner 17%, Outer 83% | 0 |
| Imperial Vault | 2350–2651; 3980–4221 | Inner 100% | **48.209** |
| Taman Timur | 3150–4351; 3650–4351 | Inner 100% | **74.216** |
| Militer | 700–1601; 3750–4451 | Inner 100% | 0 |
| Administrasi | 700–1601; 4550–5451 | Inner 17%, Outer 83% | 0 |
| Tiga distrik selatan | Z 5700–6401 | Outer 86%, Selatan 14% | 0 |

Menggeser istana ke utara agar bebas dari vault butuh 82 blok, atau 167 blok bila parit ikut dihitung. Pergeseran 167 blok menyisakan hanya sekitar 119 blok di utara, jadi **tidak disarankan**.

### 5.6 Poros dan rotasi

Poros istana diteruskan ke seluruh kota:

| Z lokal | Tempat | X poros miring | Selisih dari X=2500 |
|---:|---|---:|---:|
| 100 | Tepi zona utara | 2461 | −39 |
| 1750 | Batas utara Inner City | 2533 | +33 |
| 4049 | Wumen | 2634 | +134 |
| 4700 | Batas selatan Inner City | 2662 | +162 |
| 6300 | Batas selatan Outer City | 2732 | +232 |
| 9900 | Tepi selatan | 2889 | +389 |

Kalimat "hanya istana yang miring, seluruh kota kardinal" terlalu sederhana:

- Makalah Baratta & Magli menyatakan poros istana menyimpang 2,5° ke barat, dan sisa tembok Ming punya kemiringan yang sama. Jaringan jalan umumnya kardinal dalam 40 menit busur. Perpanjangan poros istana ke selatan menjadi poros tengah kota. [S]
- Koordinat umum yang dibulatkan memberi kemiringan sekitar 2,1° ke barat antara Yongdingmen dan Menara Genderang/Lonceng, sepanjang 7,7 km. [L]

Kesimpulannya, jalan upacara utama sebaiknya ikut miring, sementara jalan distrik tetap kardinal. Hal ini tetap sejalan dengan D-007, yang hanya melarang memutar **semua** jalan.

Untuk rasterisasi, kemiringan 1:23 (2,490°) memberi pola lompatan yang teratur. Bedanya dari 2,5° hanya sekitar 0,28 blok di sepanjang 1.550 blok.

### 5.7 Gerbang samping

Makalah yang sama menyatakan azimut gerbang timur dari pusat Taihe Dian adalah 122° [S]. Pada bingkai istana usulan, itu berarti Donghuamen berada sekitar **412 blok di selatan pusat Taihe Dian**. SVG menaruhnya di 60% panjang tembok, yang kemungkinan terlalu utara. Angka ini hanya pemeriksa silang; statusnya tetap `UNPLACED` sampai ada denah.

---

## 6. Validasi blueprint dan registri

### 6.1 Blueprint Forbidden City

| Elemen | Di gambar | Seharusnya |
|---|---|---|
| Sungai Air Emas dan lima jembatan | Di utara Taihemen, menempel Taihe Dian | Antara Wumen dan Taihemen |
| Taihemen | Menempel Wumen, di selatan Outer Court | Ada halaman dan sungai di antaranya |
| Qianqing Gong | Di utara Jiaotai/Kunning | Paling selatan dari ketiganya |
| Enam Istana Timur | Di selatan Inner Court | Mengapit Inner Court, sejajar Istana Barat |
| Imperial Garden | Hampir selebar istana | Di poros utara; ukuran perlu denah |
| Taman Qianlong | Di tengah atas Ningshou | Sudut barat laut Ningshou [S] |
| Qianqingmen, Wenhua, Wuying | Tidak ada | Wajib menurut PRD 03 |
| Amplop bawah tanah | Tidak ada | Disebut di legenda |

Yang sudah benar: arah rotasi, posisi Wumen dan Shenwumen, urutan tiga aula utama, letak Ningshou di timur laut, dan lebar parit (sekitar 73–75 blok).

### 6.2 Blueprint kota

Zona cocok dengan JSON. Yang salah: isi istana terbalik, istana bergeser sekitar 80 blok ke selatan, poros jalan tidak bertemu Wumen, dan tembok berada di tepi envelope.

### 6.3 Registri Stage 03

- 44 catatan, ID unik, dan JSON serta CSV konsisten.
- Field yang ada: `id`, `name_en`, `name_zh`, `pinyin`, `class`, `group`, `period_check`, `placement`.
- Tidak ada: `parent_id`, `function`, `cultural_context`, `style_profile`, `coordinate_frame`, anchor, `bounds`, `geometry_confidence`, `source_refs`, `design_status`, `dependencies`, `npc_anchor_zones`.
- Satu kelas di luar kosakata: `HISTORICAL_CORE_OR_GAMEPLAY_REVIEW`.
- Belum tercatat: 4 menara sudut, 12 istana, kompleks bawah tanah, lima jembatan, Zhai Gong (disebut Museum Istana), kantor Dewan Agung, dan semua landmark di luar istana.

### 6.4 Registri V3

38 struktur cocok dengan CSV untuk denah dan batas vertikal. Dua hal perlu keputusan:

- `imperial_bell_tower` di dalam istana belum punya dasar historis. Menara Lonceng Beijing berada di utara kota. Sarankan `EXPANDED_CANON` atau dipensiunkan.
- Jiaotai Dian, Kunning Gong, Taihemen, dan Shenwumen tidak ada di registri lama.

---

## 7. Audit per topik

### 7.1 Sistem air

Aturan level konsisten dengan V3. Yang belum ada adalah desainnya: 0 polyline, 0 inlet, dan 0 outlet untuk fitur baru. Setiap badan air wajib menyatakan sumber dan pembuangan (PRD 31). Urutan yang disarankan: sumber di tepi barat, danau barat, parit, Sungai Air Emas, kanal distrik, lalu Sungai Timur sebagai penerima, dengan pintu air di tembok ekspansi. Ini usulan proyek, bukan klaim sejarah.

### 7.2 Imperial History Hall dan Treasury

| Opsi | Akibat |
|---|---|
| **A. `SUPERSEDED` (disarankan)** | Catatan lama disimpan, ID tidak dipakai ulang, kompleks baru memakai ID baru |
| B. Pertahankan keduanya | Dua museum dengan kronologi berbeda; vault tetap bertabrakan |
| C. Gabungkan di lokasi lama | Vault tetap di bawah Wumen; tidak layak |

Risiko opsi A rendah: mod Stage 02 tidak memuat worldgen atau bangunan, dan tidak ditemukan kota Qing yang sudah dibangun. Isi PRD 06 lama tentang galeri, model data, dan aturan sumber bisa dipakai ulang untuk zona 1–15. Zona 16–18 diarsipkan.

NPC yang cocok sudah tersedia: Kurator Museum (`GEN-OTH-10`), Penjaga Gudang Bawah Tanah (`GEN-MIL-23`), dan Petugas Perbendaharaan (`GEN-PAL-06`).

### 7.3 Kompleks bawah tanah dan fondasi

PRD 07 §6 dan PRD 11 sudah mewajibkan perencanaan bersama fondasi. Yang kurang adalah angkanya:

- **Atap:** dengan lantai Y=48 dan dasar kanal Y=57, hanya tersisa 9 blok. Ruang utama butuh tinggi bersih 9, jadi tidak ada tempat untuk pelat dan lapisan kedap. Level pertama tidak boleh lewat di bawah parit atau sungai, atau harus diturunkan.
- **Dasar:** batas dunia Y=−64 sudah dipastikan untuk Java 1.21.1. Dengan margin 16, galian terdalam adalah Y=−48. Konsep sampai Y=0 aman, jadi **pengecualian 8 blok tidak diperlukan**.
- **Grid:** struktur di bawah istana harus memakai bingkai yang sama dengan istana. Jika tidak, kolom atas dan bawah tidak bertemu.
- **Cadangan:** tetapkan amplop, inti tangga, jalur keluar, dan sump **sebelum** denah istana dibekukan.

### 7.4 Basis sejarah sekitar 1790

| Hal | Temuan | Status |
|---|---|---|
| Dimensi istana 753 × 961 m, parit 52 m, tembok 10 m | Cocok dengan situs Museum Istana | [S] |
| Luas istana | Situs yang sama memuat 1.120.000 dan 720.000 m² | Jangan dikutip tanpa penjelasan |
| Taman Qianlong: 4 halaman, 27 bangunan | Cocok | [S] |
| Qianqing Gong dan Jiaotai Dian | Terbakar pada tahun ke-2 Jiaqing (1797), dibangun lagi mulai 1798. Bentuk sekarang bukan bukti langsung kondisi 1790 | [S/L] |
| Taihemen | Bangunan sekarang hasil pembangunan ulang yang selesai 1894 | [L] |
| Taiji Dian / Qixiang Gong | Satu sumber sekunder menyebut ganti nama 1741; perlu sumber resmi | [B] |
| Permaisuri | PRD 05 menyebut "empresses", tetapi roster tidak memilikinya. Perlu dicek apakah ada permaisuri yang hidup pada 1790 | [B] |
| E'ertai | Sudah ditandai di luar periode pada catatan produksi | Jangan ditempatkan sebagai pejabat aktif 1790 |

### 7.5 Arsitektur multikultural

Aturan PRD 09 sudah tepat: gaya resmi Beijing dominan, dan motif lain mengikuti fungsi. Agar bisa diterapkan, setiap tradisi butuh situs terdaftar:

| Tradisi | Kandidat | Dasar | Status |
|---|---|---|---|
| Buddha Tibet–Mongolia | Yonghe Temple | PRD 09: menjadi biara pada 1744 | `UNPLACED` |
| Tionghoa-Islam | Masjid Niujie, barat daya kota lama | Sumber sekunder [L] | `UNPLACED` |
| Manchu | Kunning Gong dan ruang ritual istana | Perlu sumber | [B] |
| Konfusianisme, Dao, ritual negara | Kuil Konfusius, Taimiao, Temple of Heaven | Perlu peta | `UNPLACED` |
| Kristen | Gereja Katolik Beijing abad ke-18 | Tidak disebut di paket | Perlu riset dan keputusan |

Kuil Buddha Mongolia di Beijing termasuk konteks kota Qing, bukan pengembangan wilayah Mongol.

Palet PRD 09 juga perlu genteng hijau dan hitam bila denah bangunan tertentu membutuhkannya.

### 7.6 NPC, aset, dan Stage 02

- Registri memuat 112 karakter. Terdapat 114 `.blend` di `CHARACTER_PRODUCTION/`: 112 karakter ditambah meriam dan kuda.
- Tidak ditemukan ketergantungan mod pada koordinat kota lama.
- Status Stage 02 tetap **PARTIALLY VERIFIED**. Uji launcher, server khusus, dan lisensi masih menunggu pemilik.
- Laporan Stage 02 meminta performa NPC di balik tembok diukur lebih dulu di Stage 03. Syarat ini belum masuk PRD 12.

---

## 8. Rekomendasi per PRD

| PRD | Perbaikan |
|---|---|
| README | Perbaiki nama paket, folder ganda, dan tambah changelog |
| 00 Charter | Pisahkan keputusan pemilik dan angka usulan; satukan daftar gate dengan PRD 12 |
| 01 Migrasi | Tambah distrik taman, enam distrik lama, jalan, sungai, dan aula individual; ganti origin ke barat laut; pecah menjadi beberapa ADR |
| 02 Masterplan | Tambah kebijakan skala, poros miring, koridor tembok, status Jingshan, dan lebar jalan 41 |
| 03 Forbidden City | Perbaiki urutan sungai; tambah bounds dengan parit, dimensi vertikal, konvensi jangkar, dan aturan raster |
| 04 Outer Court | Tambah dimensi setiap aula dan terasnya |
| 05 Inner Court | Catat kebakaran 1797; hilangkan asumsi permaisuri; daftarkan 12 istana |
| 06 Ningshou | Pertahankan; tambah inventaris bersumber untuk 27 bangunan |
| 07 Bawah tanah | Tambah amplop, penampang, anggaran vertikal, pompa ekuivalen, dan ID |
| 08 Air | Tambah jaringan air lengkap, nasib Sungai Timur, dan pintu air |
| 09 Style Bible | Perbaiki pinyin; tautkan tradisi ke situs; tambah palet |
| 10 Kontrak data | Jadikan skema JSON; satukan kosakata dan ID |
| 11 Konstruksi | Batch sejajar chunk; tambah batas disk dan memori |
| 12 QA | Tambah uji NPC di dalam bangunan dan uji raster tembok |
| 13 Prompt | Samakan nama deliverable; perbarui rujukan |
| 14 Georeferensi | Tambah batas RMSE, target titik kontrol, dan cek silang azimut 122° |
| `08_DATA` | Skema, validator hanya-baca, dan uji tabrakan dengan situs lama |
| `09_BLUEPRINTS` | Hasilkan ulang dari JSON; tandai versi lama `SUPERSEDED`, jangan dihapus |
| `10_REFERENCES` | Catat tanggal akses; periksa manual R-004 dan R-006 |

Dokumen V3 yang nanti ikut berubah setelah ADR disetujui: `CLAUDE.md`, ketiga master JSON, registri dan jadwal CSV, `docs/schemas/structure-blueprint.schema.json`, `docs/01`, `04`, `05`, `06`, `19`, `docs/blueprints/00`–`06` dan `13`, validator, tes, serta `UPGRADE_CHANGELOG.md`.

---

## 9. ADR yang dibutuhkan

Folder `docs/decisions/` baru berisi templat, jadi penomoran dimulai dari 001.

| ADR | Keputusan | Rekomendasi | Menghalangi |
|---|---|---|---|
| 001 | Batas kota, pemetaan dunia, dan kebijakan skala | Setujui batas; nyatakan istana sengaja diperbesar | Semua |
| 002 | Posisi istana dan nasib distrik lama | Pertahankan jangkar usulan; distrik lama `SUPERSEDED` setelah zona baru siap | G1 |
| 003 | Vault dan History Hall lama | `SUPERSEDED`, catatan disimpan | G1 |
| 004 | Amplop bawah tanah | Margin 16, tanpa pengecualian 8 blok | G2 |
| 005 | Poros miring, konvensi sudut, dan rasterisasi | Poros upacara ikut miring; uji 1:23 | G1 |
| 006 | Hierarki jalan | Jalan utama 41; plaza boleh lebih lebar | G2 |
| 007 | Hidrologi, Sungai Timur, dan drainase | Satu jaringan; pompa ekuivalen untuk ruang bawah tanah | G2 |
| 008 | Jingshan dan bukit buatan | Lihat opsi di bawah | G1 |
| 009 | ID, skema registri, dan alias | Namespace `qing:`; tabel alias dari ID lama | G2 |
| 010 | Kronologi museum | Berhenti sekitar 1790 | Isi museum |
| 011 | Daftar landmark multikultural | Hanya situs bersumber | G2 |
| 012 | Origin, pembulatan, ukuran ganjil/genap | Barat laut-bawah; `floor(x+0.5)` lokal | G1 |
| 013 | Profil Java dan Bedrock | Java dulu; versi Bedrock ditunda | Skala |

**Opsi ADR-008:** (A) gundukan rendah sesuai batas relief, dengan paviliun sebagai penanda; (B) pengecualian bernama untuk bukit buatan; (C) dihilangkan. Rekomendasi: **A**, karena tidak mengubah aturan inti. Pilihan B lebih setia secara historis tetapi mengubah invarian proyek.

### Rencana migrasi untuk setiap konflik

1. Commit paket Stage 03 apa adanya, agar ada titik awal riwayat.
2. Tulis ADR berstatus `Proposed`; pemilik menyetujui satu per satu.
3. Siapkan file usulan di `stage-03-proposal/`, bukan di file kanonis.
4. Jalankan validator pada usulan dan tinjau selisihnya.
5. Terapkan dalam satu perubahan: JSON, registri, CSV, blueprint, PRD, validator, tes, dan changelog.
6. ID lama tetap ada dengan `status: SUPERSEDED` dan `superseded_by`.
7. Rollback: kembalikan commit tersebut. Belum ada dunia yang perlu dimigrasi.

---

## 10. Urutan pekerjaan yang direkomendasikan

| Tahap | Isi | Syarat lanjut |
|---|---|---|
| 0. Keputusan | ADR-001, 002, 003, 005, 008, 012 | Disetujui pemilik |
| 1. Peta | Georeferensi minimal dua peta, denah istana | Residual dan confidence tercatat |
| 2. Data | Skema, registri lengkap, validator baru | 0 tabrakan yang tidak disetujui |
| 3. Rencana gabungan | Istana, parit, air, fondasi, dan bawah tanah dalam satu denah dan penampang | ADR-004, 006, 007, 009, 011 disetujui |
| 4. Prototipe tanah | Petak 256×256: jalan, kanal, drainase, dan segmen tembok miring | Lolos di game, termasuk simpan-muat |
| 5. Prototipe bawah tanah | Satu ruang kering dengan sump dan rollback | Kering setelah simpan-muat |
| 6. Bangunan contoh | Satu aula kecil lengkap; Zhonghe Dian layak dipertimbangkan | Navigasi dan performa NPC lolos |
| 7. Fondasi istana | Survei, fondasi, bawah tanah, dan parit | Tidak ada galian susulan |
| 8. Istana | Tembok dan gerbang, Outer Court, Inner Court, Ningshou | Diterima per kelompok |
| 9. Kota | Imperial City, Inner City, Outer City, lalu ekspansi | Diterima per distrik |

Bawah tanah berada sebelum bangunan di atasnya pada setiap tahap.

---

## 11. Acceptance criteria

**Untuk menutup tahap dokumentasi:**

1. ADR-001 sampai 012 berstatus Accepted atau Rejected; ADR-013 boleh ditunda dengan alasan tertulis.
2. Setiap situs lama punya tindakan: KEEP, MOVE, MERGE, REPLACE, atau DEFER.
3. Tabrakan antara istana, parit, dan situs lain bernilai 0, kecuali yang disetujui.
4. Poros upacara melewati titik tengah Wumen dengan selisih paling besar 1 blok.
5. Semua catatan registri lolos skema; yang belum diketahui bertanda `UNPLACED`, bukan diisi tebakan.
6. Blueprint dihasilkan dari JSON dan urutannya sesuai bagian 6.1.
7. Semua badan air punya sumber dan pembuangan, atau dinyatakan kolam tertutup.
8. Kompleks bawah tanah punya amplop, minimal dua penampang, dua jalur keluar, sump, dan margin ≥16.
9. Setiap klaim historis punya sumber, tanggal akses, dan tingkat keyakinan.
10. Validator V3 dan Stage 03 lolos di repository kerja.
11. Perbandingan Git menunjukkan `CHARACTER_PRODUCTION/`, `.blend`, `mod-java/`, dan file Mongol tidak berubah.

**Untuk prototipe:** tembok miring tanpa celah, air tidak bocor setelah simpan-muat, pembangunan kedua tidak mengubah blok, cadangan berhasil dipulihkan, dan performa memenuhi PRD 18 (median ≥60 FPS di Java).

---

## 12. Risiko teknis

| Risiko | Peluang | Dampak | Mitigasi |
|---|---|---|---|
| Disk penuh saat membuat dunia atau cadangan | Tinggi | Tinggi | Kosongkan ruang; ukur ukuran petak uji sebelum memperbesar |
| RAM 7,7 GB tidak cukup untuk generasi besar | Tinggi | Tinggi | Batch kecil; satu proses pada satu waktu |
| Tembok miring terlihat kasar | Sedang | Tinggi | Prototipe 1:23 sebelum menyetujui rotasi |
| Skala kota: sekitar 197.000 chunk | Tinggi | Tinggi | Bangun per distrik; jangan sekaligus |
| NPC di balik tembok menurunkan FPS | Sedang | Sedang | Ukur di bangunan contoh |
| Air bocor ke ruang bawah tanah | Sedang | Tinggi | Prototipe kering |
| Koordinat usulan dianggap fakta sejarah | Sedang | Tinggi | Label confidence wajib |
| Perubahan kanonis tidak lengkap | Sedang | Tinggi | Satu perubahan untuk semua file terkait |
| Paket Stage 03 belum masuk Git | Pasti | Sedang | Commit sebelum ada penyuntingan |

---

## 13. Yang belum terverifikasi

- Isi R-004 dan R-006, serta halaman spesifik R-012.
- Posisi Donghuamen, Xihuamen, dan seluruh bangunan selain dua gerbang poros. Kedua gerbang itu pun berasal dari usulan proyek.
- Bentuk serta ukuran Imperial City, Inner City, dan Outer City.
- Kondisi 1790 untuk bangunan yang kemudian dibangun ulang.
- Nama Taiji Dian/Qixiang Gong pada 1790 dan penghuni istana.
- Apakah lima jembatan, tujuh jembatan luar, dan Nan San Suo sesuai denah resmi.
- Ukuran file dunia, waktu generasi, dan performa kota.
- Batas tinggi dan performa Bedrock.

---

## 14. Rujukan yang dibuka

- Museum Istana, tata letak: https://intl.dpm.org.cn/about_us/126.html
- Museum Istana, kunjungan: https://intl.dpm.org.cn/visit
- Museum Istana, Taman Qianlong: https://intl.dpm.org.cn/exhibition/details/137432.html
- Baratta & Magli (2021): https://link.springer.com/article/10.1007/s00004-021-00555-y
- Peta Beijing 1747–1776, katalog: https://digitalatlas.asdc.sinica.edu.tw/digitalatlasen/map_detail.jsp?id=A104000021
- Disertasi Hu (2011), tentang Inner City: https://conservancy.umn.edu/server/api/core/bitstreams/eff907d9-7838-47cf-9d39-fa098498a8ba/content

Dilihat hanya melalui ringkasan pencarian:

- Pembangunan ulang Qianqing Gong, abstrak jurnal: https://www.jgcm.ac.cn/jah/article/doi/10.12329/20969368.2025.03004
- Kebakaran 1797, 清史紀事本末: https://zh.wikisource.org/zh/%E6%B8%85%E5%8F%B2%E7%B4%80%E4%BA%8B%E6%9C%AC%E6%9C%AB/%E5%8D%B7%E4%B8%89%E5%8D%81%E5%85%AD
- Tinggi Jingshan: https://govt.chinadaily.com.cn/s/202206/07/WS629eae1d498e6a12c122e380/prospect-hill-jingshan-imperial-citys-highest-point.html
- Keliling tembok kota: https://en.wikipedia.org/wiki/Beijing_city_fortifications

Wikipedia dipakai hanya sebagai petunjuk untuk Taihemen, Taiji Dian, Masjid Niujie, dan koordinat poros.

---

## 15. Status akhir

**Menunggu persetujuan pemilik proyek.** Belum ada konstruksi, world generation, atau migrasi yang dimulai. ADR-002 dan ADR-003 sudah diputuskan untuk ditunda (bagian 16). Yang masih menunggu keputusan awal: ADR-001, 005, 008, dan 012.

---

## 16. Riwayat keputusan setelah audit

### 23 Desember 2026: Vault dan History Hall lama dipertahankan dulu

**Keputusan pemilik:** "Pertahankan dulu". Rekomendasi `SUPERSEDED` di bagian 1, 7.2, dan 9 **tidak dijalankan**. Teksnya dibiarkan sebagai catatan rekomendasi auditor.

**Tindakan ADR-003:** `DEFER`. Koordinat, ukuran, dan ID kedua situs tetap seperti di data V3. Ini bukan persetujuan untuk menggali vault: pengecualian margin 8 blok tetap membutuhkan ADR dan prototipe.

**Akibat:**

- History Hall lama tidak bertabrakan dengan istana usulan. Perbedaan kronologinya dengan museum baru tetap terbuka (ADR-010).
- Vault lama tetap berada di bawah Wumen usulan (K-01). Karena itu jangkar istana (2600, 3275) dengan ukuran 1.200 × 1.550 **tidak bisa disetujui apa adanya**.

| Pilihan untuk ADR-002 | Akibat |
|---|---|
| **A. Tunda posisi istana sampai peta historis dicocokkan (disarankan)** | Tidak ada angka yang dibekukan terlalu dini; pekerjaan peta dan skema data tetap bisa berjalan |
| B. Geser istana 167 blok ke utara | Bebas dari vault, tetapi ruang utara untuk Jingshan tinggal sekitar 119 blok |
| C. Perpendek istana | Bebas dari vault, tetapi rasio denah menjauh dari aslinya |

Pilihan B dan C tidak menyelesaikan tabrakan dengan distrik Taman Timur lama (K-02).

### 23 Desember 2026: posisi Forbidden City ditunda

**Keputusan pemilik:**

1. Posisi Forbidden City ditunda sampai peta historis berhasil dicocokkan dengan koordinat.
2. Istana tidak digeser ke utara secara spekulatif. Pilihan B di atas **ditolak**.
3. Imperial Vault dan Great Imperial History Hall lama berstatus `LEGACY / MIGRATION_PENDING`.
4. Data kanonis tidak dihapus atau ditimpa.

**Penerapan:**

| Hal | Status sekarang |
|---|---|
| ADR-002, posisi istana | `DEFER`, menunggu hasil georeferensi PRD 14 |
| ADR-003, vault dan History Hall lama | `DEFER`, kedua situs `LEGACY / MIGRATION_PENDING` |
| Jangkar (2600, 3275) dan 1.200 × 1.550 | Tetap `PROPOSED`, tidak boleh dipakai untuk konstruksi |
| Forbidden City lama 1.201 × 901 di (24000, 0) | Tetap nilai kanonis |

Status `LEGACY / MIGRATION_PENDING` baru dicatat di laporan ini. Status itu belum ditulis ke JSON atau registri kanonis, karena perubahan file kanonis perlu persetujuan terpisah.

**Syarat membuka kembali ADR-002:** minimal dua peta periode yang sesuai telah dibandingkan, titik kontrol dan residualnya tercatat, posisi gerbang samping punya sumber, dan skala permainan (ADR-001) sudah dipilih.

**Perubahan urutan kerja:** tahap 1 (peta) dan persiapan skema data pada tahap 2 boleh direncanakan lebih dulu. Tahap 3 dan seterusnya terhalang sampai ADR-002 selesai.

### 23 Desember 2026: pencocokan peta, putaran pertama

Hasil lengkap ada di `11_MAP_GEOREFERENCE/HISTORIC_TO_GAME_COORDINATE_REPORT.md`. Perubahan terhadap temuan audit:

| Temuan | Pembaruan |
|---|---|
| K-03, poros kota | Diperkuat: 19 landmark segaris pada 2,17° ke barat, sepanjang 7,8 km |
| T-01 dan T-02, skala | Diperkuat: istana sekitar 11% Imperial City pada peta Qianlong, bukan 36% |
| S-01, Sungai Air Emas | Terkonfirmasi berada di antara Wumen dan Taihemen |
| R-004, UNESCO | Sekarang sudah dibaca |
| R-006, peta 1750 | Tetap tidak bisa diakses |
| Bagian 5.7, gerbang samping | Letak sekitar 86% panjang tembok dari utara, didukung dua sumber |

ADR-002 tetap `DEFER`. Penghalang yang tersisa adalah skala permainan (ADR-001).

### 23 Desember 2026: skala istana dipilih

**Keputusan pemilik:** "Istana monumental". Dicatat sebagai ADR-001 (`Accepted`) di `docs/decisions/ADR-001-MONUMENTAL-PALACE-SCALE.md`.

ADR-002 tentang posisi istana kini berstatus `Proposed` di `docs/decisions/ADR-002-FORBIDDEN-CITY-ANCHOR.md` dan menunggu persetujuan.

**Koreksi:** bagian 5.5 dan tabel pilihan di atas menyebut pergeseran 167 blok ke utara membebaskan istana dari vault. Itu hanya benar untuk garis tembok dan parit. Badan Wumen menjorok sekitar 107 blok ke selatan garis tembok, sehingga tetap mengenai vault.

### 23 Desember 2026: analisis tambahan posisi istana

Pemilik meminta jangkar (2600, 3275) tidak difinalkan. Analisis tambahan ada di `11_MAP_GEOREFERENCE/PALACE_ANCHOR_ALTERNATIVES_REPORT.md`.

- ADR-002 tetap `Proposed`. Usulannya berubah menjadi (2380, 3050), yang bebas dari Vault dan Taman Timur.
- ADR-003 (`Proposed`): Vault bisa dipindahkan tanpa kehilangan data, tetapi tidak perlu bila ADR-002 memakai posisi tersebut.
- ADR-014 (`Proposed`): ukuran aula lama tidak cocok dengan skala monumental.

### 23 Desember 2026: Kandidat C dipilih sebagai PROVISIONAL

Pemilik memilih (2380, 3050) sebagai kandidat utama, belum sebagai jangkar resmi, dan menegaskan Vault tetap di lokasi lama. Audit lengkap ada di `11_MAP_GEOREFERENCE/CANDIDATE_C_FINAL_AUDIT.md`.

- Koreksi: jarak Wumen ke Vault 18 blok, bukan minimal 32. Usulan koreksi titik: (2378, 3033).
- Ukuran aula kini memakai angka resmi Museum Istana. ADR-002 dan ADR-014 tetap `Proposed`.
- Nama Taiji Dian baru dipakai pada akhir Qing; untuk 1790 dipakai Qixiang Gong.

### 23 Desember 2026: koreksi Kandidat C disetujui, tetap PROVISIONAL

- Kandidat C berpindah dari (2380, 3050) ke (2378, 3033). Status tetap `PROVISIONAL`; koordinat kanonis tidak berubah.
- Vault lama tetap di tempat. Batas Inner City Z 5483 tetap usulan dan belum disetujui.
- Belum ada izin konstruksi Minecraft.
- Jarak minimum 32 blok terpenuhi pada semua pasangan struktur yang diperiksa. Konflik yang tersisa ada di `11_MAP_GEOREFERENCE/CANDIDATE_C_FINAL_AUDIT.md`, bagian 8.

### 23 Desember 2026: status tiga situs lama

Pemilik menandai tembok luar lama, jalan lingkar utara lama, dan Forbidden City lama sebagai `LEGACY / MIGRATION_PENDING`. Bersama Vault dan History Hall lama, kelimanya tercatat di `08_DATA/LEGACY_STATUS_REGISTER.csv`. Data kanonis tidak diubah dan tidak ada situs yang dipindahkan atau dihapus.

### 23 Desember 2026: Z 5483 menjadi dasar perencanaan

Pemilik memakai Z 5483 sebagai batas selatan Inner City untuk perencanaan, dengan status `PROPOSED`. Dampaknya ada di `11_MAP_GEOREFERENCE/CAPITAL_S2_IMPACT_REPORT.md` dan ADR-015. Target 5.000 × 10.000 blok tetap terpenuhi, dan perubahan proporsi ditandai `EXPANDED_CANON`. Data kanonis dan `ZONE_LAYOUT.csv` asli tidak diubah.

### 23 Desember 2026: usulan ADR migrasi

ADR-016 (Forbidden City lama) dan ADR-017 (tembok luar lama) disusun dengan status `PROPOSED`. Keduanya mengusulkan pengarsipan di tempat dan pemanfaatan ulang desain. Snapshot dan daftar checksum pelestarian ada di `08_DATA/`. Data kanonis, blueprint, dan aset lama tidak berubah.

### 23 Desember 2026: ADR-016 dan ADR-017 disetujui

Pemilik menyetujui pengarsipan di tempat dan pemanfaatan ulang desain untuk Forbidden City lama dan tembok luar lama. Tanda arsip disiapkan di branch terpisah `migration/adr-016-017` dan baru diterapkan setelah pemilik meninjau perbedaannya.

### 23 Desember 2026: tanda arsip diterapkan dan konflik terbuka dipelajari

- Tanda arsip ADR-016 dan ADR-017 diterapkan di `stage-03-docs` setelah cadangan kedua terlihat utuh di OneDrive. Nilai lama tidak berubah, dan `main` tidak disentuh.
- Tabrakan denah turun dari 12 menjadi 1, yaitu jalan Qianmen dengan Pasar.
- Studi konflik terbuka ada di `11_MAP_GEOREFERENCE/CAPITAL_OPEN_CONFLICTS_REPORT.md`. Semua sketsanya `PROPOSED`.
- Kandidat C tetap `PROVISIONAL`, dan Z 5483 tetap `PROPOSED`.

### 23 Desember 2026: draf ADR-005, sudut poros

Pemilik memilih 2,2° ke barat dari utara geografis sebagai dasar draf ADR-005. Statusnya `PROPOSED`, dan D-007 (2,5°) belum diganti. Perbandingan koordinat ada di `11_MAP_GEOREFERENCE/AXIS_ANGLE_COORDINATES.csv`. Data kanonis dan blueprint lama tidak berubah.

### 23 Desember 2026: rekonsiliasi bukti ADR-005

Kedua makalah dibaca lengkap. Tabel 2 Baratta & Magli mencantumkan 2,33°, bukan 2,5° seperti di teksnya. Draf ADR-005 direvisi dan tetap `PROPOSED` dengan rekomendasi 2,2°. Laporan: `11_MAP_GEOREFERENCE/AXIS_EVIDENCE_RECONCILIATION_REPORT.md`.

### 23 Desember 2026: ADR-005 disetujui

Pemilik menetapkan 2,2° ke barat dari utara geografis sebagai standar sumbu utama Forbidden City dan poros upacara. Ini keputusan desain, bukan kepastian historis untuk 1790. Untuk sumbu utama, D-007 (2,5°) digantikan. Arah badan bangunan, bentuk tembok istana, Duanmen terhadap Vault, dan jalan utara Z 1640 tetap terbuka. Data kanonis tidak berubah.

### 23 Desember 2026: draf ADR-015 direvisi setelah audit

Batas selatan Inner City Z 5483 diaudit pada sumbu 2,2° dan dibandingkan dengan Z 4550 memakai aturan yang sama. ADR-015 tetap `PROPOSED`. Angka 39 blok untuk plaza Z 4550 dikoreksi menjadi 106. Laporan: `11_MAP_GEOREFERENCE/INNER_CITY_BOUNDARY_AUDIT_REPORT.md`.

### 23 Desember 2026: ADR-015 disetujui

Pemilik menetapkan batas selatan Inner City di Z lokal 5483 (dunia 483), sebagai muka dalam tembok selatan. Dasarnya parcel Administrasi dan History Hall yang dipertahankan ditambah margin 32 blok; bila salah satunya berubah, ADR-015 dibuka kembali. Z 4550 tercatat sebagai alternatif yang ditolak. Tembok, gerbang, jalan, distrik, dan batas zona lain belum disetujui. Data kanonis tidak berubah.

### 23 Desember 2026: draf ADR-012 disusun

ADR-012 mengusulkan istana 1.201 × 1.551 blok, jangkar berupa blok, dan satu aturan pembulatan. Statusnya `PROPOSED`. Hasilnya ada di folder `12_GRID_QUANTIZATION/`. Kandidat C tetap `PROVISIONAL`, dan data kanonis tidak berubah.

### 23 Desember 2026: ADR-012 disetujui

Pemilik menetapkan ukuran Forbidden City 1.201 × 1.551 blok, diukur pada muka luar tembok istana, dengan satu blok pusat. Kebijakan pembulatan dan spesifikasi grid berlaku untuk geometri baru. Sudut resmi tetap 2,2° (ADR-005); 1:26 hanya perwakilan raster. Migrasi dicatat sebagai pekerjaan tersendiri. Data kanonis, blueprint lama, dan Kandidat C tidak berubah.

### 23 Desember 2026: audit lokasi untuk ADR-002

Kandidat C diaudit dengan geometri ADR-012 dan dibandingkan dengan seluruh titik di Inner City. Rekomendasinya menerima (2378, 3033) dengan syarat. ADR-002 tetap `PROPOSED` dan Kandidat C tetap `PROVISIONAL`. Hasilnya di folder `13_SITE_SELECTION/`.
