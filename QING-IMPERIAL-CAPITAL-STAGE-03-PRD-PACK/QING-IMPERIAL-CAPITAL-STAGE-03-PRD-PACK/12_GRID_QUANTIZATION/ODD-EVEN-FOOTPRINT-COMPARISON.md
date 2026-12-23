# Perbandingan Footprint 1.200 × 1.550 dan 1.201 × 1.551

**Status:** bukti pendukung ADR-012 (`ACCEPTED`, 1.201 × 1.551). Simulasi saja; tidak ada blok yang dipasang.
**Yang diukur:** muka luar tembok istana, tanpa jalur tanah, moat, dan badan gerbang yang menjorok.
**Hitung ulang:** `python palace_quantization_simulation.py`

![Perbandingan](ODD-EVEN-COMPARISON-MAP.svg)

## 1. Dasar simulasi
- Jangkar Kandidat C (2378, 3033), tetap `PROVISIONAL`. Sumbu 1:26. Batas Z 5483 tetap.
- Situs lama, sumbu, parit (jalur tanah 20, air 80), dan letak gerbang diambil dari data proyek.
- Ukuran gerbang adalah angka kerja. Badan gerbang disimulasikan sejajar grid, kecuali Wumen yang mengikuti istana supaya uji jaraknya lebih ketat. **Ini bukan keputusan orientasi.**
- Tembok uji setebal 9 blok diambil dari blueprint 02 yang diarsipkan. Tebal tembok baru belum diputuskan.

## 2. Hasil

| Ukuran | 1.200 × 1.550 | 1.201 × 1.551 |
|---|---:|---:|
| Luas nominal | 1.860.000 | 1.862.751 (+0,15%) |
| Blok terisi setelah diputar | 1.860.060 | 1.862.703 |
| Titik pusat | (2378,0; 3033,0) | (2378,5; 3033,5) |
| Pusat berupa | Pertemuan empat blok | **Satu blok** |
| Kotak pembatas X | 1749–3007 | 1749–3008 |
| Kotak pembatas Z | 2236–3830 | 2236–3831 |
| Blok air parit | 478.376 | 478.722 |
| Skala terhadap istana asli, blok per meter | 1,594 × 1,613 | 1,595 × 1,614 |

### Simetri

| Uji | 1.200 × 1.550 | 1.201 × 1.551 |
|---|---:|---:|
| Tanpa pasangan saat diputar 180° | 0 | 0 |
| Tanpa pasangan, cermin kiri–kanan | 932 | 960 |
| Tanpa pasangan, cermin depan–belakang | 932 | 960 |
| Panjang anak tangga sisi panjang | Selalu 26 | Selalu 26 |
| Bukaan ganjil (5, 7, 11, 17) tepat di tengah tembok | **Tidak, selisih 1 blok** | Ya |
| Blok pusat untuk aula dan altar | Tidak ada | Ada |

- **Simetri cermin sempurna tidak mungkin** untuk bentuk miring, berapa pun ukurannya. Sekitar 0,05% blok berbeda, semuanya di tepi.
- Simetri putar 180° sempurna untuk keduanya.
- **Kelebihan ukuran genap:** sumbunya tidak pernah jatuh tepat di antara dua blok. Pada ukuran ganjil itu terjadi sekali setiap 26 baris dan diselesaikan oleh aturan tetap.

### Jarak

| Ruas | 1.200 × 1.550 | 1.201 × 1.551 |
|---|---:|---:|
| Wumen – Duanmen | 307 | 305 |
| Duanmen – Tian'anmen | 99 | 100 |
| Tian'anmen – Daqingmen | 692 | 693 |
| Daqingmen – Zhengyangmen | 291 | 290 |
| Zhengyangmen – Yongdingmen | 1.731 | 1.730 |
| Terdekat ke Vault lama | 32,0 | 32,0 |
| Terdekat ke Taman Timur | 39,0 | 38,0 |
| Tabrakan dengan situs lama | 0 | 0 |
| Pasangan di bawah 32 blok | 0 | 0 |

Tabrakan jalan Qianmen dan Temple of Heaven tidak termasuk; keduanya tidak bergantung pada ukuran istana.

## 3. Sebelum dan sesudah kuantisasi

Koordinat lokal. "Rencana" adalah nilai ideal sekarang. Tabel lengkap dengan selisih dan koordinat dunia ada di `QUANTIZATION_BEFORE_AFTER.csv`.

| Titik | Rencana | 1.200 × 1.550 | 1.201 × 1.551 |
|---|---|---|---|
| Pusat istana | (2378; 3033) | (2378, 3033) | (2378, 3033) |
| Tembok, sudut barat laut | (1748,69; 2281,60) | (1749, 2282) | (1749, 2282) |
| Tembok, sudut timur laut | (2947,81; 2235,54) | (2948, 2236) | (2949, 2235) |
| Tembok, sudut tenggara | (3007,31; 3784,40) | (3007, 3784) | (3008, 3785) |
| Tembok, sudut barat daya | (1808,19; 3830,46) | (1808, 3830) | (1808, 3832) |
| Parit luar, sudut tenggara | (3111,07; 3880,48) | (3111, 3880) | (3112, 3881) |
| Shenwumen, garis tembok | (2348,25; 2258,57) | (2348, 2259) | (2348, 2259) |
| Wumen, garis tembok | (2407,75; 3807,43) | (2407, 3807) | (2408, 3808) |
| Wumen, pusat badan | (2409,47; 3852,20) | (2410, 3852) | (2410, 3853) |
| Duanmen, pusat | (2426,09; 4284,77) | (2426, 4285) | (2426, 4284) |
| Tian'anmen, pusat | (2432,35; 4447,77) | (2432, 4448) | (2432, 4447) |
| Daqingmen, pusat | (2460,56; 5182) | (2461, 5182) | (2461, 5182) |
| Zhengyangmen, pusat | (2472,81; 5501) | (2473, 5501) | (2473, 5501) |
| Yongdingmen, pusat | (2540,58; 7265) | (2541, 7265) | (2541, 7265) |

- Titik sudut adalah garis grid terdekat, bukan blok pertama tembok.
- **X semua gerbang di poros sama dengan tabel ADR-005** pada ukuran ganjil.
- Z Duanmen dan Tian'anmen berkurang 1 bila kedalaman kerjanya 63 blok dan muka utaranya tetap. Dengan kedalaman 65, pusatnya kembali ke 4285 dan 4448. Kedalaman gerbang belum diputuskan.

## 4. Kemudahan membangun
- Bukaan, tangga, dan jalan di proyek ini hampir semuanya berlebar ganjil: 5, 7, 9, 11, 13, 17, 21, 31, dan 41 blok. Semua itu membutuhkan blok tengah.
- Kelima bukaan Meridian Gate lama selebar 11, 7, dan 5 blok, dan harus simetris terhadap sumbu.
- Ukuran 1.201 tetap mudah dibagi: 1 blok tengah ditambah 600 di tiap sisi.
- Ukuran 1.200 tepat 75 chunk, tetapi keuntungan itu hilang karena istana diputar dan jangkarnya tidak sejajar chunk.
