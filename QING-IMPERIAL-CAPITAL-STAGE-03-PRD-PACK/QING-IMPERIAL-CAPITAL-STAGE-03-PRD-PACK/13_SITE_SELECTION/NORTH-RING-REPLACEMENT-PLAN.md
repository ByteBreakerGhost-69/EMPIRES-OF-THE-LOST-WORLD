# Rencana Pengganti Jalan Lingkar Utara

**Status:** `PROPOSED`. Tidak mengubah `INFRASTRUCTURE_NETWORK_MASTER.json`.

![Rute pengganti](NORTH-RING-REPLACEMENT-MAP.svg)

## 1. Masalah
`qing:road/north_inner_ring` berjalan lurus di Z 3465, X 560–4440, selebar 11 blok. Jalan itu menembus moat dan istana Kandidat C. Statusnya sudah `LEGACY / MIGRATION_PENDING`.

## 2. Rute

| Titik | Lokal | Dunia | Sambungan |
|---|---|---|---|
| **A, mulai** | (560, 3465) | (22060, −1535) | Jalan lingkar barat lama |
| – | (1150, 3465) | (22650, −1535) | Akses distrik Militer, tetap dipakai |
| B | (1285, 3465) | (22785, −1535) | Belok ke utara |
| C | (1285, 1792) | (22785, −3208) | Sudut barat laut |
| – | (2330, 1792) | (23830, −3208) | Bertemu sumbu utama |
| D | (3311, 1792) | (24811, −3208) | Sudut timur laut |
| E | (3311, 3465) | (24811, −1535) | Belok ke timur |
| **F, akhir** | (4440, 3465) | (25940, −1535) | Jalan lingkar timur lama |

- **Panjang:** 7.226 blok, 1,86 kali jalan lama; sekitar 28 menit berjalan kaki.
- **Lebar:** 25 blok, ganjil sesuai ADR-012 dan sama dengan bulevar sekunder di `docs/04`.
- **Ruang pendukung:** 4 blok selokan dan peneduh di tiap sisi. Koridor totalnya 33 blok.
- **Arah:** sejajar grid. Sudut 2,2° tidak dipakai.

Ruas A–B dan E–F memakai garis jalan lama. Hanya 2.026 blok di tengah yang dipensiunkan.

## 3. Jarak bersih dari tepi koridor

| Objek | Blok |
|---|---:|
| Garis Imperial City (usulan) | 23,5 |
| Zona danau Xiyuan (usulan) | 58,5 |
| Menara Genderang, perkiraan letak dan ukuran | 70,5 |
| Jingshan (zona usulan) | 111,5 |
| Taman Timur | 168,5 |
| Moat istana | 197,5 |
| Militer | 268,5 |

Tidak ada footprint bangunan yang dilintasi.

## 4. Akses istana
- Akses utama lewat Wumen di selatan tidak tersentuh.
- Di (2330, 1792) rute memotong poros di utara Imperial City. Persimpangan ini menjadi jalan masuk dari utara menuju Shenwumen.
- Letaknya serupa Di'anmen Dongdajie sekarang, yang juga berada di antara Jingshan dan Menara Genderang. Kesamaan ini hanya soal urutan, bukan jarak.

## 5. Jalan utara Z 1640
Sketsa lama di Z 1640 jatuh di antara perkiraan kedua menara. **Z 1792 berada di selatan Menara Genderang**, jadi konflik itu hilang. Usulan ini menggantikan sketsa Z 1640 bila diterima.

## 6. Yang harus tersedia

| Kebutuhan | Letak | Status |
|---|---|---|
| Gerbang di tembok barat Inner City | Z 3465 | `UNRESOLVED`. Perkiraan letak Fuchengmen Z 3548, ketelitian sekitar 110 blok |
| Jembatan di atas kanal masuk usulan | (1285, 2800) | Bila kanal itu diterima |
| Persimpangan dengan poros | (2330, 1792) | Desain menunggu denah utara |

**Bila gerbang barat belum disetujui,** rute tetap berfungsi dari akses Militer (1150, 3465) sampai titik F. Yang hilang hanya sambungan ke luar tembok.

**Tidak diselesaikan di sini:** jalan lingkar barat dan timur masih terpotong tembok selatan di Z 5483 (ADR-015).

## 7. Migrasi dan rollback
Bila diterima, jalan lama ditandai arsip dan rute baru mendapat ID baru, lewat diff tersendiri. Rollback: `git revert` commit itu.
