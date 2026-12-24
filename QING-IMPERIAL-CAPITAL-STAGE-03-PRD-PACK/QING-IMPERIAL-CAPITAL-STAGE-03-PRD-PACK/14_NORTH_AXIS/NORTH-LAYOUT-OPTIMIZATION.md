# Optimasi Tata Ruang Kawasan Utara

**Status:** `PROPOSED`, bahan untuk ADR-008. **Pemilik memilih Alternatif 2** pada 23 Desember 2026.
**Tanggal:** 23 Desember 2026
**Batas:** Jingshan tetap +18 dengan lereng 1:2 dan lima paviliun. Tidak ada situs lama yang dipindahkan, tidak ada data kanonis yang diubah, dan ini bukan izin membangun.

## 1. Jawaban singkat
- **Ketiga kebutuhan bisa dipenuhi sekaligus** tanpa merendahkan bukit: halaman Shouhuang 24 blok, akses pemeliharaan 9 blok dengan jalan selatan 21, dan moat melebar 6.
- **Caranya dua ceruk berdinding penahan** di kaki bukit: di depan gerbang Shouhuang dan di belakang Qiwang Lou.
- **Dipilih: Alternatif 2.** Bukit tetap di tempatnya, dindingnya 7 dan 5 blok, dan 6 blok di selatan dijaga sebagai cadangan.
- **Satu perbaikan ditemukan saat audit:** jalur 9 blok semula terputus di sudut barat laut. Kaki kedua tangga utara dipangkas supaya jalurnya menerus (bagian 6).
- **Rancangan dinding sudah dua kali diganti.** Yang berlaku ada di [JINGSHAN-WALL-REVISION.md](JINGSHAN-WALL-REVISION.md); muka, tinggi, dan panjangnya tidak berubah. Audit kompleks Shouhuang ada di `ALTERNATIVE-2-FINAL-AUDIT.md`.
- **Alternatif 3** memberi halaman 32 blok, sehingga tidak perlu pengecualian jarak bila bangunan sejajar grid.

![Perbandingan tata ruang](LAYOUT-OPTIONS-MAP.svg)

## 2. Masalahnya
Ketiga kebutuhan bersamaan memerlukan 22 blok tambahan: halaman 8, jalur utara 4, jalan selatan 4, dan moat 6. Usulan sekarang hanya punya sisa 8, jadi **kurang 14 blok**.

Kekurangan itu hanya terjadi di dua titik sempit, yaitu di depan gerbang dan di belakang Qiwang Lou. Di kiri dan kanannya, kaki bukit menjauh dengan sendirinya. Karena itu cukup sebagian kecil kaki bukit yang dipotong, bukan tingginya.

Qiwang Lou aslinya berdiri menempel di kaki bukit [1]. Dinding penahan dan ukuran ceruk adalah rancangan, bukan fakta sejarah.

## 3. Alternatif

| | 0, usulan sekarang | 1, satu ceruk selatan | **2, dua ceruk, bukit tetap** | 3, dua ceruk, halaman 32 |
|---|---:|---:|---:|---:|
| Halaman aula–gerbang | 16 | 24 | **24** | 32 |
| Jalur pemeliharaan utara, di luar saluran | 5 | 9 | **9** | 9 |
| Jalan selatan saat moat melebar 6 | 19 | 23 | **27** | 23 |
| Pusat bukit bergeser ke selatan | 0 | 12 | **0** | 8 |
| Dinding penahan utara / selatan | 0 / 0 | 0 / **9** | **7 / 5** | 7 / 7 |
| Tanah kaki bukit yang dipotong | 0 | 3.608 | **3.024** | 4.148 |
| Bagian dari seluruh bukit | 0% | 2,4% | **2,1%** | 2,8% |
| Lahan pengecualian Jingshan berubah | – | Ya | **Tidak** | Ya |
| Ketiga kebutuhan sekaligus | **Tidak** | Ya | **Ya** | Ya |

Batas dinding 8 blok adalah asumsi, satu blok di bawah satu ruas tangga. **Alternatif 1 melewatinya**, jadi tidak direkomendasikan.

### Letak kerja

| Objek | 0 | 1 | **2** | 3 |
|---|---|---|---|---|
| Gerbang Shouhuang, blok pusat | (2338, 1995) | (2338, 2003) | **(2338, 2003)** | (2339, 2011) |
| Jingshan, blok pusat Wanchun | (2341, 2062) | (2341, 2074) | **(2341, 2062)** | (2341, 2070) |
| Qiwang Lou, blok pusat | (2343, 2121) | (2343, 2117) | **(2343, 2113)** | (2343, 2117) |

Letak gerbang dan Qiwang Lou adalah letak kerja dari studi ini, bukan data lama. Aula Shouhuang, Di'anmen, jalan lingkar, kedua menara, dan Forbidden City tidak berubah di semua alternatif.

## 4. Sisa ruang
Setiap angka adalah blok yang tersisa setelah kebutuhan itu dipenuhi. Negatif berarti tidak muat. Urutannya **halaman / jalur utara / jalan selatan**.

| Kebutuhan | 0 | 1 | **2** | 3 |
|---|---:|---:|---:|---:|
| Kondisi dasar | 0 / 0 / 8 | 8 / 4 / 12 | **8 / 4 / 16** | 16 / 4 / 12 |
| Moat melebar 6 | 0 / 0 / 2 | 8 / 4 / 6 | **8 / 4 / 10** | 16 / 4 / 6 |
| Akses 9, jalan selatan 21 | 0 / −4 / 4 | 8 / 0 / 8 | **8 / 0 / 12** | 16 / 0 / 8 |
| Halaman 24 | −8 / 0 / 8 | 0 / 4 / 12 | **0 / 4 / 16** | 8 / 4 / 12 |
| **Ketiganya sekaligus** | −8 / −4 / −2 | 0 / 0 / 2 | **0 / 0 / 6** | 8 / 0 / 2 |
| Ketiganya, dengan halaman 32 | −16 / −4 / −2 | −8 / 0 / 2 | **−8 / 0 / 6** | 0 / 0 / 2 |

- **Sisa nol berarti tepat cukup, bukan longgar.** Jalur utara tidak punya cadangan di alternatif 1, 2, dan 3.
- **Sisa 6 blok di selatan pada Alternatif 2 adalah cadangan, bukan lahan bangunan.** Letaknya di sepanjang tepi moat yang sudah dilebarkan. Pemakaiannya hanya untuk koreksi lebar moat, arah badan bangunan, atau dinding, dengan persetujuan pemilik.
- Bila Qiwang Lou diputar mengikuti sumbu, sekitar 1 blok cadangan itu terpakai.
- Untuk alternatif 0, letak bangunan dibiarkan tetap. Karena itu angkanya dibagi per titik dan berbeda dari tabel sisa ruang di laporan studi, yang boleh menggeser bukit.
- Tidak satu pun alternatif menampung moat skala penuh yang melebar 18 blok. Taman Timur sudah melarangnya.

## 5. Jarak di dalam kompleks Shouhuang

Diukur pada Alternatif 2. **Jarak antarbatas footprint** dihitung dari geometri tepat kedua persegi panjang. **Blok kosong** dihitung setelah bentuk itu dirasterkan ke grid Minecraft.

| Pasangan | Arah badan | Antarbatas footprint | Blok kosong |
|---|---|---:|---:|
| **Aula – gerbang** | Keduanya sejajar grid | 24,00 | 24 |
| | Keduanya mengikuti sumbu | **24,04** | **23** |
| | Hanya aula diputar | 23,22 | 23 |
| | Hanya gerbang diputar | 23,18 | 23 |
| Di'anmen – aula | Sejajar grid | 36,00 | 36 |
| | Paling kecil setelah rotasi | 34,84 | 35 |
| Gerbang – Qiwang Lou | Sejajar grid | 90,00 | 90 |
| | Paling kecil setelah rotasi | 89,37 | 89 |

**Cara menghitung saat keduanya mengikuti sumbu:** pusatnya (2336, 1947) dan (2338, 2003). Jarak pusat sepanjang sumbu adalah (2 × 1 + 56 × 26) / √677 = 56,04 blok. Dikurangi setengah kedalaman keduanya, (41 + 23) / 2 = 32, hasilnya 24,04. Blok kosongnya 23, karena tepi miring menjadi bergerigi di grid.

**Dasar pengecualian**
- Aturan `minimum_major_building_clearance_blocks: 32` menjaga jarak antarbangunan besar di kota. Aula dan gerbang adalah satu kompleks bertembok dengan satu halaman.
- Jarak aslinya 50,2 m. ADR-001 sudah menetapkan bahwa jarak di luar istana dimampatkan.
- Istana sendiri punya jarak seperti itu: pada ukuran usulan ADR-014, Qianqing Gong ke Jiaotai Dian 20 blok, dan Jiaotai Dian ke Kunning Gong 15 blok.

**Bunyi usulan:** jarak bersih aula–gerbang Shouhuang boleh kurang dari 32 blok, paling sedikit 23 blok kosong setelah rotasi dan rasterisasi. Hanya untuk pasangan itu. **Aturan umum 32 blok tidak berubah**, dan kedua pasangan lain di tabel tetap memenuhinya.

Usulannya ada di `docs/reports/ADR-008-PROPOSED-SHOUHUANG-CLEARANCE.patch`, belum diterapkan.

**Koreksi.** Laporan yang lebih awal menulis 12 blok untuk halaman 16 yang diputar. Itu dihitung dari rentang Z terluar. Jarak sebenarnya 15.

## 6. Jalur, tangga, dan drainase

![Denah Alternatif 2](JINGSHAN-SITE-PLAN.svg)

### Satu sumbatan ditemukan dan diperbaiki
Versi pertama Alternatif 2 diukur kolom demi kolom, dan setiap kolom cukup lebar. Uji kemenerusan menunjukkan jalur **terputus di sudut barat laut**: gerbang bergeser 3 blok ke barat karena mengikuti sumbu, sehingga sudutnya hanya berjarak 4 kolom dari kaki tangga.

Perbaikannya: kaki kedua tangga utara mulai di Z 2024, bukan Z 2019. Tiga anak tangga pertamanya memakai balok tangga penuh (1:1), lalu kembali ke 1:2. Tidak ada bangunan yang digeser. Tambahan tanah yang dipotong 60 blok.

| Uji | Hasil |
|---|---|
| Jalur pemeliharaan 9 blok, dari gerbang ke Qiwang Lou lewat barat | **Menerus**; 9 adalah lebar terbesar yang lolos |
| Jalur yang sama lewat timur | **Menerus**; 9 adalah lebar terbesar yang lolos |
| Jalur pengunjung 5 blok ke keempat tangga | Semua terjangkau dari jalan selatan |
| Samping Qiwang Lou ke tangga, barat / timur | 14 / 10 blok |
| Samping gerbang ke tangga, barat / timur | 4 / 10 blok; pengunjung lewat depan gerbang, selebar 9 |
| Empat tangga, lebar 5 | Ruas tertinggi 9 blok; galian samping paling besar 1 |
| Saluran, terbuka dan tertutup | **Satu jaringan**, tanpa bagian yang terputus dari moat |
| Jalur air terpanjang | 265 blok, turun 2 blok (sekitar 1:132) |
| Saluran yang melewati bangunan | Tidak ada |
| Cekungan di permukaan bukit | Tidak ada |

- Saluran ditutup di bawah keempat tangga dan di bawah jalan sampai moat.
- Dasar saluran Y 63 sampai bibir moat. Saluran mengalir selama moat di bawah Y 63; muka normal Sistem C 62,30 (ADR-007, masih Proposed).

## 7. Dinding penahan

| | Utara | Selatan |
|---|---:|---:|
| Muka dinding, Z lokal | 2027 | 2102 |
| Tinggi terbesar, di tengah | 7 | 5 |
| Tinggi di ujung, dekat tangga | 4 | 2 |
| Panjang | 57 | 57 |
| Dinding samping di tepi tangga, paling tinggi | 3 | 2 |
| Badan bertangga, bawah ke puncak | 13 ke 3 | 11 ke 2 |
| Telapak, terkubur di bukit | 15 × 2 | 13 × 2 |
| Bantalan padat | 3 | 3 |

Hitungan, bahan, dan penghalangnya ada di [JINGSHAN-WALL-REVISION.md](JINGSHAN-WALL-REVISION.md). **SUPERSEDED / NOT FOR CONSTRUCTION:** badan 4 dan 3 blok, lalu badan 3 dan 2 dengan telapak 11 dan 9.

## 8. Konflik yang tersisa pada Alternatif 2

| Hal | Keadaan |
|---|---|
| Halaman, akses, dan pelebaran moat sekaligus | Selesai |
| Jarak aula–gerbang | Perlu pengecualian khusus, paling sedikit 23 blok |
| Lereng 1:2 terputus dinding | Perlu persetujuan; tinggi dinding dibatasi 7 dan 5 |
| Halaman dan jalur pemeliharaan tanpa cadangan | Diterima; perubahan memerlukan tinjauan ulang |
| Dinding penahan | Dirancang ulang; **BLOCKER:** penurunan tanah dan survei tanah |
| Urutan pembangunan | Dinding dan bukit lebih dulu, lalu gerbang Shouhuang dan Qiwang Lou |
| Muka air dan lebar akhir moat | Sistem C diusulkan, 62,30; menunggu ADR-007 disahkan |
| Kompleks Shouhuang | Belum lengkap: halaman luar samping dan tujuh bangunan pendukung masuk rancangan; sisi selatan menjadi pengorbanan desain |
| Pandangan dari tepi moat tertutup Qiwang Lou | Tetap |

Puncak 10/14/18/14/10 dan pelana 7/9/9/7 tidak berubah, jadi kelima paviliun tetap satu komposisi.

## 9. Keterbatasan
- Lebar halaman, jalur, jalan, dan batas dinding adalah asumsi.
- Letak tembok kompleks Shouhuang adalah perkiraan, mengikuti tengah gerbang.
- Dinding hanya diperiksa dengan rumus tangan dan tanah asumsi; belum terbukti aman.
- Belum ada yang diuji di Minecraft.

## 10. Mengulang perhitungan

```powershell
python layout_options.py --out .
```
```powershell
python alternative2_audit.py --out .
```
```powershell
python -m unittest test_layout_options test_alternative2
```

Keluaran: `LAYOUT_*.csv`, `COMPLEX_CLEARANCES.csv`, `RETAINING_WALLS.csv`, `SHOUHUANG_EXACT_CLEARANCES.csv`, `ALTERNATIVE_2_CIRCULATION.csv`, dan dua gambar.

## 11. Rujukan
1. Letak dan tahun Qiwang Lou: https://zh.wikipedia.org/wiki/景山 dan https://gygl.beijing.gov.cn/whgy/whgy_wsgc/201912/t20191206_885492.html (isi hanya lewat ringkasan pencarian)
2. Garis bangunan: © OpenStreetMap contributors, ODbL 1.0, `JINGSHAN_OSM_OUTLINES.json`
