# Dampak Batas Selatan Inner City di Z 5483

**Tanggal:** 23 Desember 2026
**Status:** `PROPOSED`. Pemilik memakai Z 5483 sebagai dasar perencanaan, bukan keputusan kanonis.
**Batas pekerjaan:** data kanonis tidak berubah, tidak ada konstruksi, dan Kandidat C tetap `PROVISIONAL`.
**Hitung ulang:** `python capital_concept_s2.py`, dan dengan `--theta 2.2`

## 1. Kesimpulan

| Pemeriksaan | Hasil |
|---|---|
| Target 5.000 × 10.000 blok | **Terpenuhi** |
| Jalur upacara dan plaza | **Masuk akal**, dengan Daqingmen sebagai gerbang antara |
| History Hall lama | Tidak bertabrakan, setelah tembok timur digeser 50 blok ke timur |
| Forbidden City lama | **Konflik**: seluruh plaza di selatan Tian'anmen melewatinya |
| Tembok luar lama | **Konflik**: memotong tembok Inner City di empat titik dan jalan Qianmen di satu titik |
| Gerbang samping kota | **Konflik akses**: Xuanwumen dan Chongwenmen tertutup parcel lama di utaranya |
| Proporsi kota | Menyimpang dari peta; ditandai `EXPANDED_CANON` |

## 2. Denah

![Denah ibu kota](CAPITAL-CONCEPT-S2-OVERVIEW.png)

![Jalur upacara](CAPITAL-CONCEPT-S2-SOUTH-AXIS.png)

## 3. Zona dan target ibu kota

Amplop tetap lokal 0–5.000 × 0–10.000, atau dunia X 21.500–26.500 dan Z −5.000–5.000.

| Zona | X | Z | Luas (blok²) | Perubahan luas |
|---|---|---|---:|---:|
| Perluasan utara | 100–4900 | 100–1400 | 6.240.000 | −21% |
| **Inner City** | 600–4450 | 1400–5483 | 15.719.550 | **+40%** |
| Perluasan barat | 100–600 | 1400–5483 | 2.041.500 | +38% |
| Perluasan timur | 4450–4900 | 1400–5483 | 1.837.350 | +25% |
| **Outer City** | 400–4540 | 5483–7250 | 7.315.380 | +9% |
| Penghubung barat | 100–400 | 5483–7250 | 530.100 | +10% |
| Penghubung timur | 4540–4900 | 5483–7250 | 636.120 | +33% |
| Perluasan selatan | 100–4900 | 7250–9900 | 12.720.000 | −26% |

Total 47.040.000 blok², sama dengan masterplan awal, tanpa tumpang tindih atau celah. Margin tepi 100 blok, atau 2.960.000 blok². Perubahan dihitung terhadap `ZONE_LAYOUT.csv` asli, yang tidak diubah.

**Dasar kedalaman Outer City:** 1.767 blok, yaitu jarak asli Zhengyangmen–Yongdingmen sekitar 3.120 m pada skala kota sekitar 0,57 blok/m. Ini usulan baru.

## 4. Jalur upacara dan plaza

Peta Qianlong 1747–1776 memperlihatkan plaza bertembok berbentuk T di selatan Tian'anmen, yang berakhir di **Daqingmen** (大清门). Museum Istana juga mencatat gerbang ini di poros, di dalam Zhengyangmen. Pada peta, Daqingmen berada sekitar 69% jarak dari Tian'anmen ke Zhengyangmen.

| Ruas | Ruang terbuka (blok) | Pusat X |
|---|---:|---|
| Wumen – Duanmen | 306 | 2433 |
| Duanmen – Tian'anmen | 99 | 2440 |
| Tian'anmen – Daqingmen | 692 | 2472 |
| Daqingmen – Zhengyangmen | 291 | 2486 |
| Zhengyangmen – Yongdingmen | 1.731 | 2563 |

| Ruang | Ukuran |
|---|---:|
| Lengan plaza T | 365 × 140 |
| Batang plaza T | 110 × 552 |
| Halaman Daqingmen – Zhengyangmen | 300 × 291 |
| Jalan Qianmen, mengikuti jalan utama 41 blok | 41 × 1.731 |

- Wumen ke Zhengyangmen sepanjang 1.536 blok, sekitar 6 menit berjalan kaki.
- PRD 04 meminta penanda setiap 500–800 blok. Ruas utara memenuhinya berkat Daqingmen. **Jalan Qianmen belum**: panjangnya 1.731 blok dan membutuhkan minimal dua penanda.
- Koridor timur–barat selebar 70 blok di selatan Tian'anmen (Z 4480–4550) bebas dari parcel lama.
- Poros bergeser 75 blok ke timur di sepanjang jalan Qianmen. Jalan harus mengikuti kemiringan itu.
- Lebar plaza dibaca dari peta skematis, jadi merupakan keputusan desain.

## 5. Konflik

| No. | Konflik | Tingkat | Usulan |
|---:|---|---|---|
| 1 | Forbidden City lama menutup lengan T, batang T, Daqingmen, dan halaman Zhengyangmen | Tinggi | ADR-016, disetujui, belum diterapkan |
| 2 | Tembok luar lama melewati istana, memotong tembok Inner City di sisi barat, timur, dan selatan, serta jalan Qianmen | Tinggi | ADR-017, disetujui, belum diterapkan |
| 3 | Xuanwumen (X 1466) menghadap distrik Administrasi, dan Chongwenmen (X 3584) menghadap History Hall. Jalan ke utara tertutup | Tinggi | Belokkan jalan ke celah X 1601–1900 dan X 3101–3200, atau migrasikan parcel |
| 4 | Jalan Qianmen melewati distrik Pasar lama | Sedang | Jadikan jalan pasar; lebarkan jalur tengah parcel dari 5 ke 41 lewat ADR |
| 5 | Tembok selatan memotong jalan lingkar barat, jalan lingkar timur, dan akses Administrasi | Sedang | Gerbang kecil atau rute baru |
| 6 | Tembok timur Inner City hanya 16 blok dari tembok luar lama sisi timur | Sedang | Selesai bersama nomor 2 |
| 7 | Tembok timur Inner City harus digeser dari X 4400 ke X 4450 | Rendah | Diterapkan di denah usulan ini |
| 8 | Zona Altar Pertanian dan Temple of Heaven belum punya koordinat dari peta | Sedang | Tetap `UNPLACED`; di denah hanya cadangan ruang |

**Yang tidak bertabrakan:**
- History Hall lama berjarak 49 blok dari tembok timur dan 32 blok dari tembok selatan.
- Zhengyangmen berjarak 32 blok dari Forbidden City lama, tepat di batas.
- Jalan upacara selatan lama masuk melalui Zhengyangmen, jadi bisa dipakai ulang.
- Tiga distrik selatan lama kini seluruhnya berada di Outer City. Sebelumnya 14% luasnya keluar dari zona itu.
- Outer City tidak menyentuh dataran banjir Sungai Timur.
- Tidak ada parcel lama yang terbelah oleh batas zona.

## 6. Perubahan proporsi: `EXPANDED_CANON`

| Ukuran | Peta Qing | Modern | Denah Z 5483 |
|---|---:|---:|---:|
| Lebar dibanding kedalaman Inner City | 1,18 | 1,22 | **0,94** |
| Letak istana dari utara | 0,61 | 0,64 | **0,40** |
| Letak istana dari barat | 0,50 | 0,53 | 0,46 |
| Kedalaman Outer City dibanding Inner City | – | 0,57 | **0,43** |
| Lebar Outer City dibanding Inner City | 1,13 | – | 1,08 |

Label yang dipakai:
- Semua zona perluasan: `EXPANDED_CANON`.
- Inner City dan Outer City: `HISTORICAL_CORE` untuk susunan dan nama, `EXPANDED_CANON` untuk ukuran, batas, dan proporsi.
- Skala istana, lebar plaza, dan jarak antargerbang: `EXPANDED_CANON`.

Label ini tertulis di `ZONE_LAYOUT_S2_PROPOSED.csv`. Teks permainan tidak boleh menyebut proporsi ini sebagai proporsi Beijing yang asli.

## 7. Dampak lain

- **Perluasan utara dan selatan mengecil** 21% dan 26%. Ruang taman, pasar besar, dan logistik di PRD 02 perlu dihitung ulang.
- **Kepadatan:** Inner City bertambah 4,5 juta blok². Program bangunan dan anggaran performa ikut naik.
- **Tembok kota lebih panjang:** Inner City memerlukan sekitar 15.900 blok keliling, dari 13.500 pada batas awal.
- **PRD yang perlu diperbarui bila disetujui:** PRD 02 (zona), 08 (tembok dan air), 14 (landmark), serta `ZONE_LAYOUT.csv`, `CAPITAL_MASTERPLAN_PROPOSAL.json`, dan validator paket. Validator paket saat ini mengunci angka zona lama.
- **Tidak terdampak:** posisi Kandidat C, Vault, 112 NPC, mod, dan data kanonis.

## 8. Yang belum terverifikasi
- Nama dan letak ketujuh gerbang Outer City; hanya Yongdingmen yang ditempatkan, pada poros.
- Ukuran asli plaza T dan Daqingmen, yang bangunannya sudah tidak ada.
- Tebal tembok kota: 24 blok untuk Inner City dan 16 untuk Outer City adalah angka kerja.
- Letak Xuanwumen dan Chongwenmen diambil dari rata-rata dua peta skematis.

## 9. Sumber
- 精繪北京圖, 1747–1776, Academia Sinica A104000021: plaza T, Daqingmen, dan gerbang selatan.
- 京城全圖, 1830–1870, Academia Sinica A103000147: Outer City dan gerbang selatan.
- Museum Istana, halaman Wumen: https://www.dpm.org.cn/explore/building/236454.html (Daqingmen di dalam Zhengyangmen).
- OpenStreetMap © kontributor OpenStreetMap, ODbL 1.0: jarak antargerbang modern.
