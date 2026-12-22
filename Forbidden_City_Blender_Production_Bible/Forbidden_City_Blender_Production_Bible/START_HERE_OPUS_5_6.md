# START HERE — Claude Code Opus 5.6

Kamu akan mengerjakan proyek **Forbidden City NPC — Blender 3D Production**. Jangan menganggap ini tugas membuat concept art 2D. Tujuan utamanya adalah membangun karakter 3D yang editable di Blender berdasarkan 78 gambar referensi JPEG di `SOURCE_ASSETS/`.

## Misi
Ubah seluruh karakter yang relevan dan isi slot NPC yang belum punya model menjadi library 3D Minecraft/voxel untuk dunia Forbidden City era Qing sekitar 1790. Hasil harus memiliki mesh, material, rig, animasi sesuai fungsi, four-view renders, `.blend`, dan `.glb`.

## Step 1 — Read and audit
Baca `CLAUDE.md`, `README.md`, `PRD_INDEX.md`, `DOCUMENTATION/FOLDER_GUIDE.md`, `DOCUMENTATION/MISSING_ASSETS_REGISTER.md`, seluruh `DOCUMENTATION/ASSET_FILE_GUIDES/`, dan style/model/rig/export specs. Periksa file JPEG pada resolusi penuh. Jangan hanya mengandalkan filename. Buat `DOCUMENTATION/SOURCE_AUDIT_REPORT.md`, `DOCUMENTATION/PRD_STATUS.md`, dan registry karakter awal.

## Step 2 — Blender environment
- Deteksi lokasi executable Blender.
- Gunakan Blender 5.2 LTS sebagai baseline; test Blender 5.3 stable.
- Jalankan `BLENDER/tools/blender_preflight.py` dan `BLENDER/tools/build_master_scene.py`.
- Simpan log versi dan hasil pemeriksaan. Jangan mengunduh/menjalankan binary asing tanpa persetujuan.

## Step 3 — Vertical slice (wajib)
Pilih tiga contoh representatif: satu anggota keluarga kekaisaran, satu pejabat sipil, dan satu prajurit generik atau komandan yang referensinya cukup. Buat model blockout, materials, standard rig, four views, satu turntable dan GLB. Pastikan style/scale/rig/export konsisten. Jangan lanjut mass production sebelum seluruh keputusan style didokumentasikan.

## Step 4 — Batch production
Setelah vertical slice lolos, proses `SRC-001` sampai `SRC-078` sesuai masing-masing PRD. Lakukan deduplication lintas folder. File `sujud ...` harus menjadi Action/pose pada character master yang cocok, bukan model kedua otomatis. Setelah sumber selesai, proses `MISS-*` untuk kategori kosong dan arketipe generik; lalu `WARD-*`, `ANIM-*`, `PIPE-*`, dan `STAGE-*`.

## Step 5 — Per-file documentation
Setiap source image harus tetap punya mapping ke source path, source PRD, output character ID, model `.blend`, render, GLB, dan historical status. Buat `CHARACTER_NOTES.md` dan `metadata.json` untuk setiap model.

## Final output tree
`OUTPUTS/CHARACTERS/<category>/<character_id>/` berisi `.blend`, `exports/*.glb`, `renders/front.png`, `back.png`, `left.png`, `right.png`, `turntable.png`, `metadata.json`, dan `CHARACTER_NOTES.md`.

## Rules
1. Jangan ubah `SOURCE_ASSETS/`.
2. Jangan mengarang sejarah. Label generic roles clearly.
3. Jangan menghasilkan ratusan model sebelum satu vertical slice disetujui.
4. Jangan hanya membuat cube placeholder lalu mengklaim selesai.
5. Jangan tandai PRD complete tanpa bukti render, file, test, dan acceptance checklist.
6. Catat blocker dan trade-offs secara jujur.

Mulai dengan audit dan laporan. Setelah laporan selesai, lanjutkan otomatis ke vertical slice tanpa menunggu pertanyaan kecuali ada keputusan yang benar-benar mengubah ruang lingkup atau berisiko merusak source.
