# ADR-003 — Migrasi Imperial Vault lama

- Status: Proposed, menunggu persetujuan pemilik proyek
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 01, 07, 10; `docs/blueprints/06-IMPERIAL-TREASURE-VAULT.md`; ADR-002

## Konteks
Vault `qing:vault/imperial_treasure_vault` berada di (24000, −900), 301 × 241 blok, Y −56 sampai 64. Pemilik menetapkan statusnya `LEGACY / MIGRATION_PENDING`. ADR ini menjawab apakah Vault bisa dipindahkan tanpa menghilangkan desain dan datanya. Great Imperial History Hall lama tidak bertabrakan dengan kandidat istana mana pun dan tidak dibahas di sini.

## Pilihan yang dipertimbangkan
1. **Biarkan di tempat.** Hanya mungkin bila istana memakai posisi C pada ADR-002.
2. **Pindah kaku** ke utara parit, pada poros istana. Diperlukan bila istana memakai posisi A atau B.
3. Rancang ulang atau gabungkan dengan kompleks baru. Mengubah desain lama, jadi tidak disarankan sekarang.

## Usulan keputusan
Pilihan 1. Pemilik menegaskan pada 23 Desember 2026 bahwa Vault tetap di lokasi lama. Pilihan 2 disiapkan sebagai prosedur cadangan.

## Alasan dan bukti
Uji di salinan terpisah: hanya 3 dari 23 kolom registri berubah (pusat X, pusat Z, bounds). Validator tetap lolos dengan 463 pemeriksaan, dan pengembalian menghasilkan file yang identik. Belum ada Vault yang dibangun, jadi tidak ada dunia yang harus dimigrasi.

## Aturan bila migrasi dijalankan
1. ID tetap `qing:vault/imperial_treasure_vault`; ID tidak dipakai ulang.
2. Ukuran, level, rentang Y, program ruang, dan aturan loot tidak berubah.
3. Penempatan lama disimpan sebagai catatan `legacy_placement` dengan commit asal dan alasan. `geometry_revision` dinaikkan.
4. Semua rujukan berubah dalam satu commit: `WORLD_LAYOUT_MASTER.json`, registri, jadwal CSV, blueprint 06, changelog, dan validator.
5. Validator ditambah pemeriksaan tabrakan Vault. Saat ini pemeriksaan itu tidak ada.

## Akibat
- Bila tetap di tempat, Vault berada di bawah alun-alun selatan Wumen. Duanmen dan Tian'anmen tidak boleh berdiri di atasnya.
- Pengecualian margin 8 blok **tidak** disetujui oleh ADR ini.

## Migrasi dan rollback
Rollback: kembalikan commit migrasi. Data lama tetap ada di riwayat Git dan di `legacy_placement`.

## Kriteria penerimaan
- Jarak minimal 32 blok dari istana, parit, Wumen, dan parcel lain.
- Perbandingan sebelum dan sesudah hanya menunjukkan perubahan penempatan.
- Validator lolos dan rollback sudah diuji.

## Rujukan
`11_MAP_GEOREFERENCE/PALACE_ANCHOR_ALTERNATIVES_REPORT.md`, bagian 6
