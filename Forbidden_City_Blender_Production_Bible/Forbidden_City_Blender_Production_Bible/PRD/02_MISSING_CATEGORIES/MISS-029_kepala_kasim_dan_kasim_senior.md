# MISS-029 — Kepala kasim dan kasim senior

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 02_MISSING_CATEGORIES  
**Dependencies:** GOV-001; GOV-003; GOV-004; relevant category audit

## 1. Objective
Desain beberapa tingkat senioritas untuk fungsi pengawasan rumah tangga istana, tanpa menganggap setiap posisi memakai kostum identik.

## 2. Source context and project fit
Ini adalah kebutuhan eksplisit yang muncul dari struktur proyek dan tujuan produksi 3D. Jika sumber tidak mendukung nama tokoh atau detail uniform, gunakan arketipe generik.

## 3. Deliverables
- Model/variant .blend terstruktur dan dapat diedit.
- Four-view render dengan latar putih.
- Rig dan minimal dua pose fungsi bila karakter hidup.
- Metadata Mandarin/pinyin hanya jika dapat diverifikasi; jika tidak, gunakan label peran.

## 4. Production workflow
1. Audit sumber dan hubungan kategori.
2. Definisikan silhouette dan kitbash components.
3. Buat mesh blockout dengan proporsi project standard.
4. Tambahkan kostum dan props modular.
5. Rig, pose, render, dan dokumentasikan keputusan.

## 5. Blender and technical requirements
- Gunakan shared humanoid rig kecuali mount/props memerlukan rig terpisah.
- Semua objek dipisah berdasarkan garment/prop bila perlu.
- Export GLB dengan material yang teruji.

## 6. Acceptance criteria
- [ ] Peran dapat dibedakan di scene penuh.
- [ ] Tidak ada data historis yang dikarang.
- [ ] Model dan action dapat dipakai ulang.

## 7. Risks / decisions to record
Some historical formations and uniform details require research. If source evidence is weak, label as generic visual interpretation.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
