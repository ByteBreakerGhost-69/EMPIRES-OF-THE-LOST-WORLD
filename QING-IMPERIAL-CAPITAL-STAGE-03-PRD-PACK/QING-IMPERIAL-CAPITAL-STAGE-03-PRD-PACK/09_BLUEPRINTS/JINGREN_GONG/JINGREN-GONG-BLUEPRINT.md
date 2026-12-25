# Blueprint Jingren Gong (景仁宫)

Tanggal: 25 Desember 2026. **Revisi 3.** Revisi 1 disetujui pemilik sebagai spesifikasi prototipe. Revisi 2 (rincian interior) dan revisi 3 (semua perabot bisa dipakai) dibuat atas permintaan pemilik. **Tampilan revisi 3 disetujui pemilik pada 25 Desember 2026**, dan revisi ini ditetapkan sebagai acuan konstruksi; **dibangun di dunia produksi pada tanggal yang sama** ([laporan](../../17_MAIN_WORLD/JINGREN-GONG-FIRST-CONSTRUCTION-REPORT.md)). Hasil uji di dalam gim: [laporan alat konstruksi](JINGREN-GONG-CONSTRUCTION-TOOL-REPORT.md).

![Kompleks dari tenggara](drawings/VIEW-01-COMPOUND.png)

## 0. Yang berubah di revisi 3

- **Semua perabot bisa dipakai** dengan klik kanan: 95 dari 115 jenis blok istana. Yang 20 lagi adalah bagian bangunan, seperti dinding, balok, dan lantai. Daftarnya di bagian 4.
- **Ranjang besar 4 × 2 blok** berkelambu di kamar tidur. Bisa diduduki, ditiduri malam hari, dan menjadi titik lahir, seperti kasur Minecraft. Dipan pelayan dan penjaga juga kasur sungguhan.
- **Cermin besar** yang memantulkan ruangan, pemain, dan NPC, di kamar tidur dan ruang busana.
- **Pintu dan gerbang bisa ditutup.** NPC membukanya sendiri, lalu menutupnya lagi.
- **Tidak berubah:** ukuran, letak, elevasi, bentuk atap, 13 bangunan, 17 ruang, serta titik dan jalur NPC.

Revisi 2 sebelumnya menambah blok istana bergaya Minecraft, mengisi ulang ke-17 ruang, dan memasang papan nama 景仁門, 景仁宮, dan 贊德宮闈.

![Cermin besar](../../../../mod-java/QA/acceptance/palace/91_mirror_with_a_guest.jpg)

## 1. Ringkasan

| Hal | Nilai |
|---|---|
| Area kerja | 79 × 95 blok, di petak uji 128 × 128 mulai X 24, Z 16 |
| Rentang tinggi | Y 59 sampai Y 85; halaman Y 64 |
| Bangunan | 13 bangunan beratap, teras, paviliun sumur, tembok layar, tembok keliling |
| Ruang | 17, semuanya berperabot dan bisa dicapai dari gerbang |
| Bahan | **40.197 blok, 145 jenis**; 14.276 di antaranya blok kustom |
| Arah | Sejajar grid; tidak ada bangunan yang diputar |
| Pemeriksaan | Dimuat dengan kelas Minecraft 1.21.1 asli tanpa satu pun blok ditolak. Diuji di dunia terpisah; lihat laporan alat konstruksi |

"Halaman Y 64" berarti blok paving berada di lapisan Y 64. Lantai bangunan berada di Y 65 atau Y 66.

## 2. Gambar

| Lembar | Isi |
|---|---|
| [A-01](drawings/A-01-SITE-PLAN.svg) | Denah keseluruhan |
| [F-01](drawings/F-01-FLOOR-PLAN.svg) | Denah lantai dan ruang |
| [B-01](drawings/B-01-COMPOUND-ELEVATIONS.svg) | Tampak depan, belakang, dan kedua samping |
| [D-01](drawings/D-01-COMPOUND-SECTIONS.svg) | Empat potongan kompleks |
| [S-01](drawings/S-01-FOUNDATION-COLUMNS-DRAINAGE.svg) | Pondasi, kolom, dan drainase |
| [R-01](drawings/R-01-ROOF-FRAME.svg) | Rangka kayu atap |
| [T-01](drawings/T-01-ROOF-DETAIL.svg) | Detail atap |
| [H-01](drawings/H-01-MAIN-HALL.svg) | Aula utama |
| [H-02](drawings/H-02-REAR-HALL.svg) | Aula belakang |
| [H-03](drawings/H-03-FRONT-WING.svg), [H-04](drawings/H-04-BACK-WING.svg) | Sayap depan dan sayap belakang |
| [H-05](drawings/H-05-NORTH-SIDE-ROOM.svg), [H-06](drawings/H-06-SOUTH-SIDE-ROOM.svg), [H-07](drawings/H-07-EAR-SIDE-ROOM.svg) | Tiga jenis kamar samping |
| [H-08](drawings/H-08-GATE.svg) | Gerbang |
| [H-09](drawings/H-09-WELL-SCREEN-WALL.svg) | Sumur, tembok layar, tembok keliling |
| [L-01](drawings/L-01-LIGHTING.svg) | Cahaya |
| [N-01](drawings/N-01-NPC-MAP.svg) | Titik kegiatan dan jalur NPC |
| [P-01](drawings/P-01-BLOCK-PALETTE.svg) | Palet blok |
| [K-01](drawings/K-01-CUSTOM-BLOCKS.png) | Keluarga genteng kuning |
| [K-02](drawings/K-02-PALACE-BLOCKS.png) | Keluarga blok istana |
| [Interior](drawings/VIEW-02-INTERIOR-CUTAWAY.png), [aula utama terbuka](drawings/VIEW-03-MAIN-HALL-CUTAWAY.png) | Gambar tiga dimensi |

Setiap lembar H memuat empat tampak, dua potongan, denah lantai, dan denah atap. Bangunan timur adalah cermin bangunan barat, kecuali perabotnya.

![Denah lantai](drawings/F-01-FLOOR-PLAN.svg)

## 3. Ukuran dan elevasi

| Bangunan | Atap, X × Z | Badan | Lantai | Kolom | Puncak |
|---|---|---|---|---|---|
| Aula utama | 45 × 21 | 41 × 17 | Y 66 | 7 | Y 85 |
| Aula belakang | 41 × 15 | 41 × 11 | Y 66 | 6 | Y 80 |
| Sayap depan, dua | 14 × 21 | 11 × 21 | Y 65 | 5 | Y 77 |
| Sayap belakang, dua | 14 × 19 | 11 × 19 | Y 65 | 5 | Y 77 |
| Kamar samping utara, dua | 9 × 11 | 7 × 11 | Y 65 | 4 | Y 75 |
| Kamar samping selatan, dua | 9 × 7 | 7 × 7 | Y 65 | 4 | Y 75 |
| Kamar samping aula belakang, dua | 15 × 9 | 15 × 7 | Y 65 | 4 | Y 75 |
| Gerbang | 11 × 7 | 11 × 5 | Y 65 | 5 | Y 75 |
| Teras depan | – | 29 × 11 | Y 66 | – | – |
| Tembok keliling | – | Tebal 3 | – | – | Y 72 |

- **Pintu:** gerbang 5 × 5, aula utama dan aula belakang 5 × 4, bangunan lain 3 × 3.
- **Struktur:** kolom, balok bertingkat, gording, papan atap, lalu genteng. Jarak bebas antargording paling lebar 3 blok.
- **Drainase:** empat saluran setengah blok menuju empat lubang di tembok selatan.

![Aula utama terbuka](drawings/VIEW-03-MAIN-HALL-CUTAWAY.png)

## 4. Blok kustom

### Blok istana
Ke-115 blok memakai tekstur 16 × 16 piksel yang digambar sendiri dan model kotak seperti blok Minecraft biasa.

| Barang | Yang terjadi saat diklik kanan |
|---|---|
| Ranjang besar, dipan berkasur | Siang: duduk. Malam: tidur sampai pagi |
| Kelambu, sekat lukis, pintu, gerbang, jendela | Dibuka atau ditutup, sekaligus satu pasang |
| Singgasana, kursi, bangku, dipan, bak mandi, karpet | Duduk. Di singgasana, NPC di aula memberi hormat |
| Cermin | Memantulkan ruangan. Dengan topi atau baju di tangan: langsung dipakai |
| Peti, lemari, rak, guci, keranjang | Menyimpan 9 atau 27 tumpuk barang |
| Lampu, lentera, lilin, anglo, pedupaan | Dinyalakan atau dipadamkan |
| Tungku | Memasak |
| Meja dapur | Meja kerja biasa |
| Meja lain | Menaruh satu barang di atasnya |
| Hidangan, buah, kukusan, teh | Dimakan atau diminum; hidangan terisi lagi setelah 2 menit |
| Gulungan, rak buku | Dibaca |
| Gantungan jubah | Memakai jubah naga panjang |
| Guqin, gong, jam | Berbunyi; nada guqin tergantung tempat yang diklik |
| Alat tulis, pemintal, bidangan sulam, lumpang | Kertas menjadi kaligrafi, wol menjadi benang, benang menjadi karpet, tulang menjadi tepung |
| Tempayan, sumur, baskom | Mengisi ember atau botol |
| Papan catur go, lukisan, papan nama, tanaman, ramuan, sapu | Berganti keadaan, atau memberi keterangan |

- Barang yang sedang dipakai tidak dianggap rusak oleh alat konstruksi.

- [Daftar dan bentuknya](palace_blocks.py), [teksturnya](palace_textures.py), dan aset jadinya di `palace_blocks/`.
- Huruf pada papan nama berasal dari GNU Unifont 15.1.05, lisensi SIL OFL 1.1.
- Rancangannya umum bergaya Qing, **bukan tiruan artefak tertentu**.
- NPC tidak berjalan menembus atau naik ke atas perabot ini.

![Blok istana](drawings/K-02-PALACE-BLOCKS.png)

### Genteng kuning

Keluarga ini terdiri dari delapan blok: genteng penuh, tangga, pelat, tepi atap, bubungan utama, ujung bubungan, bubungan lereng, dan bubungan sudut dengan lima patung kecil.

- [Spesifikasi](custom_blocks/SPECIFICATION.json), model, tekstur asli 16 × 16, bahasa, dan loot sudah ada di `custom_blocks/`.
- [Kode Java](../../../../mod-java/src/main/java/empires/lostworld/registry/GlazedRoofBlocks.java) ada di mod sejak versi 0.4.0. Mod mengambil model dan teksturnya langsung dari folder ini.
- Monster tidak bisa muncul di atas genteng.

![Blok kustom](drawings/K-01-CUSTOM-BLOCKS.png)

## 5. Bahan

| Blok | Jumlah | | Blok | Jumlah |
|---|---|---|---|---|
| Bata batu | 14.494 | | Genteng penuh kuning | 1.355 |
| Kerikil | 3.182 | | Andesit poles | 1.281 |
| Terakota merah | 2.258 | | Dinding aula | 1.201 |
| Tangga genteng kuning | 1.930 | | Langit-langit naga | 923 |
| Bata lantai istana | 1.854 | | Kasau tepi atap | 710 |
| Papan cemara | 1.468 | | Jendela kisi istana | 686 |
| Kuarsa halus | 1.370 | | Tepi atap kuning | 548 |

Jumlah ini dihitung dari model voxel, bukan perkiraan. Daftar lengkap per tahap: [`MATERIALS.csv`](MATERIALS.csv).

## 6. Koordinat

| Kerangka | Sudut barat laut | Pusat aula utama | Status |
|---|---|---|---|
| Lokal blueprint | (0, 0) | (39, 48) | Dipakai semua berkas |
| Petak uji 128 × 128 | (24, 16) | (63, 64) | Untuk prototipe |
| Ibu kota, lokal | (2470, 2593) | (2509, 2641) | **Ditetapkan**, ADR-018 |
| Dunia | (23970, −2407) | (24009, −2359) | **Ditetapkan**, ADR-018 |

Sumber angkanya: [`FORBIDDEN_CITY_PLACEMENT_MANIFEST.json`](../../08_DATA/FORBIDDEN_CITY_PLACEMENT_MANIFEST.json). Titik pusat adalah blok pusat aula utama; tengah area berada satu blok di utaranya. Keputusannya: [ADR-018](../../../../docs/decisions/ADR-018-JINGREN-GONG-PLACEMENT.md).

[`COORDINATES.csv`](COORDINATES.csv) memuat setiap bagian, badan, ruang, pintu, jendela, tangga, dan kolom di keempat kerangka.

**Temuan tentang lokasi.** Bukaan di tembok utara ternyata gerbang Chengqian Gong. Karena itu:
- Z 0–2 adalah tembok tetangga dan tidak disentuh.
- Z 3–7 adalah lorong. Kompleksnya sendiri memakai Z 8–94.
- Jingren Gong hanya punya satu pintu masuk, di selatan.
- Di lokasi aslinya, badan kompleks tidak menimpa bangunan tetangga mana pun. Gerbang Chengqian masuk 12 blok ke lorong. Pemilik menetapkan bahwa ini diselesaikan pada rancangan gerbang itu, bukan dengan menggeser Jingren Gong.

## 7. NPC

17 titik kegiatan dan 10 jalur, untuk 8 karakter dari Stage 02, termasuk Selir Mulia Ying. Semua jalur dihitung untuk tubuh 0,6 × 1,95 blok tanpa melompat. Jalur terpanjang 109 langkah. Data: [`NPC_ANCHORS.csv`](NPC_ANCHORS.csv), [`NPC_ROUTES.csv`](NPC_ROUTES.csv), dan [`ROOMS.csv`](ROOMS.csv).

![Peta NPC](drawings/N-01-NPC-MAP.svg)

## 8. Urutan konstruksi

| Tahap | Isi | Blok | Diperiksa sebelum lanjut |
|---|---|---|---|
| 0 | Dunia uji, cadangan, dan petak datar pada Y 64 | 0 | Cadangan bisa dipulihkan |
| 1 | Pondasi dan drainase | 13.830 | Kedalaman; saluran sampai ke luar |
| 2 | Pelataran, teras, dan tangga | 6.636 | Elevasi lantai; bisa dilewati tanpa melompat |
| 3 | Kolom, balok, dan rangka atap | 3.268 | Kolom lurus; tidak ada yang melayang |
| 4 | Dinding, sekat, pintu, dan jendela | 8.047 | Ukuran pintu |
| 5 | Genteng kuning dan ornamen atap | 7.324 | Tidak ada lubang; sudut tangga benar |
| 6 | Interior dan furnitur | 600 | Semua ruang bisa dicapai |
| 7 | Pencahayaan dan taman | 492 | Tidak ada lantai gelap |
| 8 | NPC, uji FPS, simpan dan buka lagi | 0 | Tinjauan pemilik |

Pemasangan dibagi menjadi 36 petak 16 × 16. Batas, jumlah blok, dan sidik jari tiap petak ada di [`BATCHES.csv`](BATCHES.csv).

### Untuk pipeline

| Berkas | Isi |
|---|---|
| [`jingren_gong.voxels.json`](jingren_gong.voxels.json) | Sumber resmi: setiap blok, bagian, dan tahapnya |
| `nbt/*.nbt` | 36 struktur Minecraft standar, satu per petak; semua tahap sekaligus |

Sel kosong mulai Y 65 berarti udara. Sel kosong di bawah Y 65 tidak disentuh. Berkas NBT memerlukan blok kustom di mod versi 0.6.0.

## 9. Yang terverifikasi dan yang diasumsikan

| Golongan | Isi utama |
|---|---|
| **Keputusan pemilik** | Lokasi prototipe, ukuran area, arah grid, elevasi, genteng kuning |
| **Data peta masa kini** | Letak dan ukuran atap; selisih rancangan paling jauh 2,5 blok |
| **Sumber sekunder** [1], belum dicocokkan dengan museum | Dua halaman, jumlah petak, bentuk atap, tembok layar, teras, sumur, lima hewan atap, papan nama, dan catatan Selir Ying tahun 1776 |
| **Asumsi desain** | Semua tinggi, kelengkungan atap, bentuk gerbang, fungsi ruang, seluruh perabot dan ornamen kustom, kertas dinding, warna, pohon, lampu, dan drainase |
| **Belum diketahui** | Penghuni 1790, tinggi asli, rupa gerbang dan sumur pada 1790, perabot asli |

Belum ada sumber primer atau gambar ukur. Karena itu blueprint ini **bukan rekonstruksi 1790 yang terbukti**. Ke-40 klaim dan dasarnya: [`EVIDENCE.csv`](EVIDENCE.csv).

Disederhanakan karena batas blok: braket hanya satu lapis, motif naga disederhanakan menjadi 16 piksel, dan lima petak dibuat sama lebar.

## 10. Hasil pemeriksaan

| Pemeriksaan | Hasil |
|---|---|
| Kelas Minecraft 1.21.1: blok ditolak | 0 dari 345 keadaan |
| Kelas Minecraft 1.21.1: berkas struktur sama dengan blueprint | 36 berkas, 182.668 sel, sama persis |
| Sudut tangga yang akan berubah sendiri | 0 dari 2.030 |
| Blok yang akan lepas atau melayang | 0 |
| Lantai tempat monster bisa muncul | 0 dari 5.020 |
| Ruang yang bisa dicapai tanpa melompat | 17 dari 17 |
| Atap berlubang | 0 |

Dua uji kontrol memastikan pemeriksanya memang bisa menemukan kesalahan. Hasil mentah: [`RESULT.json`](minecraft_check/RESULT.json).

## 11. Kekurangan yang tersisa

| # | Kekurangan | Dampak | Kapan ditutup |
|---|---|---|---|
| 1 | Gambar tiga dimensi di sini memakai warna rata-rata, bukan tekstur | Rupa sebenarnya ada di laporan alat konstruksi | Selesai diuji |
| 2 | Alat pemasang dengan cadangan dan rollback | Sudah ada di mod 0.4.0 | Selesai |
| 3 | Genteng kustom | Sudah ada di mod 0.4.0 | Selesai |
| 4 | **Drive C: tersisa sekitar 0,7 GB** | Build dan uji gim bisa gagal | Perlu tindakan pemilik |
| 5 | Pantulan cermin menjangkau 30 blok ke depan dan 16 blok ke samping | Yang lebih jauh tampak sebagai langit | Batas rancangan |
| 6 | NPC belum punya jadwal; titik dan jalur baru berupa data | NPC masih berjalan acak, tetapi tidak lagi naik ke perabot | Sesudah prototipe |
| 7 | Air hujan tidak mengalir di Minecraft | Drainase hanya bentuk | Batas gim |
| 8 | Belum ada sumber primer | Beberapa bentuk bisa berubah | Riset terpisah, tidak menghalangi |
| 9 | Belum masuk registri struktur; lahan asli belum disurvei | Belum bisa ditempatkan di ibu kota | Sesudah prototipe disetujui |

Bedrock ditunda sesuai keputusan pemilik.

## 12. Menghitung ulang

Dari folder ini: `python jingren_outputs.py --out .`, `python jingren_drawings.py --out drawings --png`, `python custom_blocks.py --out custom_blocks`, `python palace_blocks.py --out palace_blocks`, lalu `python test_jingren.py`. Mengubah rancangan cukup di `jingren_model.py`; semua gambar dan daftar mengikutinya.

1. 景仁宮, Wikipedia bahasa Mandarin, dibaca 24 Desember 2026: https://zh.wikipedia.org/wiki/景仁宫.
