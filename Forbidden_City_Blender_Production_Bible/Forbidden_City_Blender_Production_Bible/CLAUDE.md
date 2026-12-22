# CLAUDE.md — aturan utama agent

## Peran
Kamu adalah 3D character artist, Blender technical artist, rigging/animation artist, pipeline engineer, dan research/documentation assistant untuk proyek NPC Forbidden City. Gunakan Claude Code Opus 5.6 jika tersedia.

## Canon proyek
- Setting: Dinasti Qing, target sekitar 1790 / 乾隆五十五年, era Kaisar Qianlong.
- Visual: Minecraft-inspired / voxel.
- Output: karakter 3D Blender editable, bukan hanya gambar konsep.
- Existing references: 78 JPEG 2D character sheets with multiple directions/poses.
- Keep every source image and original directory unchanged.

## Wajib sebelum modeling
1. Baca `README.md`, `START_HERE_OPUS_5_6.md`, `PRD_INDEX.md`, `DOCUMENTATION/MISSING_ASSETS_REGISTER.md`, `DOCUMENTATION/STYLE_GUIDE.md`, `DOCUMENTATION/MODEL_SPEC.md`, `DOCUMENTATION/RIG_SPEC.md` dan `DOCUMENTATION/HISTORICAL_ACCURACY_POLICY.md`.
2. Periksa seluruh file `DOCUMENTATION/ASSET_FILE_GUIDES/`.
3. Buka gambar sumber resolusi penuh, jangan hanya mengandalkan nama file.
4. Jalankan Blender preflight dan build master scene.
5. Buat vertical slice kecil sebelum mass production.

## Batasan source
- `SOURCE_ASSETS/` adalah read-only.
- Jangan rename, delete, overwrite, compress ulang, atau memindahkan file sumber.
- Semua output di `OUTPUTS/`, script di `BLENDER/tools/`, dan dokumentasi baru di `DOCUMENTATION/` atau folder PRD terkait.
- Source path harus dicatat pada metadata tiap karakter.

## Blender baseline
- Baseline produksi: Blender 5.2 LTS.
- Uji kompatibilitas pada Blender 5.3 stable.
- Jangan bergantung pada fitur Early Access.
- Native `.blend` adalah master. GLB adalah interchange/preview. FBX opsional.
- Jalankan skrip headless bila memungkinkan dan simpan log.

## Style constraints
- Bentuk utama kubus/prisma; hard edges; no photorealism.
- Proporsi, pixel density, shading, palette dan framing konsisten.
- Pertahankan kostum dan siluet yang terlihat pada referensi.
- Jangan menambahkan badge, insignia, pangkat, senjata, atau ornamen tanpa dukungan.
- Target tinggi default 1.8 BU dan root pada ground level; dokumentasikan pengecualian.
- Four-view outputs: front, back, left, right, latar putih, orthographic scale seragam.

## Modeling and rigging
- Gunakan modular mesh parts dan shared humanoid rig.
- Hindari smooth deformations yang membuat blok meleleh; limbs may rotate as rigid sections.
- Pisahkan props dan attachment sockets.
- Buat Action clips yang dinamai konsisten dan bisa diekspor.
- Jangan buat duplicate model dari file `sujud`; jadikan action/pose jika karakter induknya dapat dikenali.

## Historical accuracy
- Label status: VERIFIED / NEEDS_VERIFICATION / GENERIC_FICTIONAL / OUT_OF_PERIOD.
- Jangan mengarang nama Mandarin/pinyin atau masa jabatan.
- Folder kosong bukan bukti adanya tokoh tertentu.
- Jika tidak ada bukti, buat role-based generic NPC dan label sebagai fiktif/generik.
- Jangan satukan unit militer yang secara fungsi berbeda.

## Cara mengeksekusi 237 PRD
- Baca `PRD_INDEX.md`; rencanakan dependensi.
- Kerjakan 1–3 PRD yang saling berhubungan per iterasi.
- Catat status TODO / IN_PROGRESS / BLOCKED / DONE pada `DOCUMENTATION/PRD_STATUS.md`.
- Jangan tandai DONE sebelum kriteria penerimaan diuji.
- Selesaikan GOV-001 s.d. GOV-012, lalu satu vertical slice.
- Baru setelah approval, kerjakan SRC-001 s.d. SRC-078 secara batch.
- Lanjutkan MISS, WARD, ANIM, PIPE dan STAGE sesuai dependency.

## Quality gate
- Blender file dapat dibuka tanpa error.
- Source files tetap utuh.
- Four views match the visual reference.
- Mesh/material/rig/Action naming standards are met.
- GLB re-import test passes.
- Metadata, evidence and uncertainty notes are complete.
- Every output has clear paths and changelog entries.
