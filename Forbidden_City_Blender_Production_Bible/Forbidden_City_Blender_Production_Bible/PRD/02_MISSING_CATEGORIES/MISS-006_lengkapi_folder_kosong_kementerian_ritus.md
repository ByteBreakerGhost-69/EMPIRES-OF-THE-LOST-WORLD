# MISS-006 — Lengkapi folder kosong — Kementerian Ritus (礼部)

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 02_MISSING_CATEGORIES  
**Dependencies:** GOV-001; GOV-003; GOV-004; folder guide and source audit

## 1. Objective
Melengkapi slot kosong Kementerian Ritus (礼部) sebagai aset NPC fungsional yang tetap serasi dengan proyek.

## 2. Source context and project fit
Slot ini termasuk kategori pemerintahan/kelembagaan yang belum memiliki gambar sumber. Gunakan generic NPC role design dan tandai semua keputusan yang belum terbukti.

## 3. Deliverables
- Model 3D voxel generik atau aset kategori yang diperlukan.
- Four-view render, file .blend, GLB, dan notes.
- Metadata status historis dan sumber keputusan desain.

## 4. Production workflow
1. Audit posisi folder dan hubungan dengan kategori di atas/bawahnya.
2. Tentukan apakah perlu tokoh bernama atau NPC generik.
3. Bangun model modular sesuai standar style.
4. Buat pose kerja dan material.
5. Validasi dalam scene bersama karakter existing.

## 5. Blender and technical requirements
- Gunakan shared palette dan scale.
- Semua mesh memiliki nama stabil.
- Gunakan rig humanoid standar bila karakter hidup.

## 6. Acceptance criteria
- [ ] Slot tidak lagi kosong tanpa alasan.
- [ ] Desain tidak bertentangan dengan kategori tetangga.
- [ ] Metadata menyatakan tingkat kepastian.

## 7. Risks / decisions to record
Nama kategori saja mungkin tidak cukup untuk menentukan bentuk kostum historis. Claude must state uncertainty and use generic role design if no reliable source is found.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
