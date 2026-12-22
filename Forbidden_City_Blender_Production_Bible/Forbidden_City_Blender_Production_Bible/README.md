# Forbidden City NPC — Blender 3D Production Bible

## Apa paket ini
Paket produksi untuk mengubah proyek referensi karakter Minecraft/voxel Dinasti Qing menjadi **library karakter 3D yang dapat diedit di Blender**. Paket berisi ZIP sumber asli, dokumentasi setiap gambar, 237 PRD modular, aturan visual/sejarah, spesifikasi model dan rig, serta starter scripts.

## Temuan dari audit sumber
- 78 file gambar JPEG; semua file sumber dipertahankan.
- 133 folder dalam arsip, termasuk 28 folder kosong.
- Gambar merupakan lembar referensi karakter 2D, bukan model 3D. Contact sheet memperlihatkan karakter voxel dengan beberapa sudut pandang/pose, juga lembar pose sujud/penghormatan.
- Ada konflik nama yang perlu dicek: folder `金士松` berisi file `舒常.jpeg`.
- Beberapa tokoh muncul lintas kategori; gunakan master character registry dan variants.

## Struktur
- `SOURCE_ASSETS/asset project/` — semua file/folder asli. Read-only.
- `DOCUMENTATION/` — panduan tiap file, folder, style guide, metadata, historical policy, Blender version, QA.
- `DOCUMENTATION/ASSET_FILE_GUIDES/` — 78 penjelasan file, satu dokumen per JPEG.
- `PRD/` — 237 PRD modular di tujuh kelompok.
- `BLENDER/tools/` — starter scripts untuk membuat scene dasar dan memeriksa Blender environment.
- `OUTPUTS/` — lokasi yang dituju untuk hasil model, rig, render, dan ekspor.

## Mulai
1. Ekstrak ZIP ke folder lokal.
2. Buka folder root di Claude Code.
3. Pastikan Blender 5.2 LTS terpasang; uji juga Blender 5.3 stable bila tersedia.
4. Berikan prompt dari `START_HERE_OPUS_5_6.md` kepada Claude Code Opus 5.6.
5. Minta Claude melakukan audit dan vertical slice dulu, jangan langsung membuat ratusan model dalam satu batch.
6. Setelah style, rig, dan export disetujui, lanjutkan PRD berikutnya per batch.

## Hasil akhir yang diharapkan
Setiap karakter final memiliki `.blend` editable, `.glb` preview/interchange, 4 view PNG, turntable preview, rig/actions yang relevan, `metadata.json`, dan `CHARACTER_NOTES.md`.

## Catatan
ZIP ini adalah brief, PRD, dan tool scaffolding; **belum berisi model Blender final**. Model 3D akan dibangun oleh Claude Code dengan menjalankan Blender dan script yang dibuat/diuji dalam lingkungan lokal.
