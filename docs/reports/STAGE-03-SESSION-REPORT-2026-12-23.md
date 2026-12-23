# Laporan Sesi Stage 03 — 23 Desember 2026

**Batas pekerjaan:** dokumentasi dan data saja. Tidak ada konstruksi, dunia Minecraft tidak disentuh, dan tidak ada push. `main` tidak berubah.

## Laporan 1 — Backup

| Hal | Hasil |
|---|---|
| Sumber | `D:\EMPIRES_OF_THE_LOST_WORLD_BACKUPS`, tidak diubah |
| Cadangan kedua | OneDrive pribadi pemilik, folder `EMPIRES_OF_THE_LOST_WORLD_BACKUPS_2026-12-23` |
| Bentuk | **2 file**: satu Git bundle dan `SHA256SUMS.txt`. Angka 3.949 adalah jumlah file **di dalam** bundle |
| Ukuran | 599.896.120 byte |
| SHA-256 bundle | `e49db99c2698ec783dc3dd06a0009cdce8d658a7a3638b93ada3b918203e67fd`, sama di sumber dan salinan lokal OneDrive |
| Penyalinan | Folder tujuan dan salinannya sudah ada sebelum sesi ini. Isinya diperiksa dan identik, jadi tidak disalin ulang |
| Uji pemulihan | Dari salinan OneDrive: 3.949 file, tree Git sama dengan `edb6fa1` |
| Sinkronisasi | Selesai pukul 11.31. OneDrive online mencatat bundle 599.896.012 byte; sebelumnya masih 0 byte |
| File sensitif | 3.924 objek dari seluruh riwayat dipindai dengan 12 pola rahasia dan pemeriksaan nama file. Tidak ada temuan |

**Batas verifikasi:**
- Di cloud yang dicocokkan adalah nama dan ukuran. SHA-256 belum dihitung dari file yang diunduh kembali.
- Kapasitas sisa OneDrive tidak bisa dibaca. Unggahan selesai, jadi ruangnya cukup untuk backup ini.
- Pemindaian mengenali pola umum; rahasia berbentuk tidak lazim bisa lolos.
- Bundle hanya berisi file yang terlacak Git, dan dibuat sebelum integrasi ini. Commit sesudahnya belum tercadang.

## Laporan 2 — Integrasi ADR

| Hal | Hasil |
|---|---|
| Sebelum | `stage-03-docs` di `edb6fa1` |
| Sesudah | Merge `2212de2`, berisi `b801741` |
| Checkpoint | Branch `checkpoint/stage-03-docs-before-adr-016-017` di `edb6fa1` |
| Perubahan | 11 file, **68 baris ditambah, 0 dihapus** |
| Nilai lama | Delapan catatan registri dan dua situs tetap identik setelah kolom arsip dilepas |
| Validator, klon bersih | 463 pemeriksaan sebelum, 466 sesudah, lolos |
| Validator, folder kerja | **Gagal**, sebelum dan sesudah, karena empat log kosong di `mod-java/build/` yang diabaikan Git |
| Rollback | Diuji pada merge asli di klon: tree kembali ke `f4eedc0f`, validator lolos |
| Aset terlindung | NPC, mod, Blender, file Mongol, dan `CLAUDE.md`: 0 perubahan |

File yang berubah: `UPGRADE_CHANGELOG.md`, `WORLD_LAYOUT_MASTER.json`, `blueprints/json/structure_registry.json`, `docs/04`, `docs/05`, blueprint 01, 02, 03, 04, dan 13, serta `scripts/validate_pack.py`.

Untuk membatalkan: `git revert -m 1 2212de2`.

**Insiden, sudah dipulihkan.** Saat gladi pertama, checkout ke folder sementara gagal dan perintah berikutnya berjalan di repository asli. Akibatnya:
- satu commit revert (`862836c`) masuk ke `stage-03-docs`;
- nama dan email Git lokal tertimpa.

Branch dikembalikan ke `edb6fa1` dan tree-nya cocok persis. Email dipulihkan ke alamat noreply yang dipakai semua commit sebelumnya. Nilai lokal yang lama tidak tercatat, jadi pemulihan ini berdasarkan riwayat commit. Tidak ada yang terkirim ke GitHub.

## Laporan 3 — Masterplan

### Status keputusan

| Status | Hal |
|---|---|
| `ACCEPTED` | ADR-001 istana monumental; ADR-016 dan ADR-017 pengarsipan; ibu kota 5.000 × 10.000; kronologi museum sampai sekitar 1790 |
| `PROVISIONAL` | Kandidat C, lokal (2378, 3033), dunia (23878, −1967) |
| `PROPOSED` | Batas Inner City Z 5483; rute jalan, kanal, dan gerbang tambahan; ukuran aula (ADR-014) |
| `LEGACY / MIGRATION_PENDING` | History Hall lama, Imperial Vault lama, jalan lingkar utara lama |
| `BLOCKED` | Kompleks bawah tanah baru: menunggu ADR-004 dan ADR-007 |
| `UNRESOLVED` | Sudut poros, lebar jalan utama, tebal tembok, batas timur Imperial City, kawasan altar, sumber air parit |

### Peta koordinat (lokal; dunia = X + 21500, Z − 5000)

| Elemen | X | Z | Status |
|---|---|---|---|
| Inner City | 600–4450 | 1400–5483 | `PROPOSED` |
| Outer City | 400–4540 | 5483–7250 | `PROPOSED` |
| Istana, pusat | 2378 | 3033 | `PROVISIONAL` |
| Vault lama | 2350–2651 | 3980–4221 | `LEGACY / MIGRATION_PENDING` |
| Duanmen / Tian'anmen | 2433 / 2440 | 4253 / 4416 | `PROPOSED` |
| Daqingmen / Zhengyangmen | 2472 / 2486 | 5172 / 5483 | `PROPOSED` |
| Xuanwumen / Chongwenmen | 1466 / 3584 | 5483 | `PROPOSED` |
| Yongdingmen | 2563 | 7250 | `PROPOSED` |
| History Hall lama | 3200–4401 | 4550–5451 | `LEGACY / MIGRATION_PENDING` |

Pusat X gerbang di poros memakai 2,5° dan bergeser sampai 22 blok bila 2,2° dipilih. Peta bergambar dan rincian tiap konflik ada di `11_MAP_GEOREFERENCE/CAPITAL_OPEN_CONFLICTS_REPORT.md`.

### Risiko geometri terbesar
1. Semua gerbang selatan bergantung pada sudut poros yang belum dipilih.
2. Tidak ada lantai bawah tanah yang bisa dikeringkan dengan gravitasi.
3. Kedua jalan ke utara hanya berjarak 4 blok dari parcel lama.
4. Parit belum punya sumber air.
5. Tiga salinan data geometri lama belum bertanda arsip; lihat audit konsistensi.

## Laporan 4 — Tahap berikutnya

Tahap berikutnya adalah **penguncian keputusan geometri**, bukan konstruksi:

| Urutan | Keputusan | Rekomendasi | Alasan urutan |
|---:|---|---|---|
| 1 | ADR-005, sudut poros | 2,2° | Menentukan letak semua gerbang selatan |
| 2 | ADR-015, batas Z 5483 | Terima | Dasar zona, tembok, dan jalan |
| 3 | ADR-012, lalu ADR-002 | Bulatkan sekali di koordinat lokal, lalu sahkan Kandidat C | Memerlukan 1 dan 2 |
| 4 | ADR-006 dan ADR jalan baru | Jalan utama 41; arsipkan dua jalan lama | Rute sudah ada sketsanya |
| 5 | Batas timur Imperial City dan tebal tembok | Lingkari Taman Timur; 17 dan 13 blok | Menentukan ruang jalan |
| 6 | ADR-007, lalu ADR-004 | Satu jaringan air; pompa ekuivalen untuk bawah tanah | Fondasi menunggu keduanya |
| 7 | Denah gabungan dan penampang | Istana, parit, Vault, dan plaza dalam satu gambar | Syarat gerbang G2 |

Setelah itu barulah prototipe 256 × 256 dengan segmen tembok miring dan kanal, sesuai gerbang G4.

Pekerjaan kecil yang bisa dilakukan kapan saja setelah disetujui: catatan status di `CLAUDE.md`, tanda arsip pada salinan data, dan perbaikan validator. Teksnya ada di `docs/reports/DOCUMENT-CONSISTENCY-AUDIT-2026-12-23.md`.

## Belum diuji
Tidak ada pengujian di dalam Minecraft pada sesi ini. Validasi statis bukan bukti bahwa ibu kota siap dibangun.
