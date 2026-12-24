# Audit Penyelesaian Alternatif 2

**Status:** `PROPOSED`, bahan untuk ADR-008. Pemilik menyetujui halaman luar samping, tujuh bangunan pendukung, dan dua pintu samping masuk rancangan pada 23 Desember 2026.
**Tanggal:** 23 Desember 2026
**Batas:** Jingshan, kelima paviliun, tangga, jalur 9 blok, drainase, dan cadangan selatan 6 blok tidak berubah. Tidak ada data kanonis yang diubah, dan ini bukan izin membangun.

## 1. Jawaban singkat
- **Belum semua kebutuhan kawasan utara tertampung.** Kebutuhan pokok terpenuhi, tetapi kompleks Shouhuang masih kehilangan halaman luar selatan, gapura selatan, pintu utama selatan, aula samping, paviliun prasasti, dan aula sayap.
- **Sebagian sudah masuk rancangan tanpa menggeser apa pun:** halaman luar barat dan timur, tujuh bangunan pendukung, dan dua pintu samping.
- **Kompleks Shouhuang belum lengkap.** Sisi selatannya dicatat sebagai pengorbanan desain. Gapura barat dan timur berstatus `OPTIONAL / UNRESOLVED` dan bukan bagian rancangan utama.
- **Rancangan dinding sebelumnya tidak memadai.** Tebal 4 dan 3 blok gagal bahkan saat kering, setelah beban pengunjung dan fondasi yang cukup dalam dihitung. Rancangan bertelapak 11 dan 9 di bagian 2 juga sudah diganti; lihat [JINGSHAN-WALL-REVISION.md](JINGSHAN-WALL-REVISION.md).
- **Dinding belum boleh disebut aman.** Penurunan tanah dan survei tanah masih menjadi penghalang.
- **Muka air moat** sekarang mengikuti usulan Sistem C, 62,30, dan dasar saluran Y 63 sampai bibir moat. Bagian 4 ditulis sebelum itu.

![Denah akhir](ALTERNATIVE-2-FINAL-PLAN.svg)

![Penampang akhir](ALTERNATIVE-2-FINAL-SECTION.svg)

## 2. Rancangan kedua dinding penahan: SUPERSEDED / NOT FOR CONSTRUCTION

> **Bagian ini riwayat.** Audit hidrologi membuktikan rancangan di bawah gagal di ketujuh keadaan air. Rancangan yang berlaku ada di [JINGSHAN-WALL-REVISION.md](JINGSHAN-WALL-REVISION.md). Angkanya dibiarkan supaya hitungannya bisa ditelusuri.

![Rincian dinding](RETAINING-WALL-DETAIL.svg)

| Bagian | Dinding utara | Dinding selatan |
|---|---|---|
| Muka dinding | Z 2027 | Z 2102 |
| Tinggi terbesar | 7 blok | 5 blok |
| Badan batu | 3 blok | 2 blok |
| Telapak | 11 × 2 blok, Y 62–64 | 9 × 2 blok, Y 62–64 |
| Gigi penahan di ujung telapak | 1 blok, sampai Y 61 | 1 blok, sampai Y 61 |
| Panjang | 57 blok, di antara kedua tangga | 57 blok |
| Pagar pembatas | 1 blok di bibir dan sisi tangga | Sama |

Telapak menjorok **ke dalam bukit**, sehingga jalur 9 blok, saluran, dan Qiwang Lou tidak kehilangan ruang. Jarak dari telapak ke puncak datar Wanchun masih 11 dan 17 blok.

### Perlindungan terhadap air
1. **Saluran bibir** di atas dinding menangkap air dari lereng sebelum sampai ke tanah timbunan.
2. **Lapisan kedap di bawah rumput** mengurangi resapan.
3. **Lapisan pengering** setebal 1 blok di belakang badan dinding, menerus sampai atas telapak.
4. **Pipa pengumpul** di dasar lapisan pengering, keluar di kedua ujung dinding.
5. **Lubang air tiap 4 blok** tepat di atas permukaan tanah, sebagai jalan kedua bila pipa tersumbat.
6. **Saluran kaki dinding** dengan dasar Y 63. Dasarnya 1 blok di atas dasar telapak, supaya fondasi tidak tergerus.
7. **Dua keluaran ke moat**, barat dan timur. Masing-masing mampu mengalirkan seluruh air bukit sendirian.
8. **Lubang periksa** di keempat titik saluran melewati tangga.

**Koreksi.** Penampang sebelumnya menggambar saluran 2 blok dalam di samping fondasi 1 blok. Itu akan menggerus kaki dinding.

### Hasil hitungan
Sudut geser tanah 30°. Patokan yang diasumsikan: normal 1,5 dan 2,0; terganggu 1,3 dan 1,5; ekstrem 1,1 dan 1,3.

| Keadaan | Dinding | Geser | Guling | Tekanan kaki | Hasil |
|---|---|---:|---:|---:|---|
| Pengering bekerja | Utara | 1,72 | 5,05 | 291 kPa | Lolos |
| | Selatan | 1,71 | 5,12 | 226 kPa | Lolos |
| Pengering tersumbat sebagian | Utara | 1,47 | 3,31 | 300 kPa | Lolos |
| | Selatan | 1,47 | 3,38 | 232 kPa | Lolos |
| **Pengering tersumbat penuh** | Utara | **1,10** | 2,25 | 342 kPa | Tepat di batas |
| | Selatan | **1,12** | 2,34 | 263 kPa | Hampir di batas |
| Rancangan sebelumnya, pengering bekerja | Utara, tebal 4 | 1,31 | 2,02 | 567 kPa | **Gagal** |
| | Selatan, tebal 3 | 1,26 | 1,87 | 480 kPa | **Gagal** |

Gigi penahan belum dihitung, jadi menjadi cadangan.

**Longsoran di bawah dinding** (metode Bishop sederhana, faktor terendah yang ditemukan):

| Tanah | Utara | Selatan |
|---|---:|---:|
| 30°, tanpa kohesi, kering | 1,62 | 1,53 |
| 30°, kohesi 5 kPa, tekanan air 0,3 | **1,17** | **1,11** |
| 35°, kohesi 5 kPa, tekanan air 0,3 | 1,39 | 1,32 |

Lereng 1:2 sendiri hanya punya faktor 1,15 pada 30° saat kering. **Pengeringan dan mutu tanah menentukan keamanan, bukan tebal dinding saja.**

## 3. Yang sudah diverifikasi dan yang belum

| Hal | Dasar | Status |
|---|---|---|
| Letak, tinggi, dan panjang dinding | Raster blok, dihitung ulang oleh uji terpisah | **Terverifikasi secara geometri** |
| Jalur 9 blok, tangga, dan saluran tersambung | Raster blok, uji terpisah | **Terverifikasi secara geometri** |
| Jarak antarbangunan setelah rotasi | Geometri tepat dan raster | **Terverifikasi secara geometri** |
| Geser, guling, dan tekanan kaki | Rumus Rankine, 1 blok = 1 m | Hitungan dengan asumsi |
| Longsoran | Bishop sederhana | Hitungan dengan asumsi |
| Berat dan sudut geser tanah | Nilai umum | **Belum diverifikasi** |
| Daya dukung tanah; perlu sekitar 350 kPa di utara | Tidak ada data | **Belum diverifikasi** |
| Muka air tanah dan moat | Acuan kanonis, belum diputuskan untuk moat | **Belum diverifikasi** |
| Penurunan tanah, gempa, dan pengaruh ke Qiwang Lou | – | **Belum dihitung** |
| Perilaku air dan jalur di Minecraft | – | **Belum diuji** |

**Kesimpulan saat itu, sekarang tidak berlaku: kedua dinding adalah rancangan awal, bukan dinding yang terbukti aman.** Untuk dunia nyata diperlukan survei tanah dan insinyur struktur. Untuk Minecraft, dinding tidak menahan beban; yang perlu dibuktikan adalah air, jalur, dan bahan.

## 4. Hubungan dengan moat dan ADR-007 (riwayat)

> Ditulis sebelum Sistem C dan memakai dinding lama. Yang berlaku: [JINGSHAN-WALL-REVISION.md](JINGSHAN-WALL-REVISION.md) bagian 3 dan [rencana drainase](../15_HYDROLOGY/JINGSHAN-DRAINAGE-PLAN.md).

Dasar keluaran saluran di moat Y 62, sama dengan muka air kanonis.

| Muka air moat | Ruang bebas di keluaran | Air di kaki dinding | Geser utara / selatan | Akibat |
|---:|---:|---:|---:|---|
| Y 61 | 1 | 0 | 1,72 / 1,71 | Saluran mengalir bebas |
| **Y 62, acuan sekarang** | **0** | 0 | 1,72 / 1,71 | **Tepat di batas** |
| Y 63 | −1 | Rata dengan dasar saluran | 1,66 / 1,63 | Air berbalik sampai kaki dinding |
| Y 64 | −2 | 1 | 1,60 / 1,56 | Rata dengan tanah: banjir |

- **Naiknya air moat tidak langsung merobohkan dinding**, karena airnya menekan kedua sisi. Bahayanya saluran berhenti mengalir, lalu tanah di belakang dinding menjadi jenuh.
- Hujan 100 mm per jam menghasilkan sekitar 0,28 m³ per detik dari bukit, sedangkan satu saluran sanggup 4,4 m³ per detik. **Masalahnya air balik, bukan ukuran saluran.**
- Setelah moat melebar 6 blok, tepinya masih 50 blok dari dinding selatan.
- Dasar telapak Y 62 berada 4 blok di atas air tanah acuan Y 58. Gigi penahan sampai Y 61.

**Syarat yang diminta dari ADR-007:**
1. Muka air normal moat tidak lebih dari Y 62; Y 61 memberi 1 blok ruang bebas.
2. Muka air tertinggi saat banjir tidak lebih dari Y 63.
3. Katup satu arah di kedua keluaran, dan pelimpah moat.
4. Penahan tepi moat sendiri; cadangan 6 blok tidak boleh dipakai untuk itu tanpa persetujuan.

Bila syarat 1 atau 2 tidak bisa dipenuhi, saluran perlu dialirkan ke kolam tampungan, dan bagian ini ditinjau ulang.

**Catatan Minecraft:** air mengalir hanya beberapa blok mendatar dari sumbernya. Saluran sepanjang 265 blok dengan beda tinggi 1 blok harus dibangun sebagai saluran kering atau air diam, lalu diuji.

## 5. Mengapa halaman luar dan gapura Shouhuang tidak muat
Kompleks asli berukuran 140,3 × 152,9 m. Pada skala istana 1,6 itu 225 × 245 blok, belum termasuk lapangan gapura. **Kekurangannya di arah utara–selatan, bukan timur–barat.**

| Urutan dari utara | Ukuran modern | Skala 1,6 | Sekarang |
|---|---:|---:|---:|
| Halaman belakang | 18,3 m | 29 | 15 |
| Aula utama | 25,7 m | 41 | 41 |
| Halaman dalam | 50,2 m | 80 | 24 |
| Gerbang Shouhuang | 14,8 m | 23 | 23 |
| **Halaman luar selatan** | 43,9 m | 70 | **0** |
| **Lapangan gapura** | 42,5 m | 68 | **0** |
| **Gapura selatan** | 2,9 m | 5 | **0** |

- Di selatan gerbang diperlukan 143 blok. Yang ada hanya jalur 9 blok dan saluran 3 blok, lalu dinding penahan.
- Pelonggaran terbesar yang masih mungkin tidak cukup. Menggeser gerbang sampai batas 23 blok memberi 1 blok. Meninggikan dinding utara dari 7 ke 8 memberi 2 blok, dan itu melewati tinggi yang Anda tetapkan.
- Bahkan versi yang sangat dimampatkan (halaman 16, tembok pintu 8, gapura 5) memerlukan 29 blok.

## 6. Halaman luar samping
Di timur dan barat lahannya kosong. Halaman luar asli mengelilingi halaman dalam, jadi sisi barat, timur, dan utaranya bisa dibangun, sedangkan sisi selatannya tidak.

### Yang masuk rancangan, dan dasarnya

| No. | Bagian | Ukuran | Pusat lokal | Dasar nama | Dasar ukuran | Dasar letak |
|---:|---|---:|---|---|---|---|
| 1 | Dapur suci (神厨) | 9 × 35 | (2226, 1949) | Sumber sekunder | Peta modern | Sumber sekunder |
| 2 | Gudang suci (神库) | 9 × 35 | (2446, 1949) | Sumber sekunder | Peta modern | Sumber sekunder |
| 3 | Paviliun sumur barat (井亭) | 9 × 9 | (2226, 1922) | Sumber sekunder | **Asumsi desain** | Sumber sekunder |
| 4 | Paviliun sumur timur (井亭) | 9 × 9 | (2446, 1922) | Sumber sekunder | **Asumsi desain** | Sumber sekunder |
| 5 | "Bangunan sudut barat daya" | 13 × 29 | (2226, 1985) | **Asumsi desain** | Peta modern | Peta modern |
| 6 | "Bangunan sudut tenggara" | 13 × 29 | (2446, 1985) | **Asumsi desain** | Peta modern | Peta modern |
| 7 | Paviliun kurban (宰牲亭) | 9 × 9 | (2466, 1984) | Sumber sekunder | **Asumsi desain** | Sumber sekunder |
| – | Dua pintu samping | lebar 5 | X 2238 dan 2434 | Sumber sekunder | **Asumsi desain** | **Asumsi desain** |

**Cara membaca dasar bukti**
- **Sumber sekunder:** disebut oleh situs pemerintah kota, ensiklopedia, atau kutipan catatan Dinasti Qing, yang dibaca lewat ringkasan pencarian. Sumber-sumber itu tidak selalu sepakat, misalnya tentang letak dapur dan gudang.
- **Peta modern:** garis OpenStreetMap × 1,6. Nama bangunan 1 dan 2 dicocokkan dari letak dan bentuk, jadi belum pasti.
- **Asumsi desain:** tidak ada sumber. Nama bangunan 5 dan 6 hanya sebutan kerja; fungsinya tidak diketahui.
- Tidak satu pun merupakan bukti langsung untuk tahun 1790.

### Ukuran dan akses

| Hal | Hasil |
|---|---|
| Tembok luar | 239 × 93 blok; sekitar 40% dari luas skala penuh |
| Halaman barat dan timur | Lebar 27, termasuk tembok |
| Jalur di samping bangunan sudut | 13 blok |
| Jalur utara yang menghubungkan keduanya | 13 blok |
| Dari satu pintu samping ke pintu lainnya lewat halaman | Tersambung untuk jalur 5 blok |
| Kedua pintu samping dari jalur depan | Terjangkau |
| Jalan di selatan Di'anmen | Tetap 21 blok |
| Tabrakan dengan bukit, saluran, atau bangunan | Tidak ada |

### Jarak

| Bangunan | Ke aula | Ke gerbang |
|---|---:|---:|
| Dapur suci / gudang suci | 34 / 34 | 90 / 86 |
| Paviliun sumur barat / timur | 34 / 34 | 108 / 105 |
| Bangunan sudut barat daya / tenggara | 32 / 32 | 84 / 80 |
| Paviliun kurban | 55 | 102 |

- **Aturan umum 32 blok tidak berubah, dan pengecualian 23 blok tidak diperluas.**
- Antarsesamanya ada yang hanya 4–5 blok. Mereka diperlakukan sebagai bangunan pendukung kecil di dalam satu kompleks; klasifikasi itu asumsi desain.
- Drainase halaman samping belum dirancang. Itu pekerjaan blueprint, dan airnya tidak boleh dibuang ke saluran bukit tanpa menghitung ulang kapasitasnya.

### Gapura barat dan timur: `OPTIONAL / UNRESOLVED`
Pemilik memutuskan pada 23 Desember 2026 bahwa keduanya **tidak masuk rancangan utama**. Lahannya tidak dialokasikan, tidak digambar di denah akhir, dan tidak ada bangunan yang boleh digeser demi keduanya.

**Catatan uji, bukan alokasi lahan:** bentuk 5 × 27 blok pernah dicoba di (2208, 2019) dan (2472, 2019). Di sana tidak ada tabrakan, dan jalur 9 blok bisa lewat di lubang tengahnya. Lahan itu bebas dipakai untuk kebutuhan lain.

**Boleh dibuka kembali bila** ditemukan bukti historis tentang letak dan ukurannya, atau kebutuhan tata ruang yang kuat. Keduanya memerlukan persetujuan pemilik. Kedua pintu samping tetap masuk rancangan dan tidak bergantung pada gapura.

### Seluruh kebutuhan kompleks

| Bagian | Skala 1,6 | Keadaan |
|---|---:|---|
| Aula utama dan gerbang Shouhuang | 143 × 41; 43 × 23 | Terpenuhi |
| Halaman luar barat dan timur | lebar 22 | Masuk rancangan, 27 |
| Tujuh bangunan pendukung | tabel di atas | Masuk rancangan; sebagian nama dan ukuran asumsi desain |
| Dua pintu samping | – | Masuk rancangan; terbuka langsung ke jalur depan |
| Gapura barat dan timur | 27 × 5 | `OPTIONAL / UNRESOLVED`; lahan tidak dialokasikan |
| Halaman dalam | panjang 80 | **Dimampatkan** menjadi 24, atau 30% |
| Halaman luar utara | 29 | **Dimampatkan** menjadi 15 |
| Halaman luar selatan dan lapangan gapura | 70 dan 68 | **Tidak tertampung** |
| Gapura selatan | 27 × 5 | **Tidak tertampung**; bisa diwakili relief pada dinding penahan utara |
| Pintu utama selatan (砖城门) | belum bersumber | **Tidak tertampung** |
| Dua aula samping (配殿) | 23 × 39 dan 21 × 39 | **Tidak tertampung**; halaman hanya 34 blok |
| Dua paviliun prasasti (碑亭) | 17 × 17 | **Tidak tertampung**; muat secara fisik, tetapi hanya 3–4 blok dari aula |
| Dua aula sayap (朵殿) | 17 × 21 | **Tidak tertampung**; muat hanya bila dianggap menempel pada aula |

Paviliun prasasti dan aula sayap bisa ditampung bila Anda kelak menyatakannya sebagai bagian kompleks menurut `docs/29`. Itu tidak diusulkan sekarang, karena Anda membatasi pengecualian pada aula utama dan gerbang.

## 7. Jarak aula–gerbang
Tidak berubah: 24,00 blok sejajar grid, 24,04 bila keduanya mengikuti sumbu, dan paling kecil 23,18 bila hanya satu yang diputar. Blok kosongnya tidak pernah kurang dari 23. Batas 23 hanya berlaku untuk pasangan ini.

**Dasar tambahan:** `docs/29` menulis bahwa jarak 32 blok berlaku antarbangunan besar yang **berdiri sendiri**, sedangkan bangunan di dalam kompleks harus dinyatakan sebagai bagiannya. Aula dan gerbang Shouhuang adalah satu kompleks bertembok.

## 8. Pengorbanan yang tersisa

| Pengorbanan | Sebab |
|---|---|
| Halaman luar selatan, lapangan gapura, gapura dan pintu utama selatan | Tidak ada ruang di antara gerbang dan bukit |
| Aula samping, paviliun prasasti, dan aula sayap | Halaman dalam hanya 24 blok |
| Halaman dalam dimampatkan menjadi 30% dari skala istana | Sama |
| Nama atau ukuran sebagian bangunan pendukung belum bersumber | Ditandai sebagai asumsi desain |
| Lereng 1:2 terputus dua dinding | Pilihan Alternatif 2 |
| Halaman dan jalur 9 blok tanpa cadangan | Sama |
| Wanchun tidak melihat aula istana | Shenwumen lebih tinggi daripada bukit yang dimampatkan |

**Koreksi.** Versi sebelumnya menulis halaman dalam dimampatkan ke 48%. Itu angka blok per meter (24 blok untuk 50,2 m). Dibandingkan skala istana, 24 dari 80 blok adalah 30%.

## 9. Rekomendasi
1. **Pertahankan Alternatif 2** dan rancangan dinding baru sebagai rancangan awal.
2. **Jangan menyebut kompleks Shouhuang selesai.** Halaman luar samping sudah masuk rancangan; sisi selatan, aula samping, paviliun prasasti, dan aula sayap tidak.
3. **Catat bagian yang tidak tertampung sebagai pengorbanan desain** (`EXPANDED_CANON`), bukan sebagai pekerjaan yang tertunda.
4. **Kerjakan ADR-007 sebelum blueprint dinding.** Muka air moat menentukan apakah salurannya bekerja.

## 10. Mengulang perhitungan

```powershell
python final_audit.py --out .
```
```powershell
python -m unittest test_final_audit
```

## 11. Rujukan
1. Susunan kompleks: Pemerintah Kota Beijing, https://www.beijing.gov.cn/renwen/zt/sjc/jz/wtbm1/shd1/202101/t20210115_2220604.html, dan Baidu Baike, https://baike.baidu.com/item/寿皇殿/7864299 (isi hanya lewat ringkasan pencarian; Baidu adalah sumber sekunder)
2. Garis bangunan dan tembok: © OpenStreetMap contributors, ODbL 1.0, `SHOUHUANG_OSM_OUTLINES.json`. Nama bangunan samping dicocokkan dari letak dan bentuk, jadi belum pasti
3. `docs/29-SITE-SURVEY-AND-PLACEMENT-ENGINEERING-PRD.md`, bagian *Parcel clearance*
