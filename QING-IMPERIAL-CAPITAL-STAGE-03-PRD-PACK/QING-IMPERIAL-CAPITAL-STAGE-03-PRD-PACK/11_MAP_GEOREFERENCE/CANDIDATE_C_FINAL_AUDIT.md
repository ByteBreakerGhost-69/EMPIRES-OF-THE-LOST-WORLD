# Audit Kandidat C: Posisi Sementara Forbidden City

**Tanggal:** 23 Desember 2026
**Status Kandidat C:** `PROVISIONAL`. Kandidat utama pilihan pemilik, belum menjadi titik jangkar resmi.
**Batas pekerjaan:** tidak ada konstruksi, tidak ada perubahan data kanonis, dan Imperial Vault tetap di lokasi lama.
**Hitung ulang:** `python candidate_c_audit.py` dan `python candidate_c_audit.py --theta 2.2`

## 1. Kesimpulan

| Pemeriksaan | Hasil |
|---|---|
| Transformasi koordinat, 2,5° dan 2,2° | Lolos |
| Tabrakan dengan Vault dan Taman Timur | Tidak ada tabrakan |
| Jarak 32 blok dari Vault | **Tidak terpenuhi: 18 blok** |
| Proporsi terhadap peta Qing | Sebagian sesuai; istana terlalu ke utara dan terlalu besar terhadap kota |
| Jalur upacara dengan batas kota di Z=4550 | **Gagal** |
| Jalur upacara dengan batas kota di Z=5483 | Masuk akal, dengan akibat pada proporsi kota |
| Ukuran aula | Dikoreksi memakai angka resmi Museum Istana |
| Situs lama yang masih dilewati | Tembok luar, jalan lingkar utara, dan Forbidden City lama pada poros |

**Rekomendasi:** pertahankan C sebagai kandidat, dengan koreksi kecil ke **(2378, 3033)**, yaitu 2 blok ke barat dan 17 blok ke utara. Koreksi ini memulihkan jarak 32 blok. C belum siap menjadi jangkar resmi sebelum keputusan di bagian 9.

### Koreksi atas laporan sebelumnya
1. Jarak Wumen ke Vault dilaporkan 32 blok atau lebih. **Itu salah.** Titik berat bentuk U Wumen dipakai sebagai pusat kotaknya. Sayap Wumen sebenarnya menjorok lebih jauh ke selatan, dan jaraknya 18 blok.
2. Ukuran aula sebelumnya memakai garis OpenStreetMap, yang mencakup tepi atap atau lantai dasar. Badan bangunan lebih kecil.
3. Ruang untuk Duanmen dan Tian'anmen pernah disebut "layak tetapi padat". Hitungan itu belum memasukkan Zhengyangmen.

## 2. Blueprint

![Forbidden City, kandidat C](CANDIDATE-C-FORBIDDEN-CITY-TOPDOWN.png)

![Hubungan dengan Imperial City](CANDIDATE-C-IMPERIAL-CITY-CONTEXT.png)

Lembar 1 memuat 1.152 garis bangunan. Itu kondisi **masa kini** yang diskalakan, bukan denah 1790 dan bukan gambar siap bangun. Garis Chengqian Gong tidak bernama di data. Lembar 2 memuat batas dan zona usulan. Versi vektor tersedia dengan nama yang sama berakhiran `.svg`.

## 3. Koordinat dan transformasi

Rumus: `X = 2380 + (u−600)·cos θ + (v−775)·sin θ`, `Z = 3050 − (u−600)·sin θ + (v−775)·cos θ`. Dunia: `X + 21500`, `Z − 5000`. Translasi dunia masih berupa usulan.

| Titik | Lokal, 2,5° | Dunia, 2,5° | Dunia, 2,2° |
|---|---|---|---|
| Pusat | (2380,00; 3050,00) | (23880,00; −1950,00) | sama |
| Sudut barat laut | (1746,77; 2301,91) | (23246,77; −2698,09) | (23250,69; −2701,40) |
| Sudut timur laut | (2945,62; 2249,57) | (24445,62; −2750,43) | (24449,81; −2747,46) |
| Sudut tenggara | (3013,23; 3798,09) | (24513,23; −1201,91) | (24509,31; −1198,60) |
| Sudut barat daya | (1814,38; 3850,43) | (23314,38; −1149,57) | (23310,19; −1152,54) |
| Shenwumen, garis tembok | (2346,19; 2275,74) | (23846,19; −2724,26) | (23850,25; −2724,43) |
| Wumen, garis tembok | (2413,81; 3824,26) | (23913,81; −1175,74) | (23909,75; −1175,57) |
| Donghuamen | (3004,03; 3587,29) | (24504,03; −1412,71) | (24501,21; −1409,45) |
| Xihuamen | (1804,95; 3634,64) | (23304,95; −1365,36) | (23301,90; −1368,38) |
| Taihe Dian | (2384,28; 3193,95) | (23884,28; −1806,05) | (23883,53; −1806,03) |

Pemeriksaan: determinan 1, transformasi bolak-balik kembali ke titik awal, utara istana condong ke barat pada kedua sudut, dan rumusnya sama dengan skrip paket. Beda 2,5° dan 2,2° paling besar sekitar 5 blok, di sudut istana.

**Dua catatan teknis:**
- Skrip paket `transform_palace_coordinates.py` masih memakai jangkar lama (2600, 3275) secara tetap. Jangan dipakai untuk C.
- Aturan pembulatan paket bisa berselisih 1 blok antara lokal dan dunia. Bulatkan sekali di koordinat lokal (ADR-012).

## 4. Proporsi terhadap peta Qing

Peta A: 精繪北京圖, 1747–1776. Peta B: 京城全圖, 1830–1870. S1 dan S2 adalah dua pilihan batas selatan Inner City di bagian 6.

| Ukuran | Peta A | Peta B | Modern | C, S1 | C, S2 |
|---|---:|---:|---:|---:|---:|
| Pusat istana dari barat, bagian lebar Inner City | 0,50 | 0,50 | 0,53 | 0,47 | 0,47 |
| Pusat istana dari utara, bagian kedalaman Inner City | 0,61 | 0,61 | 0,64 | 0,52 | **0,40** |
| Lebar dibanding kedalaman Inner City | 1,18 | 0,97 | 1,22 | 1,21 | 0,93 |
| Lebar dibanding panjang istana | 0,73 | 0,85 | 0,78 | 0,77 | 0,77 |
| Lebar istana dibanding lebar Inner City | 0,11 | 0,13 | 0,11 | 0,32 | 0,32 |

- **Sesuai:** bentuk istana, urutan poros, sisi barat dengan danau, dan sudut barat daya Imperial City yang terpotong.
- **Menyimpang:** istana sekitar tiga kali lebih besar terhadap kota (akibat ADR-001) dan terletak lebih ke utara daripada di semua peta.
- Peta dibaca dari layar dan bersifat skematis; peta A berselisih rata-rata 142 m. Bandingkan arahnya, bukan desimalnya.

## 5. Ukuran bangunan

Faktor skala istana: **1,594 blok/m** timur–barat (1.200 ÷ 753) dan **1,613 blok/m** utara–selatan (1.550 ÷ 961). Semua hasil dibulatkan ke bilangan ganjil.

| Bangunan | Badan (m) | Badan (blok) | Garis luar (blok) | Registri V3 | Dasar badan |
|---|---:|---:|---:|---:|---|
| Wumen, menara gerbang | 60,05 × 25,00 | **95 × 41** | 303 × 175, bentuk U | 161 × 91 | Angka resmi |
| Taihemen | belum bisa diturunkan | – | 115 × 85, dengan lantai dasar | – | Luas resmi 1.300 m² |
| Taihe Dian | 64,1 × 37,1 | **103 × 59** | 107 × 65 | 151 × 111 | Luas resmi 2.377 m² |
| Zhonghe Dian | 24,2 × 24,0 | **39 × 39** | 43 × 43 | 81 × 61 | Luas resmi 580 m² |
| Baohe Dian | 49,9 × 24,9 | **79 × 41** | 85 × 45 | 121 × 81 | Luas resmi 1.240 m² |
| Qianqingmen | belum ada angka | – | 59 × 51 | – | Garis luar saja |
| Qianqing Gong | 50,8 × 27,5 | **81 × 45** | 83 × 45 | 141 × 91 | Luas resmi 1.400 m² |
| Jiaotai Dian | belum ada angka | – | 35 × 35 | – | Garis luar saja |
| Kunning Gong | belum ada angka | – | 79 × 39 | – | Garis luar saja |
| Shenwumen | belum ada angka | – | 183 × 41 | – | Garis luar saja |

**Cara menurunkan badan:** garis OpenStreetMap dikurangi tepi yang sama di semua sisi sampai luasnya sama dengan luas resmi. Untuk Taihe Dian hasilnya 64,1 × 37,1 m, hampir sama dengan 64 × 37,2 m dari sumber sekunder. Cara ini gagal untuk Taihemen karena garisnya mencakup lantai dasar dan tangga, jadi angkanya dibiarkan kosong.

**Garis luar** dipakai untuk memeriksa tabrakan; **badan** dipakai untuk denah.

### Tinggi resmi

| Bangunan | Meter | Blok (× 1,6) | Catatan |
|---|---:|---:|---|
| Taihe Dian, badan | 26,92 | 43 | |
| Teras tiga aula | 8,13 | 13 | Sama dengan blueprint lama |
| Taihe Dian, total | 35,05 | 56 | Registri lama 69 |
| Baohe Dian | 29,50 | 47 | Museum tidak menyebut apakah teras termasuk |
| Hongyi Ge / Tiren Ge | 23,8 / 25 | 38 / 40 | |
| Shenwumen, total | 31 | 50 | |
| Menara sudut | 27,5 | 44 | |
| Lantai gerbang Wumen | 12,00 | 19 | Tinggi total tidak tertulis di halaman museum |
| Qianqingmen | sekitar 16 | sekitar 26 | |
| Qianqing Gong, dari lantai teras | lebih dari 20 | lebih dari 32 | |

### Kondisi 1790 menurut Museum Istana
- Taiji Dian baru memakai nama itu pada akhir Qing. Untuk 1790 pakai **Qixiang Gong** (启祥宫). Ini menyelesaikan satu hal yang sebelumnya belum terverifikasi.
- Qianqing Gong yang ada sekarang dibangun pada 1798, dan Taihemen dibangun ulang setelah terbakar pada 1888. Keduanya bukan bukti langsung bentuk 1790.
- Taihe Dian memakai bentuk pembangunan ulang 1695, dan Tiren Ge dibangun ulang pada 1783. Keduanya sudah berdiri pada 1790.
- Yanxi Gong terbakar pada 1845, jadi bentuk sekarang tidak boleh dipakai untuk 1790.

## 6. Duanmen dan Tian'anmen

Garis luar masing-masing 189 × 63 blok. Vault menempati Z 3980–4221, dan kedua gerbang tidak boleh berdiri di atasnya.

| | Jarak asli | S1: tembok kota di Z 4550 | S2: tembok kota di Z 5483 |
|---|---:|---:|---:|
| Wumen – Duanmen | 288 m | 289 blok | 289 blok |
| Duanmen – Tian'anmen | 146 m | 63 blok | 99 blok |
| Tian'anmen – Zhengyangmen | 875 m | **39 blok** | 1.003 blok |
| Duanmen, Z | | 4253–4317 | 4253–4317 |
| Tian'anmen, Z | | 4380–4444 | 4416–4480 |

- **S1 tidak masuk akal.** Alun-alun Tian'anmen praktis hilang.
- **S2 masuk akal.** Jaraknya sekitar 0,7–1,15 blok/m, cukup seragam. Pusat X mengikuti poros: Duanmen 2434, Tian'anmen 2441, Zhengyangmen 2486.
- **Harga S2:** Inner City memanjang ke Z 1400–5483, dan istana menjadi jauh di sisi utara kota (0,40, sedangkan peta 0,61–0,64). Outer City juga harus digeser ke selatan.
- **Penghalang S2:** Forbidden City lama yang masih kanonis berada tepat di antara Tian'anmen dan Zhengyangmen.

Alternatif S3, yang **tidak** kuambil karena kamu sudah memilih C: menggeser istana 223 blok lagi ke utara. Duanmen lalu berada di utara Vault dan Vault berada di bawah halaman terbuka. Jaraknya 143, 305, dan 166 blok, dengan tembok kota tetap di Z 4550.

**Rekomendasi: S2**, sebagai usulan.

## 7. Pemeriksaan konflik

Pita istana memakai parit yang dikoreksi. Parit asli lebarnya 52 m dan dipisahkan dari tembok oleh jalur tanah sekitar 22 m. Pada C ruangnya cukup untuk jalur tanah 20 blok ditambah air 80 blok. Skala penuh (sekitar 115 blok) akan menyisakan hanya 16 blok dari Taman Timur.

| Objek | C (2380, 3050) | Koreksi (2378, 3033) | Status |
|---|---:|---:|---|
| Imperial Vault | **18** | 34 | Tidak bertabrakan; C di bawah aturan 32 |
| Taman Timur | 32 | 33 | Tepat di batas |
| Distrik militer | 104 | sekitar 102 | Aman |
| Forbidden City lama | 586 | lebih dari 586 | Tidak bertabrakan dengan istana, tetapi berada di poros |
| History Hall lama | 627 | lebih dari 627 | Aman |
| Distrik lainnya | 595 atau lebih | 595 atau lebih | Aman |

Angka kolom koreksi memakai ukuran ganjil 1.201 × 1.551. Dengan ukuran itu, C asli berjarak 31 blok dari Taman Timur.

| Jaringan | Hasil |
|---|---|
| Tembok luar lama | **Melewati istana**, 1.401 blok di sisi utaranya |
| Jalan lingkar utara lama | **Melewati istana** |
| Jalan, kanal, dan sungai Qing lama lainnya | Tidak menyentuh istana, parit, atau Wumen |
| Tembok timur Imperial City | Terjepit di ruang sekitar 32 blok antara parit dan Taman Timur |
| Tembok timur Inner City (S2) | Bersinggungan dengan History Hall lama, yang mencapai X 4401 |

### Bawah tanah
- **Vault lama:** Y −56 sampai 64, tidak berada di bawah istana, parit, atau gerbang. Letaknya di bawah alun-alun Wumen, dan atapnya sejajar permukaan. Fondasi Wumen dan parit harus dirancang bersama dinding Vault.
- **Pengecualian margin 8 blok** tetap belum disetujui.
- **Kompleks bawah tanah baru** (Treasury, History Hall, Archive) belum punya ukuran. Karena itu bebas konflik **belum bisa dinyatakan** untuk kompleks tersebut. Batas yang sudah diketahui: hindari Vault, parit, Sungai Air Emas, dan fondasi aula.

## 8. Konflik yang masih tersisa

| No. | Konflik | Tingkat | Usulan |
|---:|---|---|---|
| 1 | Jarak Wumen ke Vault 18 blok | Tinggi | Koreksi ke (2378, 3033) |
| 2 | Forbidden City lama di jalur upacara S2 | Tinggi | Status `LEGACY / MIGRATION_PENDING`; jalur tidak dibangun sebelum diputuskan |
| 3 | Tembok luar lama melewati istana | Tinggi | Sama seperti nomor 2 |
| 4 | Jalan lingkar utara lama melewati istana | Sedang | Rute pengganti pada denah jalan |
| 5 | Batas selatan Inner City | Tinggi | S2 |
| 6 | Tembok timur Imperial City terjepit | Sedang | Atur batas bersama Taman Timur |
| 7 | Tembok Inner City bersinggungan dengan History Hall lama | Sedang | Geser garis tembok timur pada S2 |
| 8 | Kompleks bawah tanah baru belum punya amplop | Tinggi | ADR-004 sebelum denah dibekukan |
| 9 | Drainase alun-alun di atas atap Vault | Sedang | Desain bersama ADR-007 |

## 9. Keputusan yang menunggu pemilik

1. Koreksi C menjadi (2378, 3033), atau tetap (2380, 3050) dengan jarak 18 blok dari Vault.
2. Batas selatan Inner City: S2 atau S1.
3. Status tembok luar, jalan lingkar utara, dan Forbidden City lama.
4. Ukuran badan aula pada ADR-014.
5. Tinggi Taihe Dian: 56 blok sesuai skala, atau tetap 69.
6. Sudut poros 2,5° atau 2,2° (ADR-005), dan ukuran ganjil (ADR-012).
7. Setelah semua itu: apakah C menjadi titik jangkar resmi.

## 10. Sumber

**Museum Istana (resmi), halaman bangunan** dengan pola `https://www.dpm.org.cn/explore/building/NOMOR.html`:
Wumen 236454, Taihemen 236439, Taihe Dian 236465, Zhonghe Dian 236464, Baohe Dian 236434, Qianqingmen 236473, Qianqing Gong 236472, Kunning Gong 236487, Shenwumen 236456, Tiren Ge 236453, Hongyi Ge 236491, menara sudut 236522, parit 236508, Taiji Dian 236475, Yanxi Gong 236535. Dibuka 23 Desember 2026.

**Garis bangunan:** OpenStreetMap © kontributor OpenStreetMap, ODbL 1.0. `PALACE_BUILDING_OUTLINES.json` adalah data turunan dan tunduk pada ODbL.

**Peta periode:** Academia Sinica Digital Atlas, A104000021 (British Library Maps S.T.P.485) dan A103000147 (Library of Congress 92682865).

**Belum ada sumber resmi:** tinggi total Wumen, ukuran badan Taihemen, Jiaotai Dian, Kunning Gong, dan Shenwumen, serta ukuran Duanmen dan Tian'anmen.
