# Analisis Tambahan ADR-002: Posisi Forbidden City

**Tanggal:** 23 Desember 2026
**Status:** rekomendasi, belum disetujui. Data kanonis tidak berubah dan tidak ada konstruksi.
**Hitung ulang:** `python palace_anchor_alternatives.py --search` (hanya membaca data)

> **Dikoreksi oleh `CANDIDATE_C_FINAL_AUDIT.md`.** Kotak Wumen di laporan ini terlalu pendek. Jarak Wumen ke Vault pada posisi C adalah 18 blok, bukan minimal 32. Panjang terbuka jalur upacara yang benar adalah 386 (A), 199 (B), dan 461 (C). Ukuran aula di bagian 7 adalah garis luar, bukan badan bangunan. Titik C kini dikoreksi menjadi (2378, 3033) dan diagram di bawah sudah memakai titik itu. Teks lainnya dibiarkan sebagai riwayat.

## 1. Rekomendasi

**Alternatif C: pusat istana lokal (2380, 3050), dunia (23880, −1950).** Istana, parit, dan Wumen berjarak minimal 32 blok dari Vault, Taman Timur, dan semua parcel Qing lama lainnya. Vault tidak perlu dipindahkan sekarang.

**Yang harus kamu setujui secara sadar:** C terletak 220 blok ke barat dan 225 blok ke utara dari usulan A. Sebelumnya kamu melarang pergeseran ke utara yang spekulatif. Pergeseran ini berasal dari pencarian menyeluruh, tetapi tetap membutuhkan izinmu.

## 2. Diagram konflik

![Diagram konflik A, B, dan C](PALACE-ANCHOR-CONFLICT-DIAGRAM.png)

Versi vektor: `PALACE-ANCHOR-CONFLICT-DIAGRAM.svg`.

## 3. Pencarian posisi

Diuji 127.300 titik jangkar dengan jarak 10 blok. Sebanyak 40.002 titik menjaga jarak 32 blok dari semua parcel Qing lama. Yang terdekat dengan A dan B adalah (2390, 3060). C dipilih sedikit di dalamnya supaya tetap aman bila sudut poros berubah dari 2,5° menjadi 2,2°.

| Arah lain | Hasil |
|---|---|
| Tetap di sekitar A atau B | Tidak ada posisi bebas konflik |
| Selatan Vault | Pusat harus di Z lokal sekitar 5.130 atau lebih; menabrak Forbidden City lama, History Hall, dan distrik lain |
| Bebas semua parcel, jauh ke selatan | Mulai Z sekitar 7.330, di luar inti historis |

Tidak ada kandidat yang bebas dari **tembok luar lama**. Pada A, B, dan C, sekitar 1.371 blok sisi utara tembok itu melewati istana dan parit.

## 4. Perbandingan

| | A (2600, 3275) | B (2583, 3462) | **C (2380, 3050)** |
|---|---|---|---|
| Pusat dunia | (24100, −1725) | (24083, −1538) | **(23880, −1950)** |
| Vault di bawah istana dan parit | 66% | 100% | **0%** |
| Taman Timur tertutup | 9% | 11% | **0%** |
| Bangunan di atas Vault | Wumen, tembok selatan | Wumen, Taihemen, Sungai Air Emas | **tidak ada** |
| Batas Inner City yang dipakai (Z) | 1750–4700 | 1750–4700 | 1400–4550 |
| Panjang terbuka jalur upacara | 412 | 225 | **487** |
| Bagian ruang di utara (peta: 0,68) | 0,54 | **0,68** | 0,55 |
| Lebar dibanding kedalaman Inner City (peta: sekitar 1,22) | 1,29 | 1,29 | **1,21** |

Panjang terbuka dihitung dari sisi selatan Wumen sampai tembok selatan Inner City, dikurangi badan Duanmen dan Tian'anmen.

**Catatan kejujuran:** angka C memakai batas zona Inner City yang digeser. A dan B juga bisa diberi ruang lebih dengan menggeser zona, tetapi tabrakannya dengan Vault dan Taman tetap ada.

### Ruang upacara
C terbaik, B terburuk. Pada B, Duanmen, Tian'anmen, dan gerbang kota berdesakan dalam ruang yang sempit.

### Proporsi historis
B paling dekat dengan peta untuk pembagian ruang utara–selatan. A dan C hampir sama. Semua pilihan menyimpang karena istana diperbesar. Bentuk Inner City pada C lebih dekat ke peta.

### Integrasi kompleks istana
Susunan di dalam tembok sama untuk ketiganya, karena seluruh istana bergerak sebagai satu bingkai. Pembedanya adalah situs di sekitarnya:
- A: gerbang utama, tembok, dan parit tidak bisa dikerjakan sebelum Vault dipindahkan.
- B: hampir seluruh pintu masuk upacara berada di atas Vault, termasuk sungai di atas ruang bawah tanah.
- C: istana bisa direncanakan utuh. Batas Inner City di Z=4550 juga tidak lagi membelah Forbidden City lama, History Hall, dan distrik administrasi.

## 5. Akibat desain bila C dipilih

1. **Batas zona berubah** pada usulan masterplan: Inner City Z 1400–4550, Northern Expansion Z 100–1400, Outer City Z 4550–6300. Zona sisi barat dan timur mengikuti. Total tetap 47.040.000 blok².
2. **Vault berada di bawah alun-alun selatan Wumen.** Selama Vault di sana, Duanmen dan Tian'anmen harus berdiri di selatan Z 4253. Tersisa sekitar 170 blok ruang terbuka untuk tiga jeda setelah Vault, ditambah alun-alun di atas Vault. Ini layak tetapi padat.
3. **Atap Vault ada di Y=64**, sama dengan permukaan alun-alun. Paving dan drainase di atasnya perlu desain khusus.
4. **Tembok timur Imperial City belum punya tempat.** Jarak parit ke Taman Timur hanya sekitar 48 blok. Taman lama kemungkinan masuk sebagian ke Imperial City, atau batas parcelnya diatur ulang.
5. **Poros upacara** memotong tembok selatan Inner City di X=2445, bukan X=2500.
6. **Jalan lingkar utara lama** dan tembok luar lama tetap perlu keputusan migrasi.

## 6. Bisakah Vault dipindahkan tanpa kehilangan data?

**Bisa.** Uji dilakukan di salinan terpisah:

| Pemeriksaan | Hasil |
|---|---|
| Pindah kaku ke lokasi uji untuk A dan C | Berhasil |
| Kolom registri yang berubah | 3 dari 23: titik pusat X, titik pusat Z, dan bounds |
| Ukuran 301 × 241 × 120, empat level, Y −56 sampai 64, dan program ruang | Tidak berubah |
| Validator V3 setelah pindah | Lolos, 463 pemeriksaan |
| Dikembalikan | Checksum file identik |

Lokasi yang diuji berada di utara parit, pada poros istana. Letaknya mempertahankan gagasan asli bahwa Vault ada di sisi utara istana, dan bisa menjadi satu proyek dengan taman Jingshan.

| Untuk | Pusat lokal | Pusat dunia |
|---|---|---|
| A | (2555, 2255) | (24055, −2745) |
| B | (2538, 2442) | (24038, −2558) |
| C | (2335, 2030) | (23835, −2970) |

**Batasnya:**
- Validator tidak memeriksa teks blueprint 06 atau tabrakan Vault dengan situs lain. Teks dan validator harus ikut diperbarui saat migrasi nyata.
- Pengecualian kedalaman 8 blok tetap belum disetujui di lokasi mana pun.
- Kaitan Vault dengan Jingshan adalah rancangan permainan, bukan fakta sejarah.

Pada C migrasi menjadi pilihan, bukan syarat. Rinciannya ada di ADR-003.

**Taman Timur:** pada A, taman harus bergeser 204 blok ke timur, sehingga tepinya mencapai X 4555 dan menembus batas Inner City di X 4400. Jadi pemindahan sederhana ke timur tidak cocok.

## 7. Ukuran aula utama

Ukuran diambil dari garis bangunan modern × 1,6, dibulatkan ke angka ganjil.

| Bangunan | Asli (m) | Skala monumental | Registri lama | Lama dibanding skala |
|---|---:|---:|---:|---:|
| Wumen | 191 × 109 | 305 × 175 | 161 × 91 | 0,53 × 0,52 |
| Taihemen | 72 × 53 | 115 × 85 | belum ada | – |
| Taihe Dian | 67 × 40 | **107 × 65** | 151 × 111 | 1,41 × 1,71 |
| Zhonghe Dian | 26 × 26 | 41 × 41 | 81 × 61 | 1,98 × 1,49 |
| Baohe Dian | 53 × 28 | 85 × 45 | 121 × 81 | 1,42 × 1,80 |
| Qianqing Gong | 52 × 28 | 83 × 45 | 141 × 91 | 1,70 × 2,02 |
| Jiaotai Dian | 22 × 22 | 35 × 35 | belum ada | – |
| Kunning Gong | 50 × 24 | 81 × 39 | belum ada | – |

Aula lama **terlalu besar**, sedangkan Wumen lama **terlalu kecil**. Dengan ukuran lama pada letak hasil peta:

| Jeda antarbangunan | Skala monumental | Ukuran lama |
|---|---:|---:|
| Qianqing Gong – Jiaotai Dian | 20 | **−3 (bertabrakan)** |
| Zhonghe Dian – Taihe Dian | 51 | 18 |
| Baohe Dian – Zhonghe Dian | 52 | 24 |

**Tinggi.** Sumber sekunder menyebut Taihe Dian 26,92 m ditambah teras 8,13 m, total 35,05 m. Pada skala 1,6 hasilnya sekitar 56 blok, dengan teras 13 blok. Teras 13 blok sama dengan blueprint lama, sedangkan tinggi total lama adalah 69. Tinggi Wumen menurut sumber sekunder 35,6–37,95 m, atau 57–61 blok; blueprint lama memakai 47. Angka tinggi ini perlu sumber resmi sebelum dipakai.

Garis bangunan bisa mengikuti atap atau lantai dasar, jadi selisih beberapa blok wajar. Sumber sekunder lain menyebut badan Taihe Dian 64 × 37,2 m.

**Rekomendasi:** pakai ukuran skala monumental untuk denah. Usulan resminya ada di ADR-014.

## 8. Keputusan yang masih membutuhkan persetujuanmu

| No. | Keputusan | Rekomendasi |
|---:|---|---|
| 1 | Posisi istana (ADR-002) | C, (2380, 3050), termasuk izin bergeser ke barat laut |
| 2 | Batas zona Inner City Z 1400–4550 | Setujui bersama C, hanya di file usulan |
| 3 | Vault (ADR-003) | Biarkan di tempat; migrasi disiapkan sebagai pilihan |
| 4 | Ukuran aula (ADR-014) | Denah skala 1,6 |
| 5 | Tinggi Taihe Dian: sekitar 56 atau tetap 69 | 56, setelah ada sumber resmi |
| 6 | Taman Timur dan tembok timur Imperial City | Atur ulang parcel pada tahap denah |
| 7 | Tembok luar dan jalan lingkar utara lama | Tandai `LEGACY / MIGRATION_PENDING` |
| 8 | Sudut poros 2,5° atau sekitar 2,2° (ADR-005) | C aman untuk keduanya |
| 9 | Ukuran istana 1.200 × 1.550 atau 1.201 × 1.551 (ADR-012) | Ganjil, agar ada blok tengah |

## 9. Sumber
- Letak dan ukuran bangunan: OpenStreetMap © kontributor OpenStreetMap, ODbL 1.0.
- Proporsi kota: Peta A dan titik kontrol di `HISTORIC_TO_GAME_COORDINATE_REPORT.md`; titik gerbang kota berselisih sekitar 150 m.
- Tinggi Taihe Dian (sekunder): https://m.gmw.cn/baijia/2021-08/07/35061112.html dan ringkasan pencarian lain; tinggi Wumen hanya dari ringkasan pencarian.
