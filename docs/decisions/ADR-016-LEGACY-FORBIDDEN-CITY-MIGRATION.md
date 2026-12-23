# ADR-016 — Migrasi Forbidden City lama

- Status: **Accepted**, pilihan A, disetujui pemilik pada 23 Desember 2026. Tanda arsip diterapkan di `stage-03-docs` pada 23 Desember 2026 (commit `b801741`, merge `2212de2`); `main` belum berubah
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: `docs/05`; blueprint 02, 03, 04, 13; Stage 03 PRD 01, 10; ADR-001, 002, 003, 015, 017

## Konteks
Forbidden City lama `qing:palace/forbidden_city_compound` tetap kanonis di dunia (24000, 0), 1.201 × 901 blok, dengan enam bangunan di dalamnya. Kompleks ini berada di jalur upacara usulan. Plaza T, Daqingmen, dan halaman Zhengyangmen menempati 165.170 blok², atau 15% parcelnya. Statusnya `LEGACY / MIGRATION_PENDING`. Tidak ditemukan kota Qing atau istana yang sudah dibangun, jadi migrasi ini hanya menyangkut data dan dokumen.

| Bangunan lama | Ukuran | Tetap disimpan |
|---|---:|---|
| Meridian Gate | 161 × 91 × 47 | Ya |
| Hall of Supreme Harmony | 151 × 111 × 69 | Ya |
| Hall of Central Harmony | 81 × 61 × 39 | Ya |
| Hall of Preserving Harmony | 121 × 81 × 53 | Ya |
| Palace of Heavenly Purity | 141 × 91 × 51 | Ya |
| Imperial Bell and Signal Tower | 33 × 33 × 73 | Ya |

## Pilihan yang dipertimbangkan

| | A. Arsipkan di tempat | B. Pindahkan utuh | C. Pakai ulang ID untuk istana baru | D. Biarkan aktif |
|---|---|---|---|---|
| Isi | Catatan tetap di koordinat lama, ditandai tidak untuk dibangun | Kompleks bergeser tanpa perubahan ukuran | Catatan lama menjadi revisi 1; ID yang sama menunjuk Kandidat C | Tidak ada perubahan |
| Tabrakan dengan denah usulan | Hilang (4 dari 12) | Hilang (4 dari 12) | Hilang (4 dari 12) | Tetap |
| Ruang | Lahan 1.082.101 blok² bebas | Ada tempat di perluasan utara atau selatan | Lahan bebas | – |
| Validator V3 | Lolos | **Gagal** 1 pemeriksaan | **Gagal** 1 pemeriksaan | Lolos |
| Blueprint lama | Tetap berlaku sebagai arsip | Tetap berlaku | Tidak cocok lagi dengan ID-nya | Tetap berlaku |
| Akibat permainan | Satu istana di ibu kota | Dua istana; perlu alasan cerita | Satu istana | Jalur upacara tidak bisa dibangun |
| Risiko | Rendah | Sedang: ruang perluasan dan biaya bangun | Sedang: riwayat ID membingungkan | Tinggi untuk masterplan |

**Contoh lokasi B:** pusat lokal (1200, 8575), dunia (22700, 3575), di perluasan selatan. Kompleks bergeser (−1.300, +3.575). Fungsi yang mungkin adalah istana persinggahan rekaan, berlabel `EXPANDED_CANON`.

**Pemanfaatan ulang desain** bisa digabung dengan A: aula lama menjadi pustaka modul untuk balai pemerintahan, kuil, atau kediaman bangsawan. Ukurannya tidak dipakai untuk aula istana baru (ADR-014).

## Keputusan
**Pilihan A, ditambah pemanfaatan ulang desain.**

Setelah disetujui, catatan lama hanya **ditambah** kolom: `lifecycle_status: ARCHIVED_LEGACY`, `buildable: false`, `geometry_revision: 1`, dan `archived_by: ADR-016`. Tidak ada nilai lama yang diubah. Istana baru memakai ID Stage 03 `qing:forbidden_city/*`, dengan tautan ke ID lama.

## Dampak

| Objek | Dampak |
|---|---|
| History Hall lama | Tidak berubah. Jaraknya 99 blok dari parcel istana lama. Bila parcel dibuka, sisi baratnya menghadap plaza kota |
| Imperial Vault | Tidak dipindahkan. Blueprint 06 menyebut letaknya di sisi utara kompleks lama; konteks itu perlu catatan karena Vault kini berada di selatan Wumen baru |
| Jalan | `meridian_forecourt_connector` kehilangan tujuan dan perlu diarsipkan bersama. `south_ceremonial_approach` bisa dipakai ulang melalui Zhengyangmen |
| Gerbang | Meridian Gate lama diarsipkan; Wumen baru memakai blueprint baru |
| Distrik | Tidak ada yang berpindah. Jarak terdekat setelah History Hall: Taman Timur 205, Pasar 249, Administrasi 299 blok |
| Lahan yang bebas | 85% parcel di luar plaza bisa menjadi kantor pemerintahan. Peta Qianlong menunjukkan deretan kantor di sisi plaza; nama dan letaknya belum diverifikasi |
| NPC, mod, aset Blender | Tidak terdampak. Kode mod tidak merujuk kompleks ini |

## Backup, migrasi, dan rollback

**Pelestarian yang sudah disiapkan:** `08_DATA/LEGACY_PALACE_AND_WALL_SNAPSHOT.json` (salinan persis catatan kanonis) dan `08_DATA/LEGACY_PRESERVATION_MANIFEST.csv` (checksum semua dokumen terkait).

**Prosedur, hanya setelah pemilik menyetujui:**
1. Pastikan Git bersih, lalu catat commit asal.
2. Buat cadangan lengkap dengan `git bundle create <file> --all`, periksa dengan `git bundle verify`, dan simpan di luar folder proyek. Ukurannya sekitar 573 MB. Simpan minimal dua salinan, sebaiknya satu di disk lain.
3. Uji pemulihan bundle ke folder baru dan cocokkan commit serta jumlah file. Di Windows pakai `git clone -c core.longpaths=true <bundle> <folder>`; tanpa itu checkout gagal karena path terlalu panjang.
4. Kerjakan di branch terpisah.
5. Tambahkan kolom arsip dalam satu commit: registri, `WORLD_LAYOUT_MASTER.json`, blueprint, PRD terkait, validator, dan changelog.
6. Jalankan validator dan bandingkan dengan snapshot. Hanya kolom arsip yang boleh berbeda.
7. Tunjukkan perbedaannya kepada pemilik sebelum digabung ke `main`.
8. Generator bangunan, bila sudah ada, wajib menolak catatan dengan `buildable: false`.

**Rollback:** `git revert` pada commit migrasi. Bila repository rusak, pulihkan dari bundle. Setelah ada dunia Minecraft, cadangan dunia juga wajib dibuat sebelum langkah ini.

**Hasil uji di salinan terpisah, 23 Desember 2026:** kolom arsip pada 8 catatan lolos 463 pemeriksaan; rollback menghasilkan file identik; bundle berhasil dipulihkan dengan isi yang sama, termasuk 115 file `.blend`.

## Kriteria penerimaan
- Semua nilai lama sama dengan snapshot.
- Tidak ada blueprint atau aset yang dihapus.
- Tabrakan dengan jalur upacara menjadi 0.
- Validator dan uji rollback lolos.

## Rujukan
`11_MAP_GEOREFERENCE/legacy_migration_impact.py`, `CAPITAL_S2_IMPACT_REPORT.md`
