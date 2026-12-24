# Audit Konsistensi Dokumen — 23 Desember 2026

**Status:** rekomendasi `PROPOSED`. `CLAUDE.md` dan dokumen di bagian 1 dan 2 **tidak diubah**.

## 1. `CLAUDE.md`

| Baris | Isi sekarang | Masalah | Usulan |
|---|---|---|---|
| Canonical locations, Qing | Outer precinct 4.001 × 3.201; Forbidden City 1.201 × 901 | Keduanya `ARCHIVED_LEGACY` sejak ADR-016/017, tetapi masih tertulis sebagai lokasi kanonis | Beri tanda "ARCHIVED_LEGACY, do not build" dan rujuk ADR |
| Canonical locations, History Hall | 1.201 × 901 di (25.300, 0) | Status `LEGACY / MIGRATION_PENDING` tidak disebut | Tambah status |
| Execution sequence 4–6 | Aula Qing, ger Mongol, dan teka-teki kuil | Fokus sekarang hanya Qing dan tahapnya perencanaan | Tambah catatan fase; urutan asli tetap |
| Mandatory reading | Tidak menyebut Stage 03 atau `docs/decisions/` | Sesi baru bisa memakai geometri lama | Tambah dua rujukan |
| Execution sequence 1 | `docs/reports/INITIAL-REPOSITORY-AUDIT.md` | File itu tidak ada; hanya templatnya | Buat, atau rujuk laporan audit Stage 03 |

**Risiko bila dibiarkan:** `CLAUDE.md` dibaca paling awal dan mengikat setiap sesi. Sesi baru bisa menganggap istana lama masih harus dibangun.

**Teks yang diusulkan**, hanya menambah baris di bawah lokasi Qing:

```markdown
- Status since 2026-12-23: the outer precinct and Forbidden City above are `ARCHIVED_LEGACY` (ADR-016, ADR-017). Keep the records; do not build them. The History Hall and Imperial Vault are `LEGACY / MIGRATION_PENDING`.
- The new capital is planned in `QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/` and `docs/decisions/`. Its geometry is not canonical until its ADRs are Accepted.
```

## 2. Salinan geometri lama tanpa tanda arsip

ADR-016/017 menandai registri dan `fixed_sites`. Salinan ini di luar perubahan yang disetujui, jadi belum ditandai:

| Tempat | Isi | Usulan |
|---|---|---|
| `WORLD_LAYOUT_MASTER.json`, `regions.qing_empire.capital_core` | 4.001 × 3.201 | Tambah kolom arsip |
| `SITE_PLACEMENT_MASTER.json`, `landmark_checks` | Tembok luar dan istana lama | Tambah kolom arsip |
| `blueprints/blueprint-dimension-schedule.csv` | Delapan baris bangunan lama | Tambah kolom status |
| `docs/blueprints/12`, bagian tembok dan istana | Jadwal ruang dan material | Tambah catatan arsip |
| `docs/01-MASTER-PRD.md` | Ringkasan ukuran lama | Tambah catatan arsip |
| `INFRASTRUCTURE_NETWORK_MASTER.json`, `meridian_forecourt_connector` | Jalan ke gerbang yang diarsipkan | Lewat ADR jalan |

**Risiko:** generator yang membaca file tersebut tidak akan melihat `buildable: false`.

## 3. Pertentangan antar-dokumen

| Hal | Sumber yang bertentangan | Status | Diselesaikan lewat |
|---|---|---|---|
| Lebar jalan utama | `docs/04`: 41; Stage 03 PRD 02 dan 08: 48–64; `docs/19`: 17–25 | `UNRESOLVED` | ADR-006 |
| Akhir kronologi museum | `docs/06`: sampai masa kini; Stage 03 PRD 07 dan D-011: sekitar 1790 | D-011 `ACCEPTED`; `docs/06` belum disesuaikan | ADR-010 |
| Zona kota | `ZONE_LAYOUT.csv`: batas 4700; ADR-015: 5483 | `PROPOSED` | ADR-015 |
| Titik istana | `transform_palace_coordinates.py`: (2600, 3275); ADR-002: (2378, 3033) | `PROVISIONAL` | ADR-002 |
| Letak Vault | Blueprint 06: "sisi utara kompleks lama"; pada rencana baru di selatan Wumen | `LEGACY / MIGRATION_PENDING` | Catatan bersama ADR-004 |
| Drainase basement | Blueprint 06 mengutamakan pembuangan gravitasi; semua lantai berada di bawah permukaan air pembuangan | `BLOCKED` | ADR-007 |

## 4. Diperiksa, tanpa pertentangan baru
`README-FIRST.md`, `docs/15`, `docs/20`, `docs/24`, dan `docs/29`. Aturan margin 16 blok, jarak 32 blok, dan dua cadangan sebelum migrasi konsisten.

## 5. Alat

| Temuan | Usulan |
|---|---|
| `scripts/validate_pack.py` gagal di folder kerja karena membaca empat log kosong di `mod-java/build/`, yang diabaikan Git. Di klon bersih ia lolos | Lewati `mod-java/build/` dan `.gradle/` |
| `08_DATA/validate_proposal.py` menulis ulang `STATIC-VALIDATION-RESULTS.txt` setiap dijalankan | Tulis hanya bila diminta |
| Memulihkan bundle di Windows gagal tanpa dukungan path panjang | Sudah dicatat di ADR-016 |
