# Laporan Gladi Bersih Lengkap Jingren Gong

Tanggal: 25 Desember 2026. Mod 0.7.0, Minecraft Java 1.21.1, blueprint revisi 3. Dijalankan pada **salinan** dunia produksi EMPIRES OF THE LOST WORLD.

**Hasil: lulus.** Dunia produksi tidak disentuh dan **belum ada izin konstruksi**. Titik (24009, −2359) tetap kandidat, belum kanonis.

> **Pembaruan, 25 Desember 2026, setelah gladi bersih:** pemilik menetapkan titik ini lewat [ADR-018](../../../../../docs/decisions/ADR-018-JINGREN-GONG-PLACEMENT.md), dan mod 0.8.0 menambahkan izin khusus untuk dunia produksi. Pemilik lalu memberi izin, dan bangunannya sudah berdiri: [laporan konstruksi](../../../17_MAIN_WORLD/JINGREN-GONG-FIRST-CONSTRUCTION-REPORT.md). Laporan di bawah tetap menggambarkan keadaan saat gladi bersih.

![Jingren Gong di salinan dunia produksi](../../../../../mod-java/QA/acceptance/rehearsal/construct/10_compound_southeast.jpg)

## 1. Kriteria kelulusan

| Kriteria | Hasil | Bukti |
|---|---|---|
| Dunia produksi tidak berubah | Lulus | Sidik jari ke-14 berkas sama, sebelum dan sesudah setiap tahap |
| Backup tidak berubah | Lulus | Hash backup lokal dan backup awan sama |
| Tidak ada blok yang salah | Lulus | 222.868 sel dibaca ulang; bangunan sama persis dengan blueprint |
| Tidak ada struktur yang bertabrakan | Lulus | 0 benturan di lahan |
| Blok kustom tampil benar | Lulus | 897 keadaan blok tanpa masalah, dan ke-123 jenis dilihat satu per satu |
| Rollback mengembalikan kondisi awal | Lulus | 4 dari 4 salinan yang diubah kembali sama, blok demi blok |
| Seluruh tes lulus | Lulus | 37 uji server dan 399 uji Python |

## 2. Sepuluh uji wajib

| # | Uji | Hasil |
|---|---|---|
| 1 | Salinan dan hash | Lima salinan baru, masing-masing sama persis dengan dunia produksi sebelum dipakai |
| 2 | Survei lokasi | 7.505 kolom rata di Y 64, 0 benturan |
| 3 | Penolakan lahan | 10 dari 10 lahan salah ditolak; tanah rata diterima |
| 4 | Pemasangan lengkap | 40.197 blok dalam 4,4 detik, sama persis dengan blueprint |
| 5 | Genteng kuning | Kedelapan jenis, 4.962 blok, semuanya tepat |
| 6 | Progres dan pemulihan | Dijeda pada 27%, lalu proses dimatikan pada 62%; keduanya dilanjutkan sampai selesai |
| 7 | Rollback penuh | Sama dengan kondisi awal di setiap salinan |
| 8 | Pemeriksaan visual | 100 gambar dari dalam gim, dilihat langsung |
| 9 | Perabot dan NPC | 94 dari 95 jenis perabot diklik dan menjawab; 8 NPC menyapa; 10 jalur dijalani |
| 10 | Performa dan kesalahan | Bagian 8 dan 9 |

## 3. Isolasi

| Pengaman | Cara kerjanya |
|---|---|
| Salinan baru untuk setiap tahap | Hash salinan dicocokkan dengan dunia produksi sebelum dibuka |
| **Dunia produksi terkunci di mod** | Alat menolak dunia bernama EMPIRES OF THE LOST WORLD, juga bila dinyatakan sebagai dunia uji. Ini dicoba pada salinan yang namanya belum diganti: **ditolak** |
| Salinan diganti namanya | Tanpa itu, alat tidak mau membangun |
| Koordinat tidak disimpan | Titik kandidat diberikan saat perintah dijalankan; tidak ada di kode mod |

## 4. Penolakan lahan yang tidak sesuai Y 64

Sebelumnya alat belum menolak tanah yang terlalu rendah. Sekarang setiap kolom diperiksa, sampai 2 blok di luar bangunan.

| Lahan | Alasan alat | Ditolak, tanah tidak tersentuh |
|---|---|---|
| Satu blok hilang | 1 kolom terlalu rendah atau berair | Ya |
| Lubang 20 × 20, dalam 4 | 400 kolom terlalu rendah atau berair | Ya |
| Gundukan 20 × 20, tinggi 3 | 400 kolom terlalu tinggi | Ya |
| Kolam 24 × 16 | 384 kolom terlalu rendah atau berair | Ya |
| Gua di bawah aula | 208 kolom berongga | Ya |
| Separuh lahan lebih tinggi 1 blok | 3.705 kolom terlalu tinggi | Ya |
| Parit tepat di luar gerbang | 19 kolom terlalu rendah atau berair | Ya |
| Rumah berdiri di lahan | 379 benturan | Ya |
| Tanah rata, halaman diminta di Y 63 | Halaman harus di Y 64 | Ya |
| Tanah rata, halaman diminta di Y 65 | Halaman harus di Y 64 | Ya |

| Lubang, ditolak | Kolam, ditolak |
|---|---|
| ![Lubang](../../../../../mod-java/QA/acceptance/rehearsal/terrain/30_refused_a_pit.jpg) | ![Kolam](../../../../../mod-java/QA/acceptance/rehearsal/terrain/30_refused_a_pond.jpg) |

Persetujuan "ganti yang ada" juga tidak bisa melewati penolakan ini. Alat hanya menolak; ia tidak meratakan tanah.

## 5. Hasil visual

| Gerbang | Aula utama | Singgasana |
|---|---|---|
| ![Gerbang](../../../../../mod-java/QA/acceptance/rehearsal/construct/20_gate.jpg) | ![Aula utama](../../../../../mod-java/QA/acceptance/rehearsal/construct/22_main_hall_front.jpg) | ![Singgasana](../../../../../mod-java/QA/acceptance/rehearsal/construct/30_throne.jpg) |
| **Atap** | **Kamar tidur** | **Malam hari** |
| ![Atap](../../../../../mod-java/QA/acceptance/rehearsal/construct/24_roof.jpg) | ![Kamar tidur](../../../../../mod-java/QA/acceptance/rehearsal/construct/34_bedroom.jpg) | ![Malam](../../../../../mod-java/QA/acceptance/rehearsal/construct/61_night_court.jpg) |

Yang diperiksa dengan mata: tampak luar dari tiga arah dan dari atas, atap dari dekat, ke-17 ruang, halaman, malam hari, pintu tertutup, dan lahan setelah rollback. Tidak ditemukan tekstur ungu, blok melayang, atau lubang di atap.

### Genteng kuning

| Blok | Di blueprint dan di layar |
|---|---|
| Genteng penuh | 1.355 |
| Tangga genteng | 1.930 |
| Pelat genteng | 362 |
| Tepi atap | 548 |
| Bubungan utama | 457 |
| Ujung bubungan | 30 |
| Bubungan lereng | 260 |
| Bubungan sudut | 20 |

Ke-192 keadaan genteng punya model dan tekstur. Semua blok kustom juga dijajarkan dan difoto satu per satu:

| Genteng dan pintu | Balok dan dinding | Perabot |
|---|---|---|
| ![Genteng](../../../../../mod-java/QA/acceptance/rehearsal/construct/14_blocks_1.jpg) | ![Balok](../../../../../mod-java/QA/acceptance/rehearsal/construct/14_blocks_2.jpg) | ![Perabot](../../../../../mod-java/QA/acceptance/rehearsal/construct/14_blocks_5.jpg) |

## 6. Progres, pemulihan, dan rollback

| Langkah | Hasil |
|---|---|
| Dijeda, dunia ditutup, lalu dibuka lagi | 159 langkah pada 27% tetap tercatat |
| **Proses Minecraft dimatikan paksa** | Pada 62%, tanpa penyimpanan |
| Dibuka lagi | Alat mengenali pemasangan yang terputus; 364 dari 585 langkah tercatat |
| Dilanjutkan | 39 langkah yang hilang dipasang ulang; hasilnya sama persis dengan blueprint |
| Rollback | Lahan sama dengan sebelum crash |

**Pembandingan dengan kondisi awal.** Setelah rollback, berkas dunia dibaca tanpa Minecraft dan tanpa mod, lalu setiap blok dibandingkan dengan dunia produksi:

| Tahap | Chunk dibandingkan | Blok berbeda | Sisa isi peti, makhluk, cahaya lampu |
|---|---|---|---|
| Survei | 1.339 | 0 | 0 |
| Penolakan lahan | 920 | 0 | 0 |
| Pemasangan dan rollback | 1.289 | 0 | 0 |
| Perabot dan NPC, lalu rollback | 1.273 | 0 | 0 |
| Proses dihentikan, lanjut, rollback | 915 | 0 | 0 |

Yang tersisa di salinan hanya folder catatan dan backup milik alat, serta waktu permainan. Pembanding yang sama dicoba pada dunia uji yang berisi bangunan, dan ia langsung melaporkannya berbeda.

## 7. Perabot dan NPC

| Pemeriksaan | Hasil |
|---|---|
| Perabot diklik oleh pemain survival | 94 dari 95 jenis menjawab. Huruf teratas papan nama aula terlalu tinggi untuk dijangkau |
| Ranjang besar | Duduk, tidur sampai pagi, dan titik lahir tersimpan |
| Cermin | Memantulkan pemain dan NPC |
| Lampu di layar dan di server | Sama di 145.360 sel |
| Kedelapan NPC disapa | Semuanya memperkenalkan diri |
| Kesepuluh jalur, dengan pintu tertutup | Semuanya sampai, paling lama 44 detik |
| Pintu sesudah NPC lewat | 0 bagian tertinggal terbuka |
| Bangunan setelah dipakai | Tetap sama dengan blueprint; rollback tetap bersih |

| NPC menyapa | NPC di halaman | Cermin |
|---|---|---|
| ![Menyapa](../../../../../mod-java/QA/acceptance/rehearsal/palace/116_greeting.jpg) | ![Berjalan](../../../../../mod-java/QA/acceptance/rehearsal/palace/118_characters_on_their_way_3.jpg) | ![Cermin](../../../../../mod-java/QA/acceptance/rehearsal/palace/91_mirror_with_a_guest.jpg) |

## 8. Performa

Laptop ini: RAM 7,7 GB, grafis Intel terintegrasi. Jendela 1280 × 720, jarak pandang 10 chunk, tanpa shader.

| Pekerjaan | Waktu | Jeda terpanjang |
|---|---|---|
| Memasang 40.197 blok | 4,4 detik | 0,2 detik |
| Rollback | 1,0 detik | 0,2 detik |
| Melanjutkan setelah crash | 2,8 detik | 0,3 detik |

| FPS | Tanpa NPC | 8 NPC | 25 NPC |
|---|---|---|---|
| Dari udara | 220 | 248 | 245 |
| Halaman depan | 215 | 208 | 192 |
| Aula utama | 237 | 210 | 200 |

| Memori | Lahan kosong | Dengan bangunan |
|---|---|---|
| Heap Java, dari batas 2.048 MB | 442 MB | 475 MB |
| RAM bebas di PC | 1.077 MB | 1.200 MB |

RAM yang bebas selama uji hanya sekitar 1 GB, dan sebagian tahap berjalan lebih lambat karenanya. Sebelum konstruksi sungguhan, program lain sebaiknya ditutup.

## 9. Kesalahan

**Dalam putaran akhir:** 0 pesan kesalahan, 0 laporan crash. Peringatan rutin dari Minecraft dan GeckoLib muncul di setiap awal permainan, tanpa pengaruh yang terlihat. Server melaporkan tertinggal sebanyak 1 kali, pada tahap survei.

**Ditemukan dan diperbaiki selama gladi bersih:**

| Temuan | Jenis | Perbaikan |
|---|---|---|
| Alat mau membangun di tanah yang lebih rendah dari Y 64 | Cacat mod | Lahan tidak rata sekarang ditolak |
| Dunia produksi bisa dibuka kuncinya dengan mengetik namanya | Celah pengaman | Dikunci berdasarkan nama |
| Pintu yang dibuka NPC bisa tertinggal terbuka; 75 bagian pada putaran pertama | Cacat mod | Pintu menutup sendiri setelah 3 detik, bila tidak ada yang berdiri di ambangnya |
| Penguji salah memilih tempat berdiri di depan NPC, dua kali | Kesalahan penguji | Diperbaiki; aturan lulusnya tidak dilonggarkan |

Setelah semua perbaikan, kelima tahap diulang dari awal dengan satu jar yang sama. Hanya putaran itu yang dilaporkan di sini.

| Jar yang diuji | `empires-lost-world-0.7.0+1.21.1.jar` |
|---|---|
| SHA-256 | `dc00c2dd1dce805cdc49de797361f45d0775b4c2573748d67b6e19a5f3245bf1` |

## 10. Batas gladi bersih ini

- Satu pemain, tanpa jaringan dan tanpa shader.
- "Dihentikan" berarti proses dimatikan. Listrik padam sungguhan tidak dicoba.
- Tidak ada benturan di dunia, tetapi **rencana** Gerbang Chengqian masih memakai 12 kotak lorong utara. Itu diselesaikan saat gerbang tersebut digambar.
- Kesesuaian sejarah tidak diuji. Tinggi, perabot, dan ornamen tetap asumsi desain.

## 11. Sebelum konstruksi sungguhan

| # | Syarat | Status |
|---|---|---|
| 1 | Penolakan lahan yang tidak rata | **Selesai** |
| 2 | Gladi bersih di salinan | **Selesai** |
| 3 | Koordinat Jingren Gong ditetapkan | Menunggu pemilik |
| 4 | Izin konstruksi | Menunggu pemilik |
| 5 | Mode izin khusus di alat untuk dunia produksi. Sekarang alat selalu menolaknya | Dibuat setelah izin diberikan |
| 6 | Backup baru tepat sebelum pemasangan | Sesaat sebelum konstruksi |

**Belum ada konstruksi di dunia produksi, dan tidak akan dimulai tanpa izin tertulis dari pemilik.**
