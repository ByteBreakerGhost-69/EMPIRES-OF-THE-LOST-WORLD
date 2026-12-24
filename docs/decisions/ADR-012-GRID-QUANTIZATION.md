# ADR-012 — Kuantisasi grid, pembulatan koordinat, dan ukuran ganjil/genap

- Status: **Accepted**, pilihan B (1.201 × 1.551), disetujui pemilik pada 23 Desember 2026 dengan ketentuan di bagian Keputusan
- Riwayat: Proposed, lalu Accepted; keduanya 23 Desember 2026
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: `docs/03`, `docs/04`, `docs/05`; Stage 03 PRD 01, 03, 10, 12; ADR-001, ADR-002, ADR-005, ADR-015

## Konteks
Istana direncanakan 1.200 × 1.550 blok dan ADR-001 menyerahkan soal ganjil atau genap ke ADR ini. ADR-005 juga menyerahkan cara merasterkan sumbu 2,2°. Tanpa aturan tunggal, satu titik bisa jatuh di dua blok berbeda, tergantung skrip dan bahasanya.

## Hasil audit: konvensi yang sekarang dipakai

| Hal | Data kanonis V3 | Skrip Stage 03 | Akibat |
|---|---|---|---|
| Batas | Minimum inklusif, maksimum eksklusif | Sama | Sejalan |
| Pusat | **Satu blok**; `min = pusat − (n−1)/2` | **Titik** di sudut blok | Selisih setengah blok |
| Ukuran situs bertempat tetap | **54 dari 54 dimensi ganjil** (27 catatan) | Genap: 1.200 × 1.550 | Bertentangan |
| Validator | Rumusnya hanya bisa dipenuhi ukuran ganjil | Tidak memeriksa | Istana genap tidak bisa didaftarkan |
| Pembulatan | Tidak diatur | Setengah menjauhi nol | Lokal dan dunia bisa berselisih 1 blok |
| Dunia | Bilangan bulat | Lokal + (21500, −5000) | Sejalan; transformasi belum kanonis |
| Rotasi | Tidak ada | `degrees west of north` positif | Perlu disebut tegas di data |
| Asal gambar | Tidak seragam: barat daya di sebagian dokumen | Barat laut | Perlu satu aturan |

`CLAUDE.md` melarang kotak batas manual yang meleset satu blok. Lebar jalan kanonis semuanya ganjil. Lebar jalan di Stage 03 PRD 02 (24–32 dan 48–64) memakai angka genap.

## Pilihan ukuran istana

| | A. 1.200 × 1.550 (ditolak) | **B. 1.201 × 1.551 (dipilih)** |
|---|---|---|
| Luas nominal | 1.860.000 | 1.862.751 |
| Pusat | Pertemuan empat blok | Satu blok, (2378, 3033) |
| Validator dan data kanonis | Tidak cocok | Cocok |
| Bukaan dan jalan berlebar ganjil di tengah tembok | Meleset 1 blok | Tepat |
| X pusat gerbang di ADR-005 | Tetap | Tetap |
| Simetri putar 180° | Sempurna | Sempurna |
| Simetri cermin setelah diputar | 932 blok berbeda | 960 blok berbeda |
| Sumbu jatuh tepat di antara dua blok | Tidak pernah | Sekali tiap 26 baris; ada aturannya |
| Jarak terdekat ke Vault / Taman Timur | 32,0 / 39,0 | 32,0 / 38,0 |
| Tabrakan dengan situs lama | 0 | 0 |
| Perubahan pada dokumen usulan | Tidak ada | Perlu penyelarasan |

Secara visual keduanya hampir sama. Perbedaannya ada pada cara membangun dan mencatatnya.

## Keputusan

### 1. Ukuran utama
**Forbidden City berukuran 1.201 blok (timur–barat) × 1.551 blok (utara–selatan), diukur pada muka luar tembok istana.**

- Pusat geometrisnya **satu blok** pada kedua sumbu. Di tiap sisi blok itu ada 600 blok timur–barat dan 775 blok utara–selatan.
- Simetri putar 180° wajib dipertahankan.
- Ukuran dihitung di kerangka istana, sebelum dipetakan ke grid.

Dasar definisinya: angka asli 753 × 961 m dari Museum Istana cocok dengan ukuran tembok hasil pengukuran peta, sekitar 751 × 962 m.

| Lapisan | Yang diukur | Ukuran | Status |
|---|---|---|---|
| Area istana | Di dalam muka dalam tembok | (1.201 − 2t) × (1.551 − 2t), dengan t = tebal tembok | Menunggu tebal tembok |
| Tembok istana | Antara muka dalam dan muka luar | Tebal t; uji memakai 9 | `UNRESOLVED` |
| **Footprint Forbidden City** | **Sampai muka luar tembok** | **1.201 × 1.551** | **`ACCEPTED`** |
| Jalur tanah | Antara tembok dan parit | Lebar 20; tepi luar 1.241 × 1.591 | Angka kerja |
| Moat (Tongzihe) | Air di luar jalur tanah | Lebar 80; tepi luar 1.401 × 1.751 | Angka kerja |
| Area luar | Di luar tepi luar moat | – | Bukan bagian ukuran istana |

**Tidak termasuk dalam 1.201 × 1.551:**
- **Badan gerbang yang menjorok.** Wumen, pada ukuran kerja, menjorok sekitar 140 blok ke selatan garis tembok.
- **Menara sudut** yang menonjol keluar dari tembok.
- **Moat, jalur tanah, dan jembatan.**
- **Barbikan.** Istana tidak punya barbikan dalam rencana ini. Barbikan Zhengyangmen adalah bagian tembok kota dan tetap `UNRESOLVED` di ADR-015.

Bila bentuk tembok yang dipilih nanti tidak siku, bagian ukuran ini dibuka kembali.

### 2. Kebijakan koordinat
1. **Jangkar adalah blok.** Titik geometrisnya berada di tengah blok, `+0,5`.
2. **Titik menjadi blok:** `floor(x)`.
3. **Tepi menjadi garis grid:** `floor(x + 0,5)`.
4. **Pembulatan bawaan bahasa pemrograman dilarang.**
5. **Pembulatan hanya sekali**, pada tahap kuantisasi akhir, dari nilai ideal. Tidak pernah saat transformasi.
6. **Footprint yang berpusat pada blok wajib ganjil.** Benda yang diikat pada satu muka, seperti tembok, pita air, dan zona, boleh genap.
7. **Asal gambar blueprint baru:** sudut barat laut-bawah.

Definisi matematis titik, tepi, pusat blok, dan batas ada di `GRID-QUANTIZATION-SPECIFICATION.md`, bagian 1.

### 3. Rotasi
1. **ADR-005 tetap standar resmi: 2,2°.** Bila ada perbedaan, ADR-005 yang berlaku.
2. **1:26 hanya perwakilan raster** yang mendekati sudut itu (2,2026°). Angka ini tidak boleh dicatat sebagai sudut resmi.
3. **Setiap struktur punya orientasi sendiri:** `GRID`, `AXIS`, atau `UNRESOLVED`. Tidak ada rotasi otomatis dan tidak ada nilai bawaan.

### 4. Perlindungan keputusan lama
- Koordinat Kandidat C, ADR-005, ADR-015, ke-27 catatan situs kanonis (54 dimensi), dan blueprint lama **tidak berubah** karena keputusan ini.
- Migrasi adalah **pekerjaan tersendiri**. Setiap langkahnya memerlukan diff, persetujuan, dan rollback.

## Alasan
- **Satu konvensi.** Ukuran ganjil mengikuti seluruh data kanonis. Pilihan A memerlukan pengecualian permanen atau perubahan validator.
- **Upacara berpusat pada blok.** Jalan 41 blok, bukaan 11 blok, dan takhta semuanya membutuhkan blok tengah.
- **Hasil yang sama di setiap bahasa.** Pembulatan bawaan Python, .NET, Java, dan JavaScript berbeda untuk nilai setengah. Rumus bilangan bulat 1:26 tidak bergantung pada itu.
- **Biaya kecil.** Selisihnya satu blok di dua sisi, dan semua jarak minimal tetap terpenuhi.

**Kelemahan pilihan B:** simetri cerminnya tidak lebih baik, dan sumbunya memerlukan aturan untuk kasus seri. Bila blueprint tidak memakai bukaan dan jalan ganjil, keunggulannya mengecil.

## Hubungan dengan ADR yang sudah diterima

| ADR | Pengaruh |
|---|---|
| ADR-001 | Skala monumental tetap; angka 1.200 × 1.550 di sana memang menunggu ADR ini |
| ADR-005 | Tetap 2,2°. Perwakilan 1:26 berselisih 0,19 blok di Yongdingmen |
| ADR-015 | Z 5483 tetap; garis itu adalah muka, jadi tidak terpengaruh ganjil atau genap |
| ADR-016/017 | Arsip lama tidak disentuh |

**Kandidat C tetap `PROVISIONAL`.** Angkanya tetap (2378, 3033), tetapi dibaca sebagai blok, bukan titik. Titik pusat ideal bergeser setengah blok ke timur dan selatan. Pengesahannya tetap di ADR-002.

## Kompatibilitas dan migrasi

| Hal | Aturan |
|---|---|
| Blueprint lama | Tidak diubah. Semua sudah ganjil dan sudah memakai blok pusat |
| Blueprint baru | Mengikuti spesifikasi; mencantumkan `quantization: ADR-012` |
| ID bangunan | Tetap. ID tidak memuat ukuran atau koordinat |
| Perubahan ukuran, jangkar, atau orientasi | Menaikkan `geometry_revision`; nilai lama disimpan |
| Koordinat | Simpan nilai lokal ideal, blok lokal, dan blok dunia |
| Ukuran genap yang sudah ada | Tidak diubah diam-diam; ditandai untuk ditinjau |

**Pekerjaan migrasi yang tercatat.** Tidak ada yang diterapkan oleh penerimaan ADR ini. Setiap baris menunggu diff dan persetujuan sendiri.

| Kelompok | File | Dampak |
|---|---|---|
| Teks | Stage 03 `README-FIRST.md`, PRD 01, PRD 03, daftar keputusan, legenda blueprint | Ukuran istana; asal gambar di PRD 01 |
| Data usulan | `CAPITAL_MASTERPLAN_PROPOSAL.json`, `PALACE_GATE_COORDINATE_EXAMPLE.json` | Ukuran, jangkar, sudut; bersama ADR-002 |
| Skrip | `transform_palace_coordinates.py`, `validate_proposal.py` | Pembulatan, jangkar blok, 1:26 |
| Skrip studi | Skrip di `11_MAP_GEOREFERENCE` yang memuat 1.200 × 1.550 | Jangkar titik menjadi blok |
| Kontrak data | Stage 03 PRD 10 | Kolom orientasi badan dan aturan pembulatan |
| Lebar jalan | Stage 03 PRD 02 dan 08 | Angka genap; diselesaikan di ADR-006 |
| Validator kanonis | `scripts/validate_pack.py` | Kotak batas bentuk miring tidak sama dengan ukurannya (1.259, bukan 1.201), jadi perlu kolom terpisah sebelum istana didaftarkan |

**Rollback:** `git revert` commit penyelarasan. Nilai lama tetap ada di riwayat dan di `QUANTIZATION_BEFORE_AFTER.csv`.

## Risiko dan konflik

| Risiko | Penanganan |
|---|---|
| Hasil studi lama memakai jangkar titik; selisih setengah blok | Hitung ulang saat penyelarasan. Simulasi menunjukkan semua jarak tetap aman |
| `snap` tertukar dengan `block_of` | Dua nama berbeda, uji otomatis |
| Blok seri di sumbu memecah simetri cermin satu blok, sekali tiap 26 baris | Aturan tetap: pilih timur |
| Badan gerbang diputar tanpa keputusan | Nilai `UNRESOLVED` memblokir pembangunan |
| Tembok miring tampak bergerigi | Anak tangga seragam 26 blok; perlu uji visual di game |
| Duanmen tepat 32 blok dari Vault | Muka utaranya tidak boleh bergeser ke utara; bila diputar, jaraknya melanggar (ADR-005) |
| Generator Java membagi bilangan negatif ke arah nol | Wajib `Math.floorDiv` |

## Yang tidak diputuskan di sini
Status Kandidat C, bentuk dan tebal tembok istana, arah badan semua gerbang, ukuran gerbang, lebar jalan, dan tiga tumpang tindih di ADR-015.

## Kriteria penerimaan
- Footprint pada muka luar tembok tepat 1.201 × 1.551 dengan satu blok pusat, dan simetri putar 180° sempurna.
- 23 uji di `test_grid_quantization.py` lolos.
- Hasil yang sama di Python, JavaScript, dan Java.
- Tidak ada tabrakan baru, dan jarak ke situs lama minimal 32 blok.
- Pusat gerbang paling jauh 0,5 blok dari sumbu.
- Uji visual segmen tembok 1:26 di dunia uji sebelum konstruksi.

## Rujukan
Folder `12_GRID_QUANTIZATION/` di paket Stage 03:
- `COORDINATE-ROUNDING-POLICY.md`, `GRID-QUANTIZATION-SPECIFICATION.md`, `ODD-EVEN-FOOTPRINT-COMPARISON.md`
- `grid_quantization.py`, `palace_quantization_simulation.py`, `test_grid_quantization.py`
- `QUANTIZATION_BEFORE_AFTER.csv`, `ODD_EVEN_COMPARISON.csv`, `ROUNDING_TEST_VECTORS.csv`

![Perbandingan](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/12_GRID_QUANTIZATION/ODD-EVEN-COMPARISON-MAP.svg)
