# Laporan Alat Konstruksi Jingren Gong

Tanggal: 25 Desember 2026. Mod 0.6.0 untuk Minecraft 1.21.1, blueprint revisi 3. Status: **tampilan disetujui pemilik pada 25 Desember 2026; dibangun di dunia produksi pada tanggal yang sama**, lihat [laporan konstruksi](../../17_MAIN_WORLD/JINGREN-GONG-FIRST-CONSTRUCTION-REPORT.md).

Bangunan ini hanya pernah didirikan di dunia uji yang dibuat dan dihapus oleh pengujian. **Dunia utama tidak disentuh.** Koordinat (24009, −2359) tidak ada di kode mod.

> **Pembaruan:** laporan ini dibuat untuk mod 0.6.0. Sesudahnya, 0.7.0 menolak lahan yang tidak rata dan mengunci dunia produksi, dan 0.8.0 menambahkan izin khusus untuk satu bangunan di dunia produksi. Lihat [permintaan izin konstruksi](../../17_MAIN_WORLD/JINGREN-GONG-CONSTRUCTION-PERMISSION-REQUEST.md).

![Jingren Gong di dalam Minecraft](../../../../mod-java/QA/acceptance/construct/10_compound_southeast.jpg)

## 1. Ringkasan

| Pertanyaan | Jawaban |
|---|---|
| Apakah alat pemasangnya bekerja? | Ya. 40.197 blok berdiri sama persis dengan blueprint, dalam sekitar 5,1 detik |
| Apakah blok kustom tampil benar? | Ya. Kedelapan genteng dan 115 blok istana punya model dan tekstur; tidak ada tekstur ungu |
| Apakah semua perabot bisa dipakai? | Ya. 94 dari 95 jenis diklik pemain di dalam bangunan, dan semuanya menjawab. Yang satu lagi, huruf teratas papan nama aula, terlalu tinggi untuk dijangkau dari lantai |
| Apakah aman bila gim mati mendadak? | Ya. Proses dimatikan pada 62%, lalu dilanjutkan sampai selesai |
| Apakah rollback mengembalikan lahan? | Ya, sama persis, termasuk isi peti |
| Apakah PC ini kuat? | Ya. 140 FPS atau lebih dengan 25 NPC, tanpa shader |
| Apakah prototipe siap? | **Siap secara teknis.** Tampilan sudah disetujui; menunggu izin konstruksi dari pemilik |

## 2. Fitur alat pemasang

| Permintaan | Cara kerjanya |
|---|---|
| Membaca blueprint dan struktur | Berkas voxel dan 36 berkas NBT harus menggambarkan blok yang sama. Satu perbedaan saja membuatnya ditolak |
| Memvalidasi koordinat dan blok | Setiap blok dicocokkan dengan daftar gim; tinggi dan batas dunia diperiksa |
| Memeriksa benturan | Selain udara, tanaman, dan tanah alami, semua dianggap benturan. Tumpang tindih antarproyek juga ditolak |
| Preview | Bangunan tampil hanya di layar pemain; dunia tidak berubah |
| Pemasangan bertahap | 585 langkah; bisa dipilih per tahap, petak, atau bagian. Urutan tahap dijaga |
| Menyimpan progres | Dicatat ke disk setelah setiap langkah diperiksa ulang |
| Melanjutkan setelah berhenti | Isi dunia yang diperiksa lebih dulu, bukan catatannya |
| Backup dan rollback | Backup disimpan dan dibaca ulang **sebelum** blok pertama diubah |
| Mencegah pemasangan ganda | Proyek yang sama ditolak; langkah yang sudah berdiri tidak dipasang lagi |
| Melaporkan kegagalan | Pesan menyebut tempat dan sebabnya, dalam bahasa Indonesia atau Inggris |

**Tiga pengaman dunia:**
1. Alat terkunci sampai operator mengetik nama dunia itu sebagai dunia uji.
2. Pemasangan memerlukan kode dari preview. Bila lahan berubah setelah preview, kodenya tidak berlaku.
3. Blok atau isi peti milik pemain tidak pernah ditimpa tanpa persetujuan. Rollback paksa menyimpan keadaan terakhir lebih dulu.

### Cara memakai

| Langkah | Perintah |
|---|---|
| Izinkan dunia uji | `/empires construct testworld <nama dunia>` |
| Lihat preview | `/empires construct preview jingren_gong <x> 64 <z> [0, 90, 180, 270]` |
| Mulai semua | `/empires construct start <kode>` |
| Mulai sebagian | `/empires construct start <kode> phase 1` |
| Jeda, lanjut, status | `pause`, `resume`, `status`, `verify` |
| Batalkan | `/empires construct rollback <proyek>`, lalu ulangi dengan kodenya |
| NPC | `npc place`, `npc remove`, `npc walk <proyek> J1` |

Titik yang diketik adalah sudut barat laut lahan. Lahannya harus datar dengan rumput pada Y 64.

## 3. Genteng kuning

![Sudut atap aula utama](../../../../mod-java/QA/acceptance/construct/24_roof.jpg)

- Kedelapan blok ada di mod, di tab **Istana Qing**. Desain atap tidak diubah.
- Mod mengambil model, tekstur, dan struktur langsung dari folder blueprint, jadi tidak ada salinan kedua yang bisa berbeda.
- Putaran dan cermin diuji pada 192 keadaan, termasuk bentuk benturannya.
- Genteng memerlukan beliung, menjatuhkan dirinya sendiri, dan tidak bisa menjadi tempat muncul monster.

### Blok istana dan perabot yang bisa dipakai

| Cermin memantulkan ruangan, pemain, dan NPC | Ranjang besar |
|---|---|
| ![Cermin](../../../../mod-java/QA/acceptance/palace/91_mirror_with_a_guest.jpg) | ![Ranjang](../../../../mod-java/QA/acceptance/palace/94_great_bed.jpg) |
| **Duduk di ranjang** | **Tidur** |
| ![Duduk](../../../../mod-java/QA/acceptance/palace/95_sitting_on_the_bed_front.jpg) | ![Tidur](../../../../mod-java/QA/acceptance/palace/96_sleeping.jpg) |
| **Di singgasana, memakai jubah naga** | **Gerbang tertutup** |
| ![Singgasana](../../../../mod-java/QA/acceptance/palace/98_on_the_throne.jpg) | ![Gerbang](../../../../mod-java/QA/acceptance/palace/110_gate_closed.jpg) |

- **115 blok istana**, 95 di antaranya bisa dipakai. [Katalog](drawings/K-02-PALACE-BLOCKS.png) dan [daftar kegunaannya](JINGREN-GONG-BLUEPRINT.md#4-blok-kustom).
- **Ranjang** memakai aturan tidur Minecraft: malam terlewati dan titik lahir tersimpan. Pada siang hari, pemain duduk.
- **Cermin** menggambar ulang ruangan dari sisi cermin, sampai 30 blok ke depan dan 16 blok ke samping. Paling banyak dua cermin terdekat yang bekerja bersamaan.
- **Pintu dan gerbang** bergerak sekaligus satu pasang. NPC membukanya sendiri, lalu menutupnya lagi.
- **Bangunan tetap aman:** lampu padam, pintu tertutup, atau piring kosong tidak dianggap kerusakan. Barang di dalam lemari menghentikan rollback sampai pemain setuju.

## 4. Kesesuaian dengan blueprint

| Hal | Blueprint revisi 3 | Dibaca alat |
|---|---|---|
| Blok | 40.197 | 40.197 |
| Jenis bahan | 145 | 145, jumlahnya cocok satu per satu |
| Berkas struktur | 36 | 36 |
| Ruang | 17 | 17 |
| Bangunan beratap | 13 | 13 |
| Titik kegiatan, jalur, karakter NPC | 17, 10, 8 | 17, 10, 8 |

Alat melaporkan 40.183 blok "diubah": beberapa blok tanah lahan uji sudah sesuai blueprint, sehingga tidak perlu dipasang.

## 5. Hasil kompilasi

| Hal | Hasil |
|---|---|
| Build | Berhasil |
| Berkas | `empires-lost-world-0.6.0+1.21.1.jar`, 3,2 MB |
| SHA-256 | `ef50adab346433323aa92a17358195b8cab386a9ac21a687f86c1a1c5d82a809` |
| Diuji dengan | Fabric Loader 0.20.1, Fabric API 0.116.19, GeckoLib 4.9.3, Java 21 |

Jar ini belum dimasukkan ke folder `release/`, yang masih berisi 0.3.0. Membangun ulang dapat mengubah SHA-256.

## 6. Hasil pengujian

### Uji otomatis di server Minecraft: 34 dari 34 lulus
Sembilan uji NPC lama, 17 uji konstruksi, dan 8 uji perabot:

| Uji | Yang dibuktikan |
|---|---|
| Pembacaan blueprint | Semua angka di bagian 4 |
| Blueprint rusak | Delapan jenis kerusakan ditolak, dengan alasan yang tepat |
| Izin | Dunia tanpa izin, kode palsu, dan lahan yang berubah ditolak |
| Benturan | Peti, bata, dan papan nama menghentikan pemasangan; isi peti kembali setelah rollback |
| Empat arah | 0°, 90°, 180°, dan 270° sama persis dengan blueprint; tidak ada blok yang berubah sendiri |
| Batch | Atap tidak bisa dipasang sebelum dinding; tidak ada pemasangan ganda |
| Crash | Catatan terpotong dan blok yang hilang dikenali |
| Karya pemain | Blok dan barang pemain tidak ditimpa |
| Backup rusak | Proyek tidak dibuka, berkasnya dibiarkan |
| Proyek yang sudah di-rollback | Tetap tercatat begitu; lahannya bisa dipakai lagi |
| Genteng | Putaran, cermin, bentuk, dan alat tambang |
| Blok istana | Putaran, cermin, bentuk benturan, dan jatuhan ke-115 blok |
| Jalur NPC | Kesepuluh jalur dijalani sampai tujuan, dengan ke-14 pintu dan gerbang tertutup di awal |
| NPC dan perabot | Delapan NPC berkeliaran satu menit tanpa sekali pun berdiri di atas perabot |
| Perabot | Ke-95 jenis menjawab klik; ke-20 bagian bangunan tidak |
| Lemari | 11 jenis menyimpan barang, tetap berisi setelah disimpan, dan tidak menelan isinya saat dibongkar |
| Kursi dan ranjang | Satu orang per tempat; tidur, bangun, dan titik lahir bekerja di keempat jenis ranjang |
| Lampu, alat, makanan, tungku | Menyala dan padam; bahan berkurang dan hasilnya benar; hidangan terisi lagi |
| Pintu | Tertutup rapat, dibuka NPC, lalu ditutup lagi |
| Pemakaian sehari-hari | Lebih dari 900 lampu, jendela, dan pintu diubah; alat tetap mengenali bangunannya |

### Uji jar di klien Minecraft biasa
Dijalankan tanpa kelas pengembangan, di folder gim baru:

| Uji | Hasil |
|---|---|
| Model dan tekstur | 897 keadaan blok diperiksa, 0 masalah |
| Preview | Terlihat di klien; dunia server tidak berubah; hilang lagi saat disembunyikan |
| Pemasangan | Sama persis dengan blueprint |
| Dunia ditutup dan dibuka lagi | Tetap sama persis |
| Rollback | Lahan sama persis seperti sebelum dibangun |
| Pemain survival memakai perabot | 94 jenis diklik di dalam bangunan, semuanya menjawab |
| Tidur di ranjang besar | Malam terlewati, titik lahir di samping ranjang |
| Cahaya di layar | Sama dengan server di ke-145.360 sel, siang dan malam |
| **Proses dimatikan pada 62%** | Lihat di bawah |

**Crash sungguhan.** Catatan menyebut 367 langkah selesai, tetapi 42 di antaranya hilang karena Minecraft belum menyimpannya. Alat menemukan ke-42 langkah itu, memasangnya ulang, dan menyelesaikan bangunan sama persis dengan blueprint. Rollback sesudahnya juga tepat.

| Sesudah crash | Sesudah dilanjutkan |
|---|---|
| ![Sesudah crash](../../../../mod-java/QA/acceptance/crash2/80_after_crash.jpg) | ![Selesai](../../../../mod-java/QA/acceptance/crash2/81_completed_after_crash.jpg) |

**Kesalahan yang ditemukan dan diperbaiki selama pengujian:**
- Lampu tampak tidak menerangi ruangan bila pemasangan dimulai saat preview masih terlihat; preview kini hilang sendiri.
- NPC menganggap pintu tertutup sebagai tembok; sekarang mengenalinya sebagai pintu.
- Pintu tetap terbuka selama ada yang berdiri di dekatnya; sekarang hanya bila ada yang berdiri di ambangnya. Uji pintu lalu diulang 120 kali tanpa kegagalan.
- Lukisan yang diganti pemain terbaca sebagai kerusakan; sekarang tidak.
- Proyek yang sudah di-rollback terbaca "100% selesai" setelah gim dibuka lagi.
- NPC yang jauh dari pemain dilaporkan macet; sekarang ditolak dengan penjelasan.
- Gim tersendat 0,6 detik pada pemeriksaan akhir; sekarang dipecah menjadi langkah kecil.

## 7. Performa

Laptop ini: RAM 7,7 GB, grafis Intel terintegrasi. Jendela 1280 × 720, jarak pandang 8 chunk, tanpa shader dan tanpa batas FPS.

| Pandangan | Tanpa NPC | 8 NPC | 25 NPC |
|---|---|---|---|
| Seluruh kompleks dari udara | 232 | 202 | 184 |
| Halaman depan | 220 | 177 | 140 |
| Aula utama | 227 | 190 | 195 |

| Pekerjaan | Waktu | Jeda terpanjang |
|---|---|---|
| Memasang 40.197 blok | 5,1 detik | 0,2 detik |
| Rollback | 1,4 detik | 0,3 detik |
| Melanjutkan setelah crash | 5,1 detik | 1,9 detik |

- FPS rata-rata 156 selama pemasangan, dengan satu bingkai terlama 0,3 detik.
- **Cermin:** 207 FPS di depan cermin, 322 FPS pada pandangan yang sama tanpa cermin.
- Memori heap 420 MB sebelum dan 432 MB sesudah bangunan berdiri, dari batas 2 GB.
- Angka FPS diambil lima detik per pandangan dan berubah antarputaran, tergantung program lain yang berjalan. Jangan dibandingkan langsung dengan revisi sebelumnya.
- Seluruh Forbidden City jauh lebih besar; angka ini tidak bisa dipakai untuk memperkirakannya.

## 8. Yang terlihat di dalam gim

| Halaman depan | Ruang baca | Ruang makan |
|---|---|---|
| ![Halaman](../../../../mod-java/QA/acceptance/construct/21_front_court.jpg) | ![Ruang baca](../../../../mod-java/QA/acceptance/construct/32_study.jpg) | ![Ruang makan](../../../../mod-java/QA/acceptance/construct/40_dining.jpg) |

| Ranjang berkelambu | Ruang duduk | Dapur |
|---|---|---|
| ![Ranjang](../../../../mod-java/QA/acceptance/construct/34_canopy_bed.jpg) | ![Ruang duduk](../../../../mod-java/QA/acceptance/construct/36_sitting_room.jpg) | ![Dapur](../../../../mod-java/QA/acceptance/construct/53_character_kitchen.jpg) |

Keempat catatan tampilan dari revisi 1 sudah ditangani: papan nama kini besar dan terbaca, ruang terisi dan lebih terang, pohonnya berbunga, dan jendela berkisi dari kedua sisi. [Semua gambar](../../../../mod-java/QA/acceptance/construct/).

## 9. Kekurangan yang tersisa

| # | Kekurangan | Dampak |
|---|---|---|
| 1 | Cermin dan tempat duduk belum diuji dengan dua pemain sekaligus di jaringan | Aturan satu tempat satu orang baru diuji di server |
| 2 | NPC masih berjalan acak tanpa jadwal | NPC bisa meninggalkan ruangnya |
| 3 | NPC belum duduk atau tidur sendiri di perabot | Menunggu jadwal NPC |
| 4 | Preview hilang bila pemain menjauh lalu kembali | Ulangi perintah preview |
| 5 | Backup mencakup lahan bangunan, bukan seluruh dunia | Salin folder dunia sebelum konstruksi sungguhan |
| 6 | Alat tidak mengurug. Sejak mod 0.7.0 tanah yang tidak rata di Y 64 ditolak. Belum diuji membangun di lahan bergelombang, dekat air, atau bersama pemain lain | Lahan uji selalu datar |
| 7 | Listrik padam belum diuji; yang diuji adalah proses yang dimatikan | Risiko kecil tetap ada |
| 8 | Contoh tembok miring 1:26 dari rencana Stage 04 belum dibuat | Menunggu keputusan tembok istana |
| 9 | Drive C: tersisa sekitar 1 GB | Perlu dikosongkan sebelum bangunan berikutnya |

Status sejarah tidak berubah. Tinggi, fungsi ruang, perabot, dan ornamen tetap **asumsi desain yang belum terverifikasi**, dicatat di [`EVIDENCE.csv`](EVIDENCE.csv).

## 10. Status kesiapan prototipe

| Syarat | Status |
|---|---|
| Alat pemasang, backup, dan rollback | Lulus |
| Genteng dan blok istana di klien Minecraft | Lulus |
| Bangunan sama dengan blueprint | Lulus |
| Jalur NPC | Lulus |
| Performa di PC ini | Lulus |
| Penilaian tampilan oleh pemilik | Disetujui, 25 Desember 2026 |
| [Survei lokasi](SITE_SURVEY/JINGREN-GONG-SITE-FEASIBILITY-REPORT.md) | Cocok dengan rancangan. Lahan rata di [dunia produksi](../../17_MAIN_WORLD/PRODUCTION-WORLD-STATUS.md); koordinat **belum kanonis** |
| [Gladi bersih lengkap](REHEARSAL/JINGREN-GONG-FULL-REHEARSAL-REPORT.md) di salinan dunia produksi, mod 0.7.0 | Lulus |
| Koordinat, [ADR-018](../../../../docs/decisions/ADR-018-JINGREN-GONG-PLACEMENT.md) | Ditetapkan pemilik |
| Izin konstruksi | Diberikan dan terpakai |

Belum ada pembangunan di dunia utama sampai pemilik memberi izin.
