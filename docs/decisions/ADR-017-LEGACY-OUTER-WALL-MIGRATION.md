# ADR-017 — Migrasi tembok luar lama

- Status: **Accepted**, pilihan A, disetujui pemilik pada 23 Desember 2026. Tanda arsip diterapkan di `stage-03-docs` pada 23 Desember 2026 (commit `b801741`, merge `2212de2`); `main` belum berubah
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: `docs/04`; blueprint 01; Stage 03 PRD 02, 08; ADR-002, 015, 016

## Konteks
Tembok `qing:capital/outer_wall` mengelilingi 4.001 × 3.201 blok dengan pusat dunia (24000, 0). Tebalnya 11, tingginya 37, puncak menaranya 49, dan gerbangnya empat. Panjang garis tengahnya 14.360 blok. Pada denah usulan, tembok ini menimbulkan 7 dari 12 tabrakan: dengan istana dan parit, danau, tembok Inner City di empat titik, serta jalan Qianmen. Tembok Imperial City usulan juga terpotong dan belum termasuk dalam hitungan itu. Belum ada bagian tembok yang dibangun.

## Pilihan yang dipertimbangkan

| | A. Arsipkan + pakai ulang standar desain | B. Pindahkan utuh | C. Pertahankan sebagian | D. Biarkan aktif |
|---|---|---|---|---|
| Isi | Catatan tetap, tidak dibangun; profil tembok dipakai untuk tembok baru | Cincin 4.001 × 3.201 digeser | Hanya bagian di dalam Outer City dibangun | Tidak ada perubahan |
| Kelayakan ruang | Tidak perlu ruang baru | **Tidak ada satu pun lokasi** di ibu kota yang bebas potongan | Muat | – |
| Tabrakan tersisa dari 7 | 0 | – | 1, dengan jalan Qianmen | 7 |
| Fungsi | Tembok kota baru punya bentuk yang sudah dirancang | Hanya mungkin di luar ibu kota | Lemah: tembok berbentuk U tanpa fungsi jelas | Istana Kandidat C tidak bisa dibangun |
| Validator V3 | Lolos | Belum diuji karena tidak layak | Belum diuji | Lolos |
| Risiko | Rendah | Tinggi | Sedang | Tinggi untuk masterplan |

**Catatan untuk C:** gerbang selatan lama berpusat di X 2500 dengan bukaan 17 blok, sedangkan poros baru di sana berada di sekitar X 2534. Gerbang itu tidak lurus dengan jalan 41 blok.

## Keputusan
**Pilihan A.** Catatan lama ditambah kolom arsip yang sama seperti ADR-016, dengan `archived_by: ADR-017`. Profil blueprint 01 menjadi kandidat standar untuk tembok Inner City dan Outer City.

## Kebutuhan ruang

| | Panjang | Tebal |
|---|---:|---:|
| Tembok luar lama | 14.360 | 11 |
| Tembok Inner City usulan, sisi dalam | 15.866 | 24, angka kerja |
| Tembok Outer City usulan, tiga sisi | 7.674 | 16, angka kerja |

Tembok baru sekitar 64% lebih panjang daripada tembok lama. Tebalnya perlu diputuskan: memakai 11 dari blueprint 01 menghemat blok, sedangkan 24 dan 16 belum punya sumber.

## Dampak

| Objek | Dampak |
|---|---|
| History Hall lama | Tidak berpindah. Bangunan ini tidak lagi di dalam tembok lama, tetapi di dalam tembok Inner City usulan, 49 blok dari sisi timurnya |
| Imperial Vault | Tidak berpindah dan tetap di dalam kota |
| Jalan lingkar | Sisi barat, timur, dan selatan dulu menjadi jalan patroli tembok; bisa menjadi jalan kota biasa. Sisi utara tetap bertabrakan dengan istana dan tetap `LEGACY / MIGRATION_PENDING` |
| Gerbang | Empat gerbang lama diarsipkan. Gerbang utara jatuh di dalam istana Kandidat C. Penggantinya Zhengyangmen, Xuanwumen, Chongwenmen, dan gerbang lain yang belum ditempatkan |
| Distrik | Enam distrik tidak berpindah. Militer, Administrasi, dan Taman berada di Inner City; Pasar dan dua permukiman di Outer City |
| Validator | Tetap memeriksa istana lama dan History Hall terhadap tembok lama. Pemeriksaan baru untuk tembok usulan perlu ditambahkan |

## Backup, migrasi, dan rollback
Prosedur, cadangan, dan rollback sama dengan ADR-016. Kedua ADR sebaiknya dijalankan dalam satu commit bila keduanya disetujui, tetapi bisa disetujui terpisah. Uji di salinan terpisah mencakup catatan tembok ini.

## Kriteria penerimaan
- Semua nilai lama sama dengan snapshot, dan blueprint 01 tetap utuh.
- Tabrakan tembok lama dengan denah usulan menjadi 0.
- Tembok baru punya dimensi yang disetujui sebelum blueprint dibuat.

## Rujukan
`11_MAP_GEOREFERENCE/legacy_migration_impact.py`, `docs/blueprints/01-QING-CAPITAL-OUTER-WALL.md`
