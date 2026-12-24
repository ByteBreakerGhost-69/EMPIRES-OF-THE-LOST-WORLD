# Laporan Alat Konstruksi Jingren Gong

Tanggal: 24 Desember 2026. Mod 0.5.0 untuk Minecraft 1.21.1, blueprint revisi 2. Status: **siap ditinjau pemilik**.

Bangunan ini hanya pernah didirikan di dunia uji yang dibuat dan dihapus oleh pengujian. **Dunia utama tidak disentuh.** Koordinat calon (24009, −2359) tidak ada di kode mod.

![Jingren Gong di dalam Minecraft](../../../../mod-java/QA/acceptance/construct/10_compound_southeast.jpg)

## 1. Ringkasan

| Pertanyaan | Jawaban |
|---|---|
| Apakah alat pemasangnya bekerja? | Ya. 40.006 blok berdiri sama persis dengan blueprint, dalam sekitar 3,9 detik |
| Apakah blok kustom tampil benar? | Ya. Kedelapan genteng dan 107 blok istana punya model dan tekstur; tidak ada tekstur ungu |
| Apakah aman bila gim mati mendadak? | Ya. Proses dimatikan pada 62%, lalu dilanjutkan sampai selesai |
| Apakah rollback mengembalikan lahan? | Ya, sama persis, termasuk isi peti |
| Apakah PC ini kuat? | Ya. 287 FPS atau lebih dengan 25 NPC, tanpa shader |
| Apakah prototipe siap? | **Siap secara teknis.** Menunggu penilaian tampilan dan izin konstruksi dari pemilik |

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

### Blok istana

![Aula utama dengan NPC](../../../../mod-java/QA/acceptance/construct/52_characters_hall.jpg)

Atas permintaan pemilik, mod 0.5.0 menambah 107 blok yang tidak ada di Minecraft tetapi mengikuti gayanya. [Katalognya di sini](drawings/K-02-PALACE-BLOCKS.png), dan semuanya ada di tab Istana Qing. Perabotnya hiasan: peti dan lemari belum bisa menyimpan barang, dan kursi belum bisa diduduki.

## 4. Kesesuaian dengan blueprint

| Hal | Blueprint revisi 2 | Dibaca alat |
|---|---|---|
| Blok | 40.006 | 40.006 |
| Jenis bahan | 137 | 137, jumlahnya cocok satu per satu |
| Berkas struktur | 36 | 36 |
| Ruang | 17 | 17 |
| Bangunan beratap | 13 | 13 |
| Titik kegiatan, jalur, karakter NPC | 17, 10, 8 | 17, 10, 8 |

Alat melaporkan 39.992 blok "diubah": beberapa blok tanah lahan uji sudah sesuai blueprint, sehingga tidak perlu dipasang.

## 5. Hasil kompilasi

| Hal | Hasil |
|---|---|
| Build | Berhasil |
| Berkas | `empires-lost-world-0.5.0+1.21.1.jar`, 3,3 MB |
| SHA-256 | `712458b004d2187c7aa97c5e0c94fea1b0d18e85064331cb8091a8f57cbfad7b` |
| Diuji dengan | Fabric Loader 0.20.1, Fabric API 0.116.19, GeckoLib 4.9.3, Java 21 |

Jar ini belum dimasukkan ke folder `release/`, yang masih berisi 0.3.0. Membangun ulang dapat mengubah SHA-256.

## 6. Hasil pengujian

### Uji otomatis di server Minecraft: 25 dari 25 lulus
Sembilan uji NPC lama dan 16 uji konstruksi:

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
| Blok istana | Putaran, cermin, bentuk benturan, dan jatuhan ke-107 blok |
| Jalur NPC | Kesepuluh jalur benar-benar dijalani sampai tujuan |
| NPC dan perabot | Delapan NPC berkeliaran satu menit tanpa sekali pun berdiri di atas perabot |

### Uji jar di klien Minecraft biasa
Dijalankan tanpa kelas pengembangan, di folder gim baru:

| Uji | Hasil |
|---|---|
| Model dan tekstur | 665 keadaan blok diperiksa, 0 masalah |
| Preview | Terlihat di klien; dunia server tidak berubah; hilang lagi saat disembunyikan |
| Pemasangan | Sama persis dengan blueprint |
| Dunia ditutup dan dibuka lagi | Tetap sama persis |
| Rollback | Lahan sama persis seperti sebelum dibangun |
| **Proses dimatikan pada 62%** | Lihat di bawah |

**Crash sungguhan.** Catatan menyebut 365 langkah selesai, tetapi 40 di antaranya hilang karena Minecraft belum menyimpannya. Alat menemukan ke-40 langkah itu, memasangnya ulang, dan menyelesaikan bangunan sama persis dengan blueprint. Rollback sesudahnya juga tepat.

| Sesudah crash | Sesudah dilanjutkan |
|---|---|
| ![Sesudah crash](../../../../mod-java/QA/acceptance/crash2/80_after_crash.jpg) | ![Selesai](../../../../mod-java/QA/acceptance/crash2/81_completed_after_crash.jpg) |

**Kesalahan yang ditemukan dan diperbaiki selama pengujian:**
- Proyek yang sudah di-rollback terbaca "100% selesai" setelah gim dibuka lagi.
- NPC yang jauh dari pemain dilaporkan macet; sekarang ditolak dengan penjelasan.
- Gim tersendat 0,6 detik pada pemeriksaan akhir; sekarang dipecah menjadi langkah kecil.

## 7. Performa

Laptop ini: RAM 7,7 GB, grafis Intel terintegrasi. Jendela 1280 × 720, jarak pandang 8 chunk, tanpa shader dan tanpa batas FPS.

| Pandangan | Tanpa NPC | 8 NPC | 25 NPC |
|---|---|---|---|
| Seluruh kompleks dari udara | 398 | 373 | 345 |
| Halaman depan | 354 | 238 | 287 |
| Aula utama | 370 | 322 | 296 |

| Pekerjaan | Waktu | Jeda terpanjang |
|---|---|---|
| Memasang 40.006 blok | 3,9 detik | 0,1 detik |
| Rollback | 0,9 detik | 0,1 detik |
| Melanjutkan setelah crash | 2,6 detik | 0,5 detik |

- FPS tetap rata-rata 221 selama pemasangan, dengan satu bingkai terlama 0,2 detik.
- Perabot baru tidak menambah pemakaian memori yang terukur: heap 418 MB sebelum dan 437 MB sesudah, dari batas 2 GB.
- Angka FPS diambil lima detik per pandangan dan berubah antarputaran, tergantung program lain yang berjalan. Jangan dibandingkan langsung dengan revisi 1.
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
| 1 | **Perabot hanya hiasan.** Peti dan lemari belum menyimpan barang, kursi dan ranjang belum bisa dipakai | Perlu fungsi tersendiri |
| 2 | NPC masih berjalan acak tanpa jadwal | NPC bisa meninggalkan ruangnya |
| 3 | Pintu selalu terbuka | Menunggu NPC bisa membuka pintu |
| 4 | Preview hilang bila pemain menjauh lalu kembali | Ulangi perintah preview |
| 5 | Backup mencakup lahan bangunan, bukan seluruh dunia | Salin folder dunia sebelum konstruksi sungguhan |
| 6 | Belum diuji di lahan bergelombang, dekat air, atau bersama pemain lain | Lahan uji selalu datar |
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
| Penilaian tampilan oleh pemilik | **Menunggu** |
| Izin konstruksi | **Menunggu** |

Belum ada pembangunan di dunia utama sampai pemilik memberi izin.
