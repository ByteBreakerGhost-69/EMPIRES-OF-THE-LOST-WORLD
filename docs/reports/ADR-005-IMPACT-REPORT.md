# Laporan Penerimaan dan Dampak ADR-005

**Tanggal:** 23 Desember 2026
**Keputusan:** sumbu utama Forbidden City dan poros upacara memakai **2,2° ke barat dari utara geografis**. Status `ACCEPTED`.
**Sifat:** keputusan desain dari rekonsiliasi pengukuran modern, bukan kepastian historis untuk 1790.
**Batas:** hanya garis sumbu. Tidak ada badan bangunan yang diputar dan tidak ada koordinat kanonis yang berubah.

Path di bawah `[S3]` berarti `QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/`.

## 1. Sudah diubah

| File | Perubahan |
|---|---|
| `docs/decisions/ADR-005-PALACE-AXIS-ANGLE.md` | Status `Accepted`, batasan keputusan, pemisahan orientasi, dan nilai pembanding |
| `[S3]/STAGE-03-MASTER-AUDIT-REPORT.md` | Satu catatan riwayat keputusan |

Draf sebelumnya menerapkan 2,2° pada semua bangunan di dalam istana. Itu sudah dihapus; label kerangka kini hanya berarti cara menghitung letak.

## 2. Perlu diselaraskan: teks, diff siap, belum diterapkan

Diff: `docs/reports/ADR-005-PROPOSED-ALIGNMENT.patch` (6 file, 11 baris ditambah, 8 dihapus). Diuji di klon bersih; validator tetap lolos.

| File | Isi yang diselaraskan |
|---|---|
| `[S3]/01_GOVERNANCE/00-PACK-CHARTER-AND-DECISION-REGISTER.md` | D-007 dan daftar nilai desain |
| `[S3]/01_GOVERNANCE/01-REPOSITORY-AUDIT-AND-MIGRATION-ADR.md` | Sudut istana |
| `[S3]/README-FIRST.md` | Arah yang disetujui dan aturan sumbu |
| `[S3]/02_MASTERPLAN/14-HISTORICAL-MAP-GEOREFERENCE-AND-PLACEMENT-PRD.md` | Catatan di bagian 5; teks lama dipertahankan |
| `[S3]/03_FORBIDDEN_CITY/03-FORBIDDEN-CITY-SITE-AND-TOP-DOWN-BLUEPRINT-PRD.md` | Baris orientasi; rumus transformasi belum diubah |
| `[S3]/10_REFERENCES/HISTORICAL-REFERENCES-AND-PROVENANCE.md` | Hasil baca R-010, termasuk 2,33° di Tabel 2 |

## 3. Perlu diselaraskan: menunggu keputusan lain

File berikut memuat 2,5° **bersama** titik istana lama (2600, 3275) atau aturan yang belum disahkan. Mengubah sudutnya saja akan mencampur dua rancangan.

| File | Menunggu |
|---|---|
| `[S3]/08_DATA/CAPITAL_MASTERPLAN_PROPOSAL.json` | ADR-002, ADR-012 |
| `[S3]/08_DATA/transform_palace_coordinates.py` | ADR-002, ADR-012 |
| `[S3]/08_DATA/validate_proposal.py` (titik istana tertulis tetap) | ADR-002 |
| `[S3]/08_DATA/PALACE_GATE_COORDINATE_EXAMPLE.json` | ADR-002, ADR-012 |
| `[S3]/03_FORBIDDEN_CITY/03-…-BLUEPRINT-PRD.md`, bagian rumus dan kotak pembatas | ADR-002, ADR-012 |
| `[S3]/05_ARCHITECTURE/10-BUILDING-LANDMARK-REGISTRY-AND-DATA-CONTRACT.md` | ADR-009. Contohnya memberi `orientation_degrees: 2.5` pada aula; perlu kolom terpisah untuk letak di sumbu dan arah badan |
| `[S3]/09_BLUEPRINTS/FORBIDDEN-CITY-TOP-DOWN-BLUEPRINT-LEGEND.md` | Gambar ulang setelah ADR-002 |
| `[S3]/09_BLUEPRINTS/FORBIDDEN-CITY-TOP-DOWN-SCHEMATIC.svg` | Sama |
| `[S3]/09_BLUEPRINTS/CAPITAL-OVERALL-MASTERPLAN-SCHEMATIC.svg` | Sama |
| `[S3]/11_MAP_GEOREFERENCE/evaluate_palace_anchor.py` (nilai bawaan `THETA`) | Izin mengubah skrip. Dipakai tujuh skrip lain; sementara ini jalankan dengan `--theta 2.2` |
| Tulisan 2,5° yang tetap di `candidate_c_blueprint.py` dan `palace_anchor_alternatives.py` | Bersama skrip di atas |
| Gambar di `[S3]/11_MAP_GEOREFERENCE/`: `CANDIDATE-C-*`, `CAPITAL-CONCEPT-S2-*`, `CAPITAL-ROUTES-AND-WATER-PROPOSED.svg` | Digambar ulang setelah nilai bawaan diubah |
| `[S3]/11_MAP_GEOREFERENCE/CANDIDATE_C_FINAL_AUDIT.md`, `CAPITAL_S2_IMPACT_REPORT.md`, `CAPITAL_OPEN_CONFLICTS_REPORT.md` | Angka utamanya memakai 2,5°. Diperbarui bersama gambar |
| `docs/decisions/ADR-002`, `ADR-015` | Diperbarui saat keputusannya dibahas |

## 4. Dipertahankan apa adanya

| File | Alasan |
|---|---|
| `[S3]/11_MAP_GEOREFERENCE/AXIS_*`, `AXIS-*`, `axis_*.py` | Data mentah, residual, ketidakpastian, dan pembanding ADR-005 |
| `CONTROL_POINTS.csv`, `MAP_GEOREFERENCE_RESIDUALS.csv`, `PALACE_MODERN_POSITIONS.csv`, `HISTORIC_TO_GAME_COORDINATE_REPORT.md` | Catatan penelitian. Satu label perlu koreksi terpisah: Yongdingmen tertulis `SURVIVING STRUCTURE`, padahal bangunan 2004 |
| `PALACE_ANCHOR_ALTERNATIVES_REPORT.md` dan diagramnya, `LEGACY_VS_PROPOSED_CONFLICT_MATRIX.csv` | Riwayat analisis pada 2,5° |
| `[S3]/01_GOVERNANCE/13-CLAUDE-CODE-OPUS-5-6-START-PROMPT.md` | Dokumen asli sebagaimana diterima; menyebut 2,5° sebagai hipotesis |
| `docs/reports/STAGE-03-SESSION-REPORT-2026-12-23.md` | Laporan sesi lama |

## 5. Diperiksa dan tidak terdampak
`CLAUDE.md`, `WORLD_LAYOUT_MASTER.json`, `SITE_PLACEMENT_MASTER.json`, `INFRASTRUCTURE_NETWORK_MASTER.json`, registri struktur, semua blueprint lama, `mod-java/`, dan aset 112 NPC. Tidak satu pun menyebut sudut poros.

## 6. Hasil validator dan uji konsistensi

| Uji | Hasil |
|---|---|
| Validator paket, klon bersih | **Lolos**, 466 pemeriksaan |
| Validator paket, folder kerja | Gagal hanya karena empat log kosong di `mod-java/build/`, yang diabaikan Git |
| Validator usulan Stage 03 | Lolos; masih menguji rancangan lama (2600, 3275) pada 2,5° |
| Jarak antarstruktur pada 2,2° | 134 pasangan, tidak ada di bawah 32 blok |
| Zona ibu kota | 47.040.000 blok², tanpa tumpang tindih |
| 21 titik di sumbu | Paling jauh 0,50 blok dari garis 2,2° |
| Tembok kota dan grid jalan | Tidak ada yang bergeser |
| 88 koordinat lokal ke dunia | Tidak ada kesalahan |
| Enam berkas penelitian | Dihasilkan ulang dan identik |
| Rollback | Kembali persis ke keadaan sebelumnya |

Klon bersih hanya memuat berkas teks; gambar dan model tidak ikut disalin. Semua ini uji statis, dan belum ada uji di dalam Minecraft.

## 7. Keputusan geometri berikutnya yang memerlukan persetujuan

| Urutan | Keputusan | Rekomendasi | Mengapa sekarang |
|---:|---|---|---|
| 1 | Terapkan diff di bagian 2 | Terapkan | Dokumen paket masih menyebut 2,5° |
| 2 | ADR-015, batas selatan Inner City Z 5483 | Terima | Menentukan letak Zhengyangmen dan zona |
| 3 | ADR-012, pembulatan dan ukuran ganjil atau genap | Bulatkan sekali di koordinat lokal | Diperlukan sebelum titik istana disahkan; draf belum ditulis |
| 4 | ADR-002, Kandidat C (2378, 3033) | Terima setelah 2 dan 3 | Membuka penyelarasan bagian 3 |
| 5 | Arah badan Duanmen dan jaraknya ke Vault lama | Buat studi khusus: sejajar grid 32,0 blok; diputar 28,4 blok; atau geser ke selatan | Melanggar batas 32 bila diputar |
| 6 | Bentuk tembok istana | Siku, demi kesederhanaan bangun; catat sebagai penyederhanaan | Menentukan sudut tembok dan parit |
| 7 | Jalan utara Z 1640 | Pindahkan setelah Menara Genderang dan Lonceng punya letak | Sekarang jatuh di antara keduanya |

Nomor 5, 6, dan 7 adalah pekerjaan tersendiri dan tidak diselesaikan oleh ADR-005.
