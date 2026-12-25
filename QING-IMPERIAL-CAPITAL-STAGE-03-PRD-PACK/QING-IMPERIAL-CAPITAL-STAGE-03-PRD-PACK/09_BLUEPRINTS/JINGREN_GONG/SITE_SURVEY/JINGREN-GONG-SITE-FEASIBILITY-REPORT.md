# Laporan Kelayakan Lokasi Jingren Gong

Tanggal: 25 Desember 2026. Titik yang disurvei: pusat aula utama di dunia (24009, −2359), **masih calon, belum kanonis**. Tidak ada blok yang dipasang dan tidak ada koordinat yang diubah.

> **Pembaruan, 25 Desember 2026:** pemilik memilih membuat dunia baru. Kandidatnya sudah dibuat dan lahannya sudah disurvei: rata di Y 64, tanpa air dan tanpa benturan. Lihat [laporan kandidat dunia utama](../../../17_MAIN_WORLD/MAIN-WORLD-CANDIDATE-REPORT.md). Pemilik menetapkannya sebagai dunia produksi pada tanggal yang sama, sehingga K1 tertutup. Titik (24009, −2359) juga **ditetapkan pemilik** pada tanggal ini lewat [ADR-018](../../../../../docs/decisions/ADR-018-JINGREN-GONG-PLACEMENT.md), sehingga K2 tidak lagi menghalangi; izin konstruksi tetap terbuka. Bagian di bawah adalah keadaan saat survei, sebelum kedua keputusan itu.

## 1. Kesimpulan

| Pertanyaan | Jawaban |
|---|---|
| Apakah letaknya cocok dengan rancangan Forbidden City? | **Ya.** Kompleks muat, dan badannya tidak menimpa bangunan mana pun |
| Apakah lahannya cocok? | **Belum bisa dinilai.** Dunia utama tidak ditemukan di PC ini |
| Apakah titiknya perlu dipindah? | **Tidak disarankan.** Dari 90 geseran kecil yang dihitung, tidak ada yang lebih baik di semua sisi |
| Apakah sudah boleh dibangun? | **Belum.** Tiga penghalang di bagian 4 harus ditutup, lalu perlu izin Anda |

**Dunia utama tidak ada di PC ini.** Tidak ada launcher Minecraft, dan ke-10 dunia yang ditemukan semuanya buatan pengujian mod. PRD 04 juga mencatat bahwa seed dunia belum dipilih. Karena itu survei dibagi dua:
- **Terhadap data proyek:** selesai, di laporan ini.
- **Terhadap lahan sebenarnya:** alatnya siap dan sudah diuji, tinggal dijalankan pada salinan dunia (bagian 6).

Gambar di laporan ini diambil di **dunia pengganti yang datar**, pada koordinat kandidat. Bangunannya hanya preview di layar.

![Preview di koordinat kandidat](../../../../../mod-java/QA/acceptance/site/02_from_the_southeast.jpg)

## 2. Peta

![Peta lokasi](SITE-MAP.svg)

| Dari atas, di dalam gim | Lorong utara |
|---|---|
| ![Dari atas](../../../../../mod-java/QA/acceptance/site/01_from_above.jpg) | ![Lorong utara](../../../../../mod-java/QA/acceptance/site/06_north_lane_with_shared_cells.jpg) |

Abu-abu: atap tetangga menurut peta. Merah: kotak yang dipakai bersama. Kuning: batas area kerja. Magenta: arah poros istana.

## 3. Hasil keenam pemeriksaan

### 1. Footprint 79 × 95
**Muat.** Area kerja membentang dari (23970, −2407) sampai (24048, −2313).
- Kompleks sendiri memakai 79 × 87 blok, tembok sampai tembok.
- Lima baris di utaranya adalah lorong. Tiga baris paling utara milik tembok tetangga dan tidak disentuh.
- Semuanya berada di dalam tapak istana yang sudah Accepted (ADR-002) dan di satu berkas region, `r.46.-5.mca`.

### 2. Benturan
**Badan kompleks: 0 kotak.** Lorong utara: 12 kotak, yaitu ujung atap Gerbang Chengqian.

| Objek kanonis terdekat | Jarak, blok |
|---|---|
| Tembok ibu kota lama, sudah diarsipkan (ADR-017) | 712 |
| Jalan lingkar utara lama | 772 |
| Taman Timur | 1.134 |
| Imperial Vault lama | 1.292 |

Belum ada bangunan lain yang berdiri. Benturan ini terhadap **rencana**, bukan terhadap blok di dunia.

### 3. Elevasi
**Sesuai rancangan, bila lahannya datar di Y 64.**

| Bagian | Y |
|---|---|
| Halaman, lapisan paving | 64 |
| Lantai gerbang, sayap, dan kamar samping | 65 |
| Lantai aula utama dan aula belakang | 66 |
| Titik terdalam, dasar sumur | 59 |
| Bubungan tertinggi | 85 |

Halaman lebih tinggi dari muka air moat yang direncanakan, Y 62,2–62,3.

### 4. Poros dan grid
**Selaras dengan keputusan Anda: sejajar grid.**
- Pusat aula hanya meleset 0,3 blok (timur–barat) dan 0,5 blok (utara–selatan) dari letaknya pada poros 2,2°.
- Karena bangunan tidak ikut miring, tepinya bergeser 3,3 blok sepanjang kompleks. Lebar lorong jadi tidak seragam.
- Selisih atap terhadap peta paling besar 2,5 blok.

### 5. Akses gerbang dan jalur NPC
**Bisa diakses.** Di depan gerbang ada 6 blok bebas.

| Dari gerbang ke | Langkah |
|---|---|
| Jalan barat | 88 |
| Lorong timur | 87 |
| Lorong utara, di belakang kompleks | 170 |

| Lebar bebas tersempit | Blok | Aturan proyek: 5 |
|---|---|---|
| Barat | 8 | Cukup |
| Timur | 6 | Cukup |
| Selatan | 5 | Pas |
| **Utara, di Gerbang Chengqian** | **4** | **Kurang 1** |

- Kesepuluh jalur NPC di dalam kompleks tidak bergantung pada lokasi. Semuanya sudah dijalani di dunia uji, dengan pintu tertutup.
- Lorong 4 blok tetap bisa dilewati NPC, yang lebarnya 0,6 blok.
- Jalan di luar gerbang belum digambar. Selama belum ada, NPC keluar ke rumput.

| Depan gerbang | Lorong timur |
|---|---|
| ![Depan gerbang](../../../../../mod-java/QA/acceptance/site/04_in_front_of_the_gate.jpg) | ![Lorong timur](../../../../../mod-java/QA/acceptance/site/07_east_lane.jpg) |

### 6. Ruang kerja dan pembangunan
**Cukup.** Alat pemasang tidak memerlukan perancah atau lahan di luar area kerja.
- Yang tersentuh: 42 chunk. Petak pemasangan tidak sejajar dengan batas chunk; keadaan yang sama sudah lolos uji di dunia uji.
- **Alat tidak meratakan lahan.** Tanah yang lebih rendah dari Y 64 tidak diurug, dan alat belum menolaknya. Di lahan seperti itu bangunan bisa menggantung.

## 4. Daftar konflik

| # | Konflik | Tingkat | Cara menutup |
|---|---|---|---|
| K1 | Dunia utama tidak ada, jadi lahan belum disurvei | **Menghalangi** | Anda menentukan dunianya (bagian 5) |
| K2 | Titik ini belum kanonis. Data kanonis masih memuat Forbidden City lama di (24000, 0), dan Jingren Gong belum ada di registri | **Menghalangi** | Keputusan Anda, lalu satu perubahan data bersama validator |
| K3 | Alat belum menolak atau mengurug lahan yang tidak rata | **Menghalangi** di lahan tak rata | Tambah pemeriksaan sebelum konstruksi |
| K4 | Gerbang Chengqian memakai 12 kotak lorong utara | Kecil | Alternatif A di bagian 5 |
| K5 | Aturan jarak 32 blok antarbangunan besar tidak mungkin dipenuhi di dalam istana; tetangga berjarak 4–9 blok | Kecil | Tetapkan pengecualian tertulis untuk kompleks istana |
| K6 | Peta hanya memuat sebagian tembok tetangga, jadi lorong bisa lebih sempit | Kecil | Diperiksa saat tetangga digambar |
| K7 | Empat lubang air hujan keluar ke lorong selatan tanpa saluran penampung. Air terencana terdekat berjarak 484 blok | Kecil | Masuk rancangan drainase istana; air hujan di Minecraft tidak mengalir |
| K8 | Jalan di luar gerbang belum digambar | Kecil | Digambar bersama jalan istana |

Daftar yang sama untuk diolah: [`CONFLICTS.csv`](CONFLICTS.csv).

## 5. Alternatif

### Letak
Tidak ada yang diterapkan. Ini hanya perbandingan.

| Pilihan | Kotak bersama | Lorong utara | Lorong selatan | Penilaian |
|---|---|---|---|---|
| Titik kandidat apa adanya | 12 | 4 | 5 | Layak |
| **A. Titik tetap; ujung atap Gerbang Chengqian digambar 1 blok lebih ke utara** | 0 | 5 | 5 | **Disarankan** |
| B. Jingren Gong bergeser 1 blok ke selatan, pusat (24009, −2358) | 0 | 5 | 4 | Hanya memindahkan sisi yang sempit |
| C. Bergeser 2 blok ke selatan | 0 | 6 | 3 | Tidak disarankan |
| D. Bergeser ke timur atau barat | 12 | 4 | 5 | Tidak menolong |

Pilihan A masih di dalam selisih peta 2,5 blok, dan Gerbang Chengqian memang belum digambar. Semua geseran: [`SHIFT_COMPARISON.csv`](SHIFT_COMPARISON.csv).

### Dunia

| Pilihan | Isi | Penilaian |
|---|---|---|
| **1. Dunia dataran rendah baru** | Datar di Y 64; sungai, moat, dan taman dibentuk belakangan sesuai rancangan | **Disarankan** bila dunia utama memang belum ada |
| 2. Dunia yang sudah Anda punya | Kirim nama atau foldernya, lalu salinannya disurvei | Pakai ini bila dunianya ada di tempat lain |
| 3. Dunia biasa dengan seed tertentu | Harus mencari seed yang rata seluas ibu kota | Berat. Contohnya, pada seed 1 titik ini berada di **dasar laut dalam** dan perlu sekitar 210 ribu blok urugan |

## 6. Survei lahan pada salinan dunia

Alatnya [`survey_site.py`](../../../../../mod-java/tools/survey_site.py). Tutup Minecraft dulu, lalu dari folder `mod-java`:

```powershell
python tools/survey_site.py "D:\folder\saves\Nama Dunia"
```

1. Menghitung sidik jari dunia asli, lalu menyalinnya. Dunia yang sedang terbuka ditolak.
2. Membuka **salinannya**, membekukan waktu, lalu mengukur tinggi tanah, air, pohon, gua, struktur, dan blok buatan pemain, sampai 32 blok di sekeliling lokasi.
3. Menampilkan preview dan mengambil sembilan gambar.
4. Memastikan tidak ada blok yang berubah, dan dunia asli tetap sama.

| Uji alat | Yang ditemukan |
|---|---|
| Salinan dunia uji yang berisi Jingren Gong | 1.279 benturan. Ke-31 berkas dunia sumber tidak berubah |
| Dunia biasa, seed 1 | Laut dalam, dasar Y 20–41, struktur tambang, 965 benturan |
| Dunia pengganti datar | 0 benturan, tanah rata Y 64 |

Di ketiganya, tidak ada blok yang berubah di server. Di dua dunia tanpa izin bangun, perintah membangun ditolak. Rincian: [`INSTRUMENT_CHECKS.json`](INSTRUMENT_CHECKS.json).

## 7. Batas survei ini

- Garis tetangga berasal dari OpenStreetMap, ODbL 1.0: keadaan **masa kini** pada skala istana, bukan denah 1790.
- Garis itu adalah tepi atap. Badan bangunan di tanah biasanya sedikit lebih kecil.
- Dunia pengganti membuktikan koordinat, ukuran, dan preview. **Dunia itu tidak membuktikan apa pun tentang lahan yang sebenarnya.**

## 8. Yang diperlukan dari Anda

1. **Dunia:** buat dataran rendah baru, atau tunjukkan dunia yang sudah ada.
2. **Koordinat:** tetapkan (24009, −2359) sebagai lokasi resmi, atau minta alternatif lain.
3. **Izin konstruksi:** diberikan terpisah, setelah lahan disurvei dan K3 ditutup.

Belum ada konstruksi sampai Anda menyetujuinya.

Menghitung ulang dari folder ini: `python site_survey.py --out .`, lalu `python test_site_survey.py`.
