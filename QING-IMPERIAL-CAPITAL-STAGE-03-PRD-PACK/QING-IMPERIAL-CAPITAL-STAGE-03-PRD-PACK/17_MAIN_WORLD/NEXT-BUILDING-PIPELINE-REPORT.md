# Alat Konstruksi untuk Bangunan Kedua dan Seterusnya

Tanggal: 25 Desember 2026. Mod 0.9.0.

**Hasil: lulus.** Alat sekarang bisa membangun di dunia yang sudah berisi bangunan, tanpa mengubah yang lama. Ini diuji dengan bangunan kedua **simulasi** di salinan dunia produksi. Dunia produksi hanya dibaca, dan tidak ada izin konstruksi baru.

![Jingren Gong dan bangunan simulasi di salinan dunia](../../../mod-java/QA/acceptance/second_building/built/production/10_both_from_the_south.jpg)

*Kiri: Jingren Gong. Kanan: bangunan simulasi, memakai blueprint yang sama sebagai pengganti. Letaknya bukan bagian dari rancangan dan tidak tercatat di manifest.*

## 1. Yang berubah

| Sebelumnya | Sekarang |
|---|---|
| Dunia asal dianggap datar dan kosong | Setiap blok dibandingkan dengan dunia sebelum pengujian, apa pun isinya |
| Benturan diperiksa dengan kotak kasar | Diperiksa per kolom yang benar-benar dipakai. Baris yang disediakan untuk tembok tetangga boleh dipakai tetangga |
| Izin bisa tertinggal bila alat mati | Izin hanya berlaku untuk satu kali permainan berjalan, dan diambil dari dunia saat pekerjaan dimulai |
| Hasil rollback ikut kata permainan | Hasil rollback ditentukan oleh perbandingan blok |

## 2. Pemeriksaan lokasi

Alatnya [`site_check.py`](../../../mod-java/tools/site_check.py). Satu temuan saja sudah menghentikan pembangunan. Bangunan lama tidak pernah dipindahkan.

| Diperiksa | Aturan |
|---|---|
| Koordinat | Titik, area, dan blueprint cocok; di dalam tembok Forbidden City |
| Elevasi | Halaman Y 64 di tanah rata |
| Footprint | Tidak ada blok, isi, atau makhluk di lahan, tercatat maupun tidak |
| Benturan | Tidak menimpa bangunan yang berdiri atau yang direncanakan |
| Jarak | Lorong minimal 5 blok. Lebih sempit hanya dengan keputusan pemilik |
| Akses | Jalan selebar 3 blok harus tetap sampai ke setiap gerbang, lama dan baru |

Angka 5 berasal dari laporan kesiapan proyek, dan angka 3 adalah angka kerja alat ini. Keduanya bukan fakta sejarah.

## 3. Hasil gladi

| Uji di salinan yang berisi Jingren Gong | Hasil | Jingren Gong |
|---|---|---|
| Pemasangan lengkap | 40.200 sel benar, 0 salah | 40.197 blok, utuh |
| Rollback bangunan baru, tanpa izin | 0 blok berbeda | Utuh |
| Proses dimatikan pada 50% | Berhenti, lalu lahan baru dipulihkan; 0 blok berbeda | Utuh |
| Dibuka lagi, izin lama sengaja ditinggalkan | Izin disingkirkan; 5 dari 5 cara melanjutkan ditolak | Utuh |
| Satu blok atap Jingren Gong sengaja diganti | Ketahuan. Alat berhenti dan tidak menyentuh apa pun lagi | 1 blok salah, dilaporkan |
| Pulih dari backup | Sama persis dengan dunia semula | Utuh |

| Penolakan | Hasil |
|---|---|
| Lokasi atau gambar yang salah | 9 dari 9 ditolak |
| Izin yang salah, di dalam permainan | 11 dari 11 ditolak |
| Menimpa Jingren Gong dengan izin yang cocok untuk titik itu | 2 dari 2 ditolak |

| Lorong di antara keduanya | Setelah rollback |
|---|---|
| ![Lorong](../../../mod-java/QA/acceptance/second_building/built/production/12_lane_between_them.jpg) | ![Setelah rollback](../../../mod-java/QA/acceptance/second_building/rollback/rollback/70_after_rollback.jpg) |

## 4. Perbaikan keamanan

**Penguncian setelah crash.** Dunia produksi terkunci setelah permainan, alat, atau komputer mati, karena:
1. Mod mengambil berkas izin dari dunia begitu pekerjaan dimulai.
2. Izin hanya cocok dengan permainan yang dijalankan alat. Permainan yang dibuka sesudahnya tidak bisa memakainya.
3. Pekerjaan yang terputus tidak bisa dilanjutkan, bahkan dengan izin baru. Yang tersedia hanya rollback.

**Laporan rollback.** Alat membandingkan setiap blok dengan dunia sebelumnya, lalu memutuskan. Kata permainan dicatat di sebelahnya, termasuk bila keduanya berbeda. Mod juga membaca ulang setiap sel sebelum menyebut rollback selesai.

### Ditemukan dari gambar, bukan dari angka

Semua hitungan blok sudah benar, tetapi gambar gladi memperlihatkan dua cacat tampilan. Keduanya hanya di layar; berkas dunianya benar.

| Temuan | Perbaikan |
|---|---|
| Pratinjau lama tertinggal di layar saat pratinjau baru dibuat, sehingga bangunan tampak dobel | Hanya satu pratinjau pada satu waktu |
| Bercak hitam di tanah bila rollback dimulai saat layar masih memuat dunia | Cahaya terbaru dikirim ulang ke pemain. Gladi sekarang mengukurnya: 0 sel hitam |

Cahaya yang tersimpan di dunia produksi juga diperiksa, dan tidak ada kolom gelap.

### Ditemukan oleh pembanding baru

Satu NPC yang berjalan jauh dari bangunannya tertinggal di salinan setelah rollback, karena alat hanya mencari sampai 16 blok. Sekarang semua NPC milik bangunan itu dicari di seluruh dunia yang termuat, dan yang termuat belakangan ikut dihapus. Dunia produksi belum berisi NPC, jadi tidak terpengaruh.

## 5. Urutan untuk setiap bangunan berikutnya

1. Blueprint disetujui pemilik.
2. Letaknya ditetapkan pemilik dan dicatat di [manifest](../08_DATA/FORBIDDEN_CITY_PLACEMENT_MANIFEST.json), beserta gerbangnya.
3. `python tools/site_check.py <bangunan>`
4. `python tools/production_build.py rehearse <bangunan>`
5. Pemilik memberi izin untuk satu kali.
6. `python tools/production_build.py build`, lalu bangunan dicatat di [`WORLD-STATUS.json`](WORLD-STATUS.json) dan backup baru dibuat.

Bangunan yang belum tercatat menghentikan pembangunan berikutnya, sehingga catatan dan dunia tidak bisa berbeda diam-diam.

## 6. Batas

- Bangunan simulasi memakai blueprint Jingren Gong. Belum ada blueprint kedua yang siap bangun.
- Alat hanya membangun sejajar grid. Bangunan yang diputar ditolak.
- Tanah harus datar di Y 64. Bukit, moat, dan sungai belum didukung.
- Bangunan lama tidak bisa di-rollback bila ada bangunan lain yang berdiri sesudahnya. Alat menolaknya.
- Jalan istana belum digambar, jadi "akses" berarti jalur bebas ke gerbang, bukan jalan yang sudah jadi.
- Memakai mod 0.9.0 di dunia produksi memerlukan izin baru yang menyebut mod itu.
