# Laporan Pencocokan Peta Historis

**Tanggal:** 23 Desember 2026
**Dasar:** PRD 14, dan keputusan pemilik untuk menunda posisi Forbidden City sampai peta dicocokkan
**Status:** putaran pertama. Tidak ada koordinat game yang ditetapkan, dan registri serta data kanonis tidak diubah.

## 1. Kesimpulan

1. **Letak bangunan di dalam istana kini punya acuan terukur** untuk hampir semua bangunan bernama di registri, termasuk gerbang samping.
2. **Seluruh poros tengah kota miring, bukan hanya istana.** 19 landmark dari Yongdingmen sampai Menara Lonceng berada pada satu garis, 2,17° ke barat dari utara, dengan selisih terbesar 6,3 m di jarak 7,8 km.
3. **Kedua peta periode membenarkan susunan umum**, tetapi terlalu skematis untuk menentukan posisi bangunan satu per satu.
4. **Skala harus dipilih secara sadar (ADR-001).** Imperial City asli jauh lebih besar terhadap istana daripada di masterplan.

## 2. Sumber

| Kode | Sumber | Dipakai untuk | Status |
|---|---|---|---|
| Peta A | 精繪北京圖, 1747–1776, British Library Maps S.T.P.485, dilihat lewat Academia Sinica | Susunan Inner City dan Imperial City era Qianlong | Diukur |
| Peta B | 京城全圖, 1830–1870, Library of Congress 92682865, dilihat lewat Academia Sinica | Pembanding independen, termasuk Outer City | Diukur, kualitas rendah |
| Modern | OpenStreetMap, garis bangunan dan stasiun | Titik kontrol dan letak bangunan | Diukur |
| R-010 | Baratta & Magli (2021) | Pemeriksa silang sudut dan gerbang | Dibaca |
| R-004 | Halaman UNESCO Central Axis | Konteks poros | Dibaca; dokumen nominasinya ditolak (403) |
| R-006 | 乾隆京城全圖, sekitar 1750, NII/Toyo Bunko | Sumber terbaik untuk detail | **Tidak bisa diakses** (403) |

Peta A tidak punya skala dan hanya menggambar istana sebagai garis besar. Peta B lebih muda dari target 1790. Gambar peta tidak disimpan di repository.

## 3. Mutu pencocokan

| Pencocokan | Titik | Simpangan |
|---|---:|---|
| Poros istana, 11 bangunan | 11 | 2,17°, terbesar 1,4 m |
| Poros penuh kota | 19 | 2,17°, terbesar 6,3 m |
| Peta A, affine | 20 | RMS 142 m; uji keluarkan satu titik 168 m |
| Peta B, affine | 13 | RMS 217 m; uji keluarkan satu titik 290 m |

Titik peta dibaca dari layar, dengan ketelitian sekitar 1–2 piksel layar. Tujuh gerbang tembok kota diwakili stasiun kereta bawah tanah di dekatnya, dengan perkiraan selisih sekitar 150 m.

Pada percobaan pertama dipakai koordinat gerbang dari Wikipedia. Simpangannya mencapai 448 m karena koordinat itu bergeser terhadap OpenStreetMap. Data tersebut dikeluarkan dan diganti.

Kelas keyakinan menurut PRD 14:

| Hal | Kelas |
|---|---|
| Batas Imperial City dan danau barat dari Peta A | `C_MAP_REGISTERED_MEDIUM` |
| Susunan umum dari Peta B | `D_APPROXIMATE_RELATIONSHIP` |
| Letak bangunan dari OpenStreetMap | Acuan modern; belum menjadi bukti kondisi 1790 |

## 4. Letak di dalam istana

`u` dihitung dari tembok barat dan `v` dari tembok utara, sebagai bagian dari panjang tembok.

| Bangunan | u | v |
|---|---:|---:|
| Shenwumen | 0,50 | 0,01 |
| Imperial Garden | 0,50 | 0,10 |
| Kunning Gong | 0,50 | 0,19 |
| Jiaotai Dian | 0,50 | 0,23 |
| Qianqing Gong | 0,50 | 0,26 |
| Qianqingmen | 0,50 | 0,37 |
| Baohe Dian | 0,50 | 0,47 |
| Zhonghe Dian | 0,50 | 0,53 |
| Taihe Dian | 0,50 | 0,59 |
| Taihemen | 0,50 | 0,82 |
| Sungai Air Emas Dalam | 0,50 | 0,89 |
| Wumen | 0,50 | 1,01 |
| Enam Istana Timur | 0,62–0,70 | 0,14–0,26 |
| Enam Istana Barat | 0,30–0,37 | 0,14–0,25 |
| Huangji Dian | 0,89 | 0,30 |
| Taman Qianlong (Juanqinzhai sampai Guhuaxuan) | 0,83–0,84 | 0,06–0,19 |

Daftar lengkap ada di `PALACE_MODERN_POSITIONS.csv`. Ukuran tembok hasil pengukuran, sekitar 751 × 962 m, cocok dengan 753 × 961 m dari Museum Istana. Tidak ditemukan di data: Nan San Suo, gudang es, garis luar Taman Qianlong, dan Chengqian Gong.

### Gerbang samping

| Sumber | Letak dari utara |
|---|---:|
| Garis bangunan modern, Donghuamen | 0,86 |
| Garis bangunan modern, Xihuamen | 0,86 |
| Dihitung dari azimut 122° di makalah | 0,86 |
| Peta A | 0,66–0,67 |
| Peta B | 0,54 |
| Diagram paket Stage 03 | 0,60 |

Semua sumber menempatkan gerbang di selatan garis tengah. Acuan modern dan makalah sepakat di 0,86. **Usulan: v ≈ 0,86**, menunggu persetujuan. Diagram paket perlu dikoreksi.

## 5. Poros kota

| Ruas | Kemiringan ke barat |
|---|---:|
| Seluruh poros, 19 titik | 2,17° |
| Yongdingmen–Wumen | 2,25° |
| Shenwumen–Menara Lonceng | 2,07° |
| Tembok utara dan selatan istana | 2,7° |
| Tembok timur dan barat istana | 2,1° |
| Makalah R-010 | 2,5° |

Angka 2,5° dan 2,17° berbeda karena sisi istana tidak persis siku. Untuk **poros**, 2,17° lebih tepat pada data ini. Untuk ADR-005 ada dua pilihan: tetap 2,5° sesuai arah desain pemilik, atau memakai sekitar 2,2° (perbandingan 1:26). Keduanya mengharuskan jalan upacara ikut miring.

Kedua peta periode menggambar poros tegak lurus. Peta itu tidak bisa dipakai untuk membuktikan sudut.

## 6. Skala

| Hal | Terukur | Masterplan usulan |
|---|---|---|
| Imperial City | sekitar 2.350 × 2.870 m (±150 m) | 2.200 × 2.350 blok |
| Bagian Imperial City yang ditempati istana | sekitar 11% | 36% |
| Wumen ke Tian'anmen | 547 m, setara 877 blok pada skala istana | tersedia sekitar 375 blok dari tembok istana sampai batas |
| Shenwumen ke puncak Jingshan | 289 m, setara 463 blok pada skala istana | tersedia sekitar 375 blok |

Bentuk Imperial City di kedua peta **tidak persegi**: sudut barat dayanya terpotong. Masterplan memakai persegi.

Pilihan untuk ADR-001:

| Pilihan | Istana | Akibat |
|---|---|---|
| **A. Istana diperbesar, jarak di sekitarnya dimampatkan (disarankan)** | 1.200 × 1.550 | Sesuai arahan istana monumental; urutan bangunan tetap benar, jarak luarnya tidak |
| B. Satu skala untuk seluruh kota, sekitar 0,57 blok/m | sekitar 430 × 550 | Proporsi benar, tetapi istana jauh lebih kecil dari arahan pemilik |
| C. Istana diperkecil sebagian | misalnya 900 × 1.150 | Ruang Imperial City lebih lega; tetap ada pemampatan |

## 7. Syarat membuka kembali posisi istana

| Syarat dari laporan audit | Status |
|---|---|
| Minimal dua peta periode dibandingkan | Terpenuhi, dengan catatan mutu di bagian 2 |
| Titik kontrol dan residual tercatat | Terpenuhi |
| Gerbang samping punya sumber | Terpenuhi |
| Skala permainan dipilih (ADR-001) | Terpenuhi: istana monumental, 23 Desember 2026 |

Peta memberi letak relatif. Koordinat game baru bisa dihitung setelah titik jangkar dipilih; usulannya ada di `docs/decisions/ADR-002-FORBIDDEN-CITY-ANCHOR.md`.

## 8. Yang belum terverifikasi

- Peta Qianlong 1750 (R-006), sumber terbaik untuk denah tiap kompleks.
- Apakah letak bangunan modern sama dengan kondisi 1790, terutama yang dibangun ulang setelah 1790.
- Batas Inner City dan Outer City sebagai garis yang rinci.
- Hak pakai gambar kedua peta, bila nanti ingin disimpan atau ditampilkan.

## 9. File dan lisensi

| File | Isi |
|---|---|
| `CONTROL_POINTS.csv` | 30 titik kontrol, dalam meter terhadap 39,9168° LU, 116,3908° BT |
| `MAP_GEOREFERENCE_RESIDUALS.csv` | Simpangan tiap titik |
| `PALACE_MODERN_POSITIONS.csv` | Letak relatif bangunan |
| `evaluate_palace_anchor.py` | Membandingkan kandidat jangkar istana; tidak menulis file |
| `fit_control_points.py` | Menghitung ulang hasil; hanya menulis file bila diberi `--write` |

Koordinat modern berasal dari **OpenStreetMap © kontributor OpenStreetMap**, lisensi ODbL 1.0 (https://www.openstreetmap.org/copyright). Ketiga CSV memuat data turunannya, sehingga tunduk pada ODbL.

Sumber peta: https://digitalatlas.ascdc.sinica.edu.tw/digitalatlasen/map_detail.jsp?id=A104000021 dan https://digitalatlas.ascdc.sinica.edu.tw/digitalatlasen/map_detail.jsp?id=A103000147
