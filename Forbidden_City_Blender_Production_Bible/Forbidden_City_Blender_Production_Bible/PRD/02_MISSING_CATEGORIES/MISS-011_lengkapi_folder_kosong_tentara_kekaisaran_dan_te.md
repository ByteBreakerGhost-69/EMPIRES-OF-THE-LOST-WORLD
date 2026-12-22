# MISS-011 — Lengkapi folder kosong — Tentara Kekaisaran dan Tentara Provinsi

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 02_MISSING_CATEGORIES  
**Dependencies:** GOV-001; GOV-003; GOV-004; folder guide and source audit

## 1. Objective
Melengkapi kategori militer yang kosong: Tentara Kekaisaran dan Tentara Provinsi. Buat satu atau beberapa arketipe generik sesuai fungsi folder, bukan tokoh historis fiktif.

## 2. Source context and project fit
Slot ini berada dalam struktur Militer Kekaisaran. Bedakan prajurit penjaga/istana, pasukan Delapan Panji, pasukan lapangan, dan tentara provinsi; jangan menyatukan semua seragam.

## 3. Deliverables
- Satu model 3D generik yang diberi label NPC GENERIK bila slot mewakili jenis pasukan.
- Character sheet render empat arah dari Blender.
- Rig, pose tugas, dan catatan perlengkapan.
- File .blend editable, GLB preview, dan dokumentasi historis.

## 4. Production workflow
1. Tentukan fungsi pasukan dari nama folder dan keseluruhan hierarchy.
2. Verifikasi bentuk seragam/perlengkapan yang sesuai era sebelum menambah detail.
3. Buat blockout voxel, siluet, kostum, dan aksesori.
4. Rig lalu buat idle, walk, duty pose, dan salute bila sesuai.
5. Render empat arah dan masukkan ke asset index.

## 5. Blender and technical requirements
- Tidak memakai senjata atau teknologi modern.
- Buat bagian seragam sebagai objek/material terpisah.
- Jaga skala yang sama dengan pasukan/pejabat lain.

## 6. Acceptance criteria
- [ ] Fungsi NPC terlihat jelas tanpa label panjang.
- [ ] Tidak ada atribusi nama historis tanpa bukti.
- [ ] Kostum berbeda dari kategori militer lain dengan alasan fungsional.

## 7. Risks / decisions to record
Nama kategori saja mungkin tidak cukup untuk menentukan bentuk kostum historis. Claude must state uncertainty and use generic role design if no reliable source is found.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
