# Laporan Kandidat Dunia Utama

Tanggal: 25 Desember 2026. Status: **KANDIDAT**. Dunia ini belum menjadi dunia produksi dan belum ada yang dibangun di dalamnya.

> **Pembaruan, 25 Desember 2026:** pemilik menetapkan dunia ini sebagai **dunia produksi utama**. Status yang berlaku ada di [status dunia produksi](PRODUCTION-WORLD-STATUS.md). Laporan ini adalah keadaan sebelum penetapan.

## 1. Ringkasan

| Pertanyaan | Jawaban |
|---|---|
| Apakah dunianya sudah ada? | **Ya**, "EMPIRES OF THE LOST WORLD", Java 1.21.1, terpisah dari semua dunia uji |
| Apakah tanahnya di Y 64? | **Ya.** Seluruh area Forbidden City sampai tepi luar moat rata di Y 64 |
| Apakah lahan Jingren Gong siap? | **Ya.** Tanpa air, gua, struktur, atau benturan; tidak perlu diurug atau dipotong |
| Apakah bisa dibuka dengan mod proyek? | **Ya**, di klien Minecraft biasa dengan jar 0.6.0 |
| Apakah ada backup? | **Ya**, dan sudah dibuktikan bisa dipulihkan sama persis |
| Apakah survei mengubah dunia? | **Tidak.** Survei berjalan di salinan; dunia asli tidak berubah satu byte pun |

![Jingren Gong sebagai preview di dunia kandidat](../../../mod-java/QA/acceptance/mainworld/survey/03_from_the_northwest.jpg)

Bangunan pada gambar hanya preview di layar. Garis dan kotak berwarna adalah penanda rencana, juga hanya di layar.

## 2. Konfigurasi dunia

| Hal | Nilai |
|---|---|
| **Seed** | **1790** |
| Alasan seed | Tahun latar proyek. Medan rata tidak bergantung pada seed; angka ini dicatat agar medan nanti bisa diulang persis |
| Jenis dunia | Lapisan khusus, **bukan preset Superflat standar** |
| Bioma | Dataran (`plains`) |
| Struktur, danau alami, dan pohon | Tidak ada |
| Titik lahir | (0, 65, 0), sesuai titik acuan kanonis |
| Mode | Kreatif, damai, perintah diizinkan |
| Aturan yang diubah | Tanpa makhluk, pedagang keliling, patroli, dan raid. Aturan lain bawaan |

Preset Superflat standar menaruh permukaan di sekitar Y −61, jadi tidak dipakai. Lapisan dunia ini:

| Lapisan | Y |
|---|---|
| Rumput | 64 |
| Tanah | 55 sampai 63 |
| Batu | 0 sampai 54 |
| Deepslate | −63 sampai −1 |
| Bedrock | −64 |

- **Envelope Java 10.000 × 30.000 blok** tidak diubah: X 19000 sampai 29000, Z −15000 sampai 15000. Batas dunia bawaan jauh di luarnya.
- Hanya sekitar titik lahir yang sudah dibuat di disk. Area lain dibuat saat dikunjungi, sehingga dunianya hanya 5 MB.
- Konfigurasi: [`WORLD-CONFIG.json`](WORLD-CONFIG.json). Yang terbaca kembali dari dunia tersimpan: [`WORLD-RECORD.json`](WORLD-RECORD.json).

## 3. Letak dan backup

Dunia disimpan **di luar repositori**, di folder `MAIN_WORLD_CANDIDATE` di sebelahnya, jadi tidak ikut terunggah ke GitHub.

| Folder | Isi |
|---|---|
| `saves/EMPIRES_OF_THE_LOST_WORLD` | Dunianya |
| `backups/` | `EMPIRES_OF_THE_LOST_WORLD-0001-pristine.zip` dan sidik jarinya |

- Backup dipulihkan ke folder lain sebagai uji. Sidik jarinya sama dengan dunia asli.
- **Salinan kedua** ada di penyimpanan awan pribadi pemilik dan sudah diuji dengan mengunduhnya kembali. Rincian: [laporan kesiapan](MAIN-WORLD-READINESS-REPORT.md).
- Alat pembuatnya menolak berjalan bila dunianya sudah ada, sehingga tidak bisa menimpanya.

## 4. Survei Forbidden City

Area: X 23145 sampai 24611, Z −2868 sampai −1066, yaitu istana beserta moat.

| Pemeriksaan | Hasil |
|---|---|
| Chunk yang diperiksa | 10.602, setiap bloknya dihitung |
| Permukaan terendah dan tertinggi | Y 64 dan Y 64 |
| Chunk yang menyimpang dari lapisan | 0 |
| Air dan lava | 0 |
| Struktur, makhluk | 0 |

| Pusat istana | Gerbang selatan dan moat |
|---|---|
| ![Pusat](../../../mod-java/QA/acceptance/mainworld/survey/20_palace_centre.jpg) | ![Selatan](../../../mod-java/QA/acceptance/mainworld/survey/21_south_gate_and_moat.jpg) |
| **Sudut barat laut** | **Tempat Jingshan** |
| ![Barat laut](../../../mod-java/QA/acceptance/mainworld/survey/22_northwest_corner.jpg) | ![Jingshan](../../../mod-java/QA/acceptance/mainworld/survey/24_place_of_jingshan.jpg) |

Merah: tembok istana. Biru: tepi moat. Jingga: atap bangunan menurut peta. Magenta: poros. Hijau: kaki Jingshan.

## 5. Survei Jingren Gong

Titik kandidat (24009, −2359), tetap **belum kanonis**.

| Pemeriksaan | Hasil |
|---|---|
| Tanah | 7.505 kolom, semuanya rumput di Y 64 |
| Kedalaman | Tanah sampai Y 55, lalu batu. Titik terdalam bangunan Y 59, masih di lapisan tanah |
| Air, gua, pohon | 0 |
| Urugan dan galian perataan | 0 |
| Benturan menurut alat pemasang | 0 |
| Perintah membangun | Ditolak, karena dunia ini tidak diizinkan sebagai dunia uji |

Benturan 12 kotak dengan rencana Gerbang Chengqian tetap berlaku. Itu soal rancangan, bukan lahan: [laporan kelayakan](../09_BLUEPRINTS/JINGREN_GONG/SITE_SURVEY/JINGREN-GONG-SITE-FEASIBILITY-REPORT.md).

## 6. Konfigurasi medan untuk nanti

**Belum diterapkan.** Dunia kandidat rata di seluruh peta ini.

![Rencana medan](TERRAIN-PLAN-MAP.svg)

| Unsur | Isi | Status |
|---|---|---|
| Dataran rendah | Ibu kota rata di Y 64; di luarnya gelombang Y 64–67 | Asumsi desain |
| Sungai Timur | Lebar 31, air Y 62, dasar Y 56 | Kanonis |
| Kanal Taman Timur | Lebar 9, air Y 62, dasar Y 57 | Kanonis |
| 9 danau dan kolam, 32 saluran | Air Y 62–64 | Usulan, ADR-007 |
| Moat istana | Lebar 80, air Y 62, dasar Y 57 | Usulan; letaknya mengikuti ADR-002 |
| Jingshan | Puncak Y 82, timbunan 144.334 blok | Usulan, ADR-008 |

- [`TERRAIN_PLAN.json`](TERRAIN_PLAN.json) memuat bentuk, ketinggian, status, dan sumber setiap unsur. [`terrain_plan.py`](terrain_plan.py) menjawab tinggi tanah dan air untuk setiap blok.
- Bentuknya dibaca langsung dari data proyek, sehingga tidak ada salinan kedua yang bisa berbeda.
- **Cara menerapkannya nanti:** dibentuk per petak dengan backup, seperti bangunan. Alat pembentuk medan belum dibuat.

**Yang harus diputuskan sebelum medan dibentuk:**
1. Arti "muka air Y 62": blok air teratas di Y 62 atau Y 61.
2. Puncak Jingshan melebihi batas pad Y 72 dan memerlukan pengecualian di ADR-008.
3. Sungai Timur di data kanonis berhenti di Z ±4.500; ruas sampai batas envelope belum ada.
4. Danau dan kanal masih berupa kotak dan garis lurus. Tepi alaminya belum digambar.
5. Bioma per kawasan belum ditentukan.

Tidak satu pun menghalangi Jingren Gong. Moat sebaiknya dibentuk sebelum tembok istana.

## 7. Membuka dunia ini

PC ini belum punya launcher Minecraft. Saya mengujinya dengan klien yang disiapkan alat proyek. Untuk membukanya sendiri:

| Diperlukan | Versi |
|---|---|
| Minecraft Java | 1.21.1 |
| Fabric Loader | 0.20.1 |
| Fabric API | 0.116.19+1.21.1 |
| GeckoLib | 4.9.3 |
| Mod proyek | 0.6.0 |

**Bukalah salinannya, bukan folder aslinya.** Membuka dunia saja sudah mengubah berkasnya.

## 8. Batas laporan ini

- Yang dihitung blok demi blok hanya area Forbidden City. Bagian lain memakai lapisan yang sama, tetapi belum dibuat di disk.
- Uji dijalankan oleh satu pemain, tanpa shader.
- Pada foto `02_from_the_southeast.jpg`, dua petak tanah tidak tergambar oleh klien. Tanahnya ada: hitungan blok dan foto dari atas menunjukkannya utuh.
- Data kanonis dan ADR Accepted tidak diubah.

## 9. Yang diperlukan dari Anda

1. **Tetapkan dunia ini sebagai dunia produksi**, atau minta perubahan. Mengubah konfigurasi paling mudah dilakukan sekarang, selagi masih kosong.
2. **Tetapkan koordinat Jingren Gong.** Titik (24009, −2359) masih kandidat.
3. **Izin konstruksi**, terpisah dari kedua hal di atas.

Menghitung ulang: `python terrain_plan.py --out .` dan `python test_main_world.py`. Membuat dunia: `mod-java/tools/create_main_world.py`.
