# FORBIDDEN CITY CONSTRUCTION READINESS REPORT

Tanggal: 24 Desember 2026. Status: **untuk ditinjau pemilik**. Belum ada yang dibangun. Koordinat kanonis dan ADR Accepted tidak diubah.

## 1. Jawaban singkat

| Pertanyaan | Jawaban |
|---|---|
| 1. Apa yang sudah siap? | **Lokasi, ukuran luar, poros, letak relatif bangunan, dan 112 NPC.** Belum ada satu pun bangunan yang siap dibangun |
| 2. Apa yang belum siap? | **Blueprint: 0 dari 64 bagian punya gambar siap bangun.** Tembok, gerbang, dan aula utama juga menunggu keputusan |
| 3. Apa blocker yang benar-benar memengaruhi Forbidden City? | Tujuh, di bagian 4. **Banjir ekstrem dan infrastruktur luar kota tidak termasuk** |
| 4. Berapa zona konstruksi? | **12 zona** |
| 5. Apa yang bisa digambar sekarang? | **38 bagian**, terutama Enam Istana Timur, kompleks Ningshou, dan kompleks Cining |
| 6. Zona prototipe terbaik? | **Kompleks Jingren Gong** (景仁宫) di zona FC-08, 79 × 95 blok |
| 7. Apa pekerjaan terakhir sebelum membangun? | Empat keputusan pemilik, satu blueprint lengkap, alat penempatan dengan rollback, dan ruang disk |

![Zona konstruksi](CONSTRUCTION-ZONES.svg)

## 2. Klasifikasi setiap bagian

| Klasifikasi | Jumlah | Contoh |
|---|---|---|
| READY FOR CONSTRUCTION | **0** | Tidak ada. Setiap bangunan wajib punya denah, tampak, potongan, dan hitungan bahan |
| NEEDS BLUEPRINT | **38** | Jingren Gong, Yangxin Dian, Cining Gong, Huangji Dian, Wenhua Dian |
| NEEDS DESIGN DECISION | **25** | Taihe Dian, Wumen, tembok, moat, Qianqing Gong |
| BLOCKED BY EXTERNAL DEPENDENCY | **1** | Kompleks bawah tanah; ADR-004 belum ditulis |

Daftar lengkap beserta koordinat lokal dan dunia: [`BUILDING_STATUS.csv`](BUILDING_STATUS.csv).

## 3. Sepuluh aspek yang diperiksa

| # | Aspek | Keadaan | Klasifikasi |
|---|---|---|---|
| 1 | Koordinat dan ukuran | Blok pusat lokal (2378, 3033), dunia (23878, −1967). Muka luar tembok 1.201 × 1.551. Sudah Accepted | **Siap sebagai dasar** |
| 2 | Tembok, gerbang, menara, halaman, poros | Poros 2,2° Accepted. Tebal, tinggi, dan bentuk tembok belum diputuskan; badan empat gerbang juga belum | NEEDS DESIGN DECISION |
| 3 | Istana utama | Letak ada. Ukuran badan dan tinggi menunggu ADR-014 | NEEDS DESIGN DECISION |
| 4 | Istana bagian dalam dan kediaman | Letak dan garis luar 12 istana ada. Tujuh bisa digambar; lima perlu keputusan bentuk 1790 | NEEDS BLUEPRINT |
| 5 | Taman, kolam, jembatan | Taman Kekaisaran bisa digambar. Taman Qianlong menunggu daftar 27 bangunan. Lima jembatan Air Emas belum punya ukuran | Campuran |
| 6 | Moat, sungai, drainase, elevasi | Tanah Y 64 dan moat Y 62 jelas. Arti "muka air Y" dan elevasi lantai belum ditetapkan | NEEDS DESIGN DECISION |
| 7 | Jalan, penjagaan, jalur NPC | Aturan lebar ada: jalur utama 7–11, koridor 5. Pos jaga belum punya letak | NEEDS BLUEPRINT |
| 8 | Hubungan dengan sekitar | Tidak ada tabrakan. Duanmen dan Vault hanya memengaruhi sisi selatan Wumen | Tidak menghalangi |
| 9 | Kesesuaian dengan 112 NPC | Model siap dan muat di pintu 3 blok. Jadwal dan jalur kerja belum ada | Integrasi, sesudah bangunan ada |
| 10 | Blueprint per zona | **Belum ada di zona mana pun.** Blueprint lama diarsipkan (ADR-016) dan tidak boleh dibangun | NEEDS BLUEPRINT |

**Catatan tahun 1790 yang memengaruhi gambar:**
- Yanxi Gong terbakar pada 1845, jadi bentuk sekarang tidak berlaku.
- Qianqing Gong yang sekarang dibangun pada 1798, dan Taihemen sesudah kebakaran 1888.
- Chuxiu Gong dan Yikun Gong disatukan pada akhir Qing; Changchun Gong dan Qixiang Gong juga perlu diperiksa.
- Garis bangunan yang dipakai adalah keadaan **masa kini** pada skala istana. Letaknya sah dipakai menurut ADR-001, tetapi bukan denah 1790.

## 4. Blocker yang benar-benar memengaruhi Forbidden City

| # | Blocker | Menghalangi | Cara menutup |
|---|---|---|---|
| 1 | **Belum ada blueprint siap bangun** | Semua zona | Mulai dari satu kompleks prototipe |
| 2 | **Arah badan bangunan** belum diputuskan: sejajar grid atau miring 2,2° | Semua zona | Keputusan pemilik, bagian 9 |
| 3 | **Atap kuning.** Minecraft 1.21.1 tidak punya tangga dan pelat genteng kuning mengilap untuk atap melengkung. Yang terdekat hanya bambu dan batu pasir | Semua atap utama | Tambah satu set blok atap di mod |
| 4 | **Tidak ada alat pembangun.** Mod baru berisi NPC; belum ada penempatan blok, cadangan, atau rollback | Semua zona | Alat kecil di mod, diuji pada prototipe |
| 5 | **Drive C: hampir penuh**, tersisa sekitar 1 GB. D: punya sekitar 196 GB | Menjalankan Minecraft dan build | Kosongkan C:, taruh dunia uji di D: |
| 6 | **ADR-014** belum disahkan: ukuran badan aula, dan Taihe Dian 56 atau 69 blok | FC-02 sampai FC-05 | Putuskan **sesudah** prototipe |
| 7 | **Tebal, tinggi, dan bentuk tembok** | FC-01 dan FC-02 | Putuskan sebelum FC-01; tidak menghalangi prototipe |

### Yang bukan blocker Forbidden City

| Hal | Mengapa tidak menghalangi | Tempatnya |
|---|---|---|
| ADR-007, banjir ekstrem, penerima hilir | Air di Minecraft diam. Moat digambar pada muka air tetap; banjir tidak terjadi sendiri di dalam game | BACKLOG |
| Batas keluar 17 m³/detik, pembukaan darurat | Berada 15 km di selatan istana | BACKLOG |
| Survei lahan luar kota, permukiman Java | Tidak berbagi lahan dengan istana | BACKLOG |
| Dinding Jingshan (ADR-008) | Di luar moat utara | BACKLOG |
| Bedrock | Ditunda pemilik | Ditunda |

Risiko hidrologinya tetap tercatat dan tidak dihapus. Yang diperlukan istana hanya **drainase halaman, moat, dan Air Emas Dalam**, masing-masing di dalam blueprint zonanya.

## 5. Dua belas zona konstruksi

| Zona | Isi | Luas, blok² | Bangunan di garis peta | Perkiraan bahan, ribu blok | Halangan utama |
|---|---|---|---|---|---|
| FC-01 | Tembok, Shenwumen, Donghuamen, Xihuamen, empat menara, moat | 49.212 | 7 | 167, belum termasuk tinggi tembok | Tebal dan tinggi tembok |
| FC-02 | Wumen, Air Emas Dalam, lima jembatan | 77.400 | 7 | 254 | ADR-014; ukuran jembatan |
| FC-03 | Taihemen, halaman upacara, Tiren Ge, Hongyi Ge | 146.250 | 16 | 324 | Badan Taihemen |
| FC-04 | Taihe Dian, Zhonghe Dian, Baohe Dian, teras | 168.750 | 35 | 738 | ADR-014 |
| FC-05 | Qianqingmen, Qianqing Gong, Jiaotai Dian, Kunning Gong | 124.050 | 88 | 422 | ADR-014 |
| FC-06 | Taman Kekaisaran, Qin'an Dian | 56.580 | 45 | 122 | – |
| FC-07 | Enam Istana Barat, Yangxin Dian, Chonghua Gong | 82.305 | 131 | 311 | Bentuk 1790 di empat istana |
| **FC-08** | **Enam Istana Timur**, Zhai Gong, Yuqing Gong, Fengxian Dian | 135.405 | 221 | 542 | Hanya Yanxi Gong |
| FC-09 | Kompleks Ningshou, Taman Qianlong | 156.857 | 166 | 547 | Daftar 27 bangunan |
| FC-10 | Cining Gong, Shoukang Gong, Yuhua Ge | 225.556 | 150 | 698 | – |
| FC-11 | Wenhua Dian, Wenyuan Ge, kediaman pangeran, dapur, tabib | 336.424 | 175 | 739 | – |
| FC-12 | Wuying Dian dan layanan barat | 303.962 | 108 | 765 | Letak layanan |

- Zona menutup seluruh 1.862.751 blok² tanpa tumpang tindih. Moat, badan Wumen di luar tembok, dan jembatan berada di luar angka itu.
- **Bahan hanya perkiraan kasar, ±50%**, dari luas atap dan halaman. Jumlahnya sekitar 5,6 juta blok. Angka resmi harus dihitung dari peta voxel tiap blueprint.

## 6. Prototipe Stage 04: Jingren Gong

| Calon | Kelebihan | Kelemahan | Hasil |
|---|---|---|---|
| **Jingren Gong** | Satu kompleks lengkap, kecil, tanpa keputusan yang tertunda di ADR-014 atau tembok | Bukan ikon utama | **Dipilih** |
| Taihe Dian | Paling ikonis | Menunggu ADR-014; terasnya sangat besar; tidak menguji halaman atau rumah tinggal | Berikutnya |
| Tembok dan menara sudut | Menguji kemiringan 2,2° | Tebal dan tinggi belum diputuskan; tanpa interior | Contoh 52 blok ikut diuji |
| Taman Kekaisaran | Indah | Tidak menguji aula, atap besar, atau interior | Nanti |

**Mengapa Jingren Gong tepat:**
1. **Muat di petak 128 × 128**, ukuran prototipe yang diminta PRD konstruksi.
2. **Menguji hampir semua hal sekaligus:** gerbang, tembok, dua halaman, aula berteras, empat sayap, dua jenis atap, interior, drainase, dan jalur NPC.
3. **Bisa diulang.** Bila berhasil, sebelas istana lain memakai kosakata yang sama dengan denah berbeda.
4. **Cocok dengan 1790.** Menurut Wikipedia berbahasa Mandarin, kompleks ini mempertahankan tata letak dua halaman dari awal Ming, dan catatan tahun 1776 menempatkan Selir Ying di sana [1]. **NPC Selir Mulia Ying (CHR-B2D3E956) sudah ada.** Sumber ini sekunder dan belum dicocokkan dengan Museum Istana. Penghuni pada 1790 sendiri tidak tercatat.

### Isi prototipe

| Bagian | Ukuran garis luar, X × Z | Keterangan dari sumber [1] |
|---|---|---|
| Kompleks | 79 × 95 | Dua halaman |
| Gerbang Jingrenmen | Sekitar 9 × 5 | Menghadap selatan |
| Tembok layar batu | Belum ada ukuran | Di dalam gerbang |
| Aula utama | 45 × 21, dengan teras depan 29 × 13 | Lima petak; atap *xieshan* kuning |
| Dua sayap halaman depan | 13 × 23 dan 13 × 21 | Tiga petak; atap *yingshan* kuning |
| Dua sayap halaman belakang | 13 × 19 dan 15 × 19 | Tiga petak; atap *yingshan* kuning |
| Aula belakang | 41 × 15 | Lima petak; atap *yingshan* kuning |
| Enam kamar samping | Sisi 7 sampai 17 blok | Di samping aula dan sayap |
| Paviliun sumur | Belum ada ukuran | Sudut barat daya halaman belakang |

- Pusat aula utama: lokal (2509, 2641), dunia (24009, −2359). Letak itu dipakai nanti. **Prototipe dibangun dulu di dunia uji terpisah.**
- Perkiraan bahan sekitar 25 ribu blok, ±50%. Rincian bagian: [`PROTOTYPE_PARTS.csv`](PROTOTYPE_PARTS.csv).
- Elevasi yang diusulkan: halaman Y 64, lantai sayap Y 65, lantai aula utama Y 66. Fondasi tidak lebih dalam dari Y 57, agar kompleks bawah tanah tetap bebas dirancang.

## 7. NPC di Forbidden City

| Kelompok | Jumlah | Zona |
|---|---|---|
| Penghuni: kaisar, empat selir, dua putra, dua putri | 9 | FC-04, 05, 07, 08, 11 |
| Pegawai istana | 12 | Semua |
| Dewan Agung dan Sekretaris Agung | 7 | FC-03, 05, 07 |
| Penjaga istana | 5 | FC-01, 02, 05 |
| Layanan istana | 6 | FC-11, 12 |
| Pejabat pusat, datang untuk audiensi | 14 | FC-03, 04 |
| Pejabat daerah, hanya saat upacara | 31 | FC-03 |
| Di luar Forbidden City | 28 | – |
| **Jumlah** | **112** | |

- **84 dari 112 NPC punya tempat di istana.** Pembagian ini usulan rancangan, bukan klaim sejarah: [`NPC_PLACEMENT.csv`](NPC_PLACEMENT.csv).
- **Tidak ada NPC permaisuri** di Stage 02. Kunning Gong perlu diisi pegawai dan upacara, atau dibiarkan tanpa penghuni.
- Ukuran tubuh NPC 0,6 × 1,95 blok. Pintu paling kecil 3 lebar × 3 tinggi agar topi dan aksi tidak terpotong.
- NPC sekarang berjalan acak dan menyapa. Jadwal, penjagaan, dan patroli belum dibuat.
- NPC di balik tembok tetap digambar. Pengaruhnya pada FPS harus diukur di prototipe.
- Satu NPC, E'ertai, ditandai kemungkinan berasal dari luar periode.

## 8. Rencana Stage 04

| Tahap | Isi | Selesai bila |
|---|---|---|
| **04-0 Persiapan** | Empat keputusan; ruang disk; dunia uji di D:; alat penempatan dan rollback; blok atap | Alat lulus uji pasang, ulang, dan batalkan pada petak kosong |
| **04-1 Prototipe** | Jingren Gong lengkap, ditambah contoh tembok miring 52 blok | Semua uji di bawah lulus dan **pemilik menyetujui** |
| **04-2 Aula besar** | Zhonghe Dian, lalu Taihe Dian dan Baohe Dian (FC-04) | ADR-014 diputuskan dengan bukti dari prototipe |
| **04-3 Poros upacara** | FC-03, FC-05, FC-02 | Pemain bisa berjalan dari Wumen ke Kunning Gong |
| **04-4 Tembok dan moat** | FC-01 | Empat gerbang dan empat menara tertutup rapat |
| **04-5 Istana dalam** | Sisa FC-08, FC-07, FC-06 | Dua belas istana, masing-masing berbeda |
| **04-6 Kompleks khusus** | FC-09, FC-10 | Daftar Taman Qianlong punya sumber |
| **04-7 Kelembagaan dan layanan** | FC-11, FC-12 | Dapur, gudang, dan pos jaga berfungsi |

**Setiap zona melewati urutan yang sama:** blueprint, hitungan bahan, uji kering, cadangan, pasang per petak 16 × 16, periksa, isi interior, masukkan NPC, setujui.

**Isi wajib setiap blueprint:** denah tiap lantai, empat tampak, dua potongan, denah atap, grid kolom, daftar ruang, pintu dan jendela, elevasi, drainase, palet blok, titik NPC, dan bahan yang dihitung dari peta voxel.

### Uji di Minecraft dan validasi hasil

| Uji | Lulus bila |
|---|---|
| Bangunan sama dengan blueprint | Selisih 0 blok |
| Pemasangan ulang | Tidak mengubah satu blok pun |
| Rollback | Petak kembali persis seperti cadangan |
| Simpan dan buka lagi | Bangunan dan NPC tetap ada |
| Jalur NPC | Dari gerbang ke setiap ruang tanpa macet |
| Jalur pemain | Tanpa lompat paksa atau jalan buntu |
| Atap dan interior | Tidak ada lubang, ruang kosong palsu, atau atap tanpa penyangga |
| Hujan | Halaman punya jalur air keluar |
| Performa | FPS dengan 10 dan 25 NPC dicatat di PC ini, tanpa shader |
| Tampilan | Tangkapan layar dari empat sisi dan di dalam, untuk ditinjau pemilik |

## 9. Pekerjaan terakhir sebelum pembangunan

**Empat keputusan pemilik:**

| # | Keputusan | Saran |
|---|---|---|
| 1 | Prototipe pertama | **Jingren Gong** |
| 2 | Arah badan bangunan | **Sejajar grid.** Hanya letak di poros dan tembok luar yang mengikuti 2,2°. Dinding dan atap jadi lurus, dan interiornya mudah dipakai |
| 3 | Elevasi | **Halaman Y 64, lantai Y 65 atau lebih tinggi** |
| 4 | Blok atap kuning | **Tambahkan satu set di mod:** blok penuh, tangga, pelat, dan bubungan |

**Lalu dikerjakan berurutan:**
1. Blueprint lengkap Jingren Gong, dengan bahan dari peta voxel.
2. Alat penempatan, cadangan, dan rollback di mod Fabric 1.21.1.
3. Kosongkan drive C:, dan buat dunia uji di D:.
4. Tinjauan pemilik atas blueprint. **Baru sesudah itu prototipe dibangun.**

**Perlu dirapikan, tetapi tidak menghalangi prototipe:**
- 20 dari 64 bagian belum ada di registri Stage 03, termasuk ke-12 istana dan menara sudut.
- `transform_palace_coordinates.py` dan `CAPITAL_MASTERPLAN_PROPOSAL.json` masih memakai jangkar lama. **Jangan dipakai.** Pakai `BUILDING_STATUS.csv`.
- ID `juqinzhai` salah eja; seharusnya `juanqinzhai`.
- Kediaman pangeran (南三所) dicocokkan dengan 撷芳殿 di peta. Pencocokan itu perlu sumber.

## 10. Dasar dan batas audit

- **Accepted:** ADR-001, 002, 005, 012, 016. **Usulan:** ADR-014, seluruh isi bagian 5 sampai 8.
- Garis bangunan: OpenStreetMap, ODbL 1.0, 1.152 garis, keadaan masa kini.
- Tidak ada yang diuji di Minecraft untuk laporan ini.
- Menghitung ulang: `python readiness.py --out .` dan `python test_readiness.py` dari folder ini.

1. 景仁宮, Wikipedia bahasa Mandarin, dibaca 24 Desember 2026: https://zh.wikipedia.org/wiki/景仁宫. Halaman Museum Istana dan Baidu Baike tidak bisa dibuka.
