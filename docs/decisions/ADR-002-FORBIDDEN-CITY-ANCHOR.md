# ADR-002 — Titik jangkar Forbidden City

- Status: **Proposed**. Kandidat C `PROVISIONAL`; audit lokasi selesai, menunggu persetujuan pemilik proyek
- Tanggal: 2026-12-23, direvisi pada hari yang sama setelah audit lokasi
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 01, 02, 03, 14; ADR-001, 003, 005, 012, 015, 016, 017

## Konteks
Posisi istana ditunda sampai peta historis dicocokkan. Putaran pertama pencocokan sudah selesai dan skala sudah dipilih (ADR-001). Peta hanya memberi letak relatif. Karena istana diperbesar, jarak di sekitarnya harus dimampatkan, dan tidak ada satu titik yang "benar secara historis".

Aturan yang berlaku: istana tidak digeser ke utara secara spekulatif; vault dan History Hall lama tetap `LEGACY / MIGRATION_PENDING`; data kanonis tidak diubah.

## Pilihan yang dipertimbangkan

Semua dihitung dengan ukuran 1.201 × 1.551 pada muka luar tembok, sumbu 2,2°, dan batas selatan Z 5483. Semua situs lama tetap di tempat.

| | **C (disarankan)** | C-barat | C-utara | A, usulan paket | B, proporsi peta |
|---|---|---|---|---|---|
| Blok pusat | (2378, 3033) | (2341, 3033) | (2378, 2750) | (2600, 3275) | (2583, 3462) |
| Kelayakan | Layak | Layak | Layak | **Bertumpuk dengan Vault** | **Bertumpuk dengan Vault** |
| Jarak terkecil ke situs lama | 32 | 32 | 32 | 0 | 0 |
| Letak dari utara; asli 0,64 | 0,40 | 0,40 | 0,33 | – | – |
| Ruang di utara istana | 858 | 858 | 575 | – | – |
| Plaza sampai Z 5483 | 1.004 | 1.004 | 1.167 | – | – |
| Moat ke Taman Timur / Militer | 38 / 104 | 75 / 67 | 64 / 148 | – | – |
| Kelemahan utama | Tembok timur Imperial City sempit | Danau dan Shejitan harus mengecil | Proporsi lebih buruk | – | – |

**Tidak ada letak layak di selatan Z 3039** di seluruh Inner City selama Vault tetap. C hanya enam blok dari batas itu.

Pilihan lama yang dihitung pada 1.200 × 1.550 dan 2,5° tetap tersimpan di `11_MAP_GEOREFERENCE/PALACE_ANCHOR_ALTERNATIVES_REPORT.md`.

## Usulan keputusan
**Tetapkan Kandidat C sebagai lokasi final Forbidden City, dengan blok pusat lokal (2378, 3033), dunia (23878, −1967).**

| Hal | Lokal | Dunia |
|---|---|---|
| Blok pusat | (2378, 3033) | (23878, −1967) |
| Titik geometris | (2378,5; 3033,5) | (23878,5; −1966,5) |
| Rentang muka luar tembok | X 1749–3008, Z 2236–3831 | X 23249–24508, Z −2764 sampai −1169 |
| Rentang tepi luar moat, angka kerja | X 1645–3112, Z 2132–3935 | X 23145–24612, Z −2868 sampai −1065 |

**Syarat yang melekat:**
1. Berlaku selama Vault, Taman Timur, dan distrik Militer tidak dipindahkan. Bila berubah, ADR ini dibuka kembali.
2. Muka utara Duanmen tidak boleh melewati Z lokal 4253, untuk arah badan apa pun.
3. Rute pengganti jalan lingkar utara diterima sebagai arah. Rinciannya diputuskan di ADR jalan.
4. Letak 0,40 dari utara adalah ekspansi desain (`EXPANDED_CANON`), bukan proporsi historis.
5. Keputusan ini tidak mengesahkan ukuran atau arah gerbang, bentuk tembok, moat, atau garis Imperial City.

Riwayat titik, 23 Desember 2026:
1. (2600, 3275), usulan paket: tidak difinalkan atas permintaan pemilik.
2. (2380, 3050): dipilih pemilik sebagai kandidat utama.
3. (2378, 3033): koreksi disetujui pemilik agar jarak ke Vault minimal 32 blok. Status tetap `PROVISIONAL`.
4. Setelah ADR-012, angka yang sama dibaca sebagai blok pusat, bukan titik di sudut blok.

## Alasan dan bukti
Rinciannya di `13_SITE_SELECTION/SITE-SELECTION-AUDIT-REPORT.md`.
- **Aman:** tidak ada tabrakan. Jarak terkecil 32 blok, dari Duanmen ke Vault, diukur antarblok terluar.
- **Duanmen:** sejajar grid tepat 32 blok. Bila mengikuti sumbu, cukup digeser 4 blok ke selatan untuk tetap 32.
- **Hampir terbaik:** rasio tertinggi yang mungkin 0,402, sedangkan C 0,400.
- **Plaza lengkap:** 1.004 blok dari Tian'anmen sampai Z 5483, dengan Daqingmen dan plaza T.
- **Jalan utara:** rute pengganti 7.226 blok tidak menyentuh bangunan mana pun.

![Kandidat C](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/13_SITE_SELECTION/CANDIDATE-C-SITE-MAP.svg)

![Alternatif](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/13_SITE_SELECTION/SITE-ALTERNATIVES-MAP.svg)

## Akibat
- **Proporsi terbalik dari aslinya.** Dua pertiga ruang di poros kini berada di selatan istana; aslinya di utara.
- Jingshan, Menara Genderang, dan Menara Lonceng harus muat dalam 858 blok di utara.
- Vault berada di bawah plaza, dan atapnya rata dengan jalan upacara.
- Moat terputus di Wumen, sehingga memerlukan sumber di barat dan pembuangan di timur.
- Tembok timur Imperial City tidak muat di sela 38 blok dan perlu melingkari Taman Timur.

## Syarat sebelum status `Accepted`

| No. | Syarat | Keadaan |
|---:|---|---|
| 1 | Pemilik memilih titik kandidat | Selesai: (2378, 3033), `PROVISIONAL` |
| 2 | Batas selatan Inner City | Selesai: ADR-015, Z 5483 |
| 3 | Sudut dan ukuran istana | Selesai: ADR-005 dan ADR-012 |
| 4 | Istana lama dan tembok luar lama | Selesai: ADR-016 dan ADR-017 |
| 5 | Rute pengganti jalan lingkar utara | Tersedia sebagai usulan; menunggu persetujuan pemilik |
| 6 | Persetujuan tegas bahwa titik ini menjadi lokasi final | **Menunggu pemilik** |

## Migrasi dan rollback
Bila disetujui, nilai ini masuk ke file usulan lebih dulu, bukan ke master JSON. Data kanonis tetap memakai (24000, 0) sampai paket migrasi disetujui. Penyelarasan data usulan dan skrip menunggu diff tersendiri (ADR-012). Rollback: `git revert` commit penerimaan dan status `Superseded`.

## Kriteria penerimaan
- Wumen, Taihemen, dan tiga aula utama berada pada satu poros.
- Tidak ada tabrakan dengan situs yang dipertahankan, dan semua jarak minimal 32 blok antarbatas.
- Pusat gerbang paling jauh 0,5 blok dari sumbu.
- Skrip menghasilkan angka yang sama dari data yang sama.

## Rujukan
- `13_SITE_SELECTION/SITE-SELECTION-AUDIT-REPORT.md`, `NORTH-RING-REPLACEMENT-PLAN.md`, `site_selection_audit.py`
- `13_SITE_SELECTION/FOOTPRINT_COORDINATES.csv`, `BOUNDARY_DISTANCES.csv`, `SITE_ALTERNATIVES.csv`, `NORTH_RING_CLEARANCES.csv`
- `11_MAP_GEOREFERENCE/CANDIDATE_C_FINAL_AUDIT.md`, `candidate_c_audit.py` (perhitungan lama)
- `11_MAP_GEOREFERENCE/palace_anchor_alternatives.py`, `CONTROL_POINTS.csv`, `PALACE_MODERN_POSITIONS.csv`
- `STAGE-03-MASTER-AUDIT-REPORT.md`, bagian 5 dan 16
