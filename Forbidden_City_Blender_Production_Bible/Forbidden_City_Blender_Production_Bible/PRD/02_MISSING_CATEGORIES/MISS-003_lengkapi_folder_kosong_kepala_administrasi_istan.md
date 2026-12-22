# MISS-003 — Lengkapi folder kosong — Kepala Administrasi Istana (总管内务府大臣)

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 02_MISSING_CATEGORIES  
**Dependencies:** GOV-001; GOV-003; GOV-004; folder guide and source audit

## 1. Objective
Membuat NPC administrasi istana untuk slot kosong Kepala Administrasi Istana (总管内务府大臣), dengan variasi status yang dapat dibedakan secara visual.

## 2. Source context and project fit
Slot ini berada dalam Administrasi Istana. Desain harus dibedakan dari pejabat sipil kementerian: pelayan, kasim, supervisor dan staff rumah tangga istana memiliki fungsi serta kostum berbeda.

## 3. Deliverables
- Satu set model 3D NPC generik dengan variasi tingkat senioritas jika dibutuhkan.
- Rig dan animasi tugas seperti membawa dokumen, berdiri formal, melayani, berjalan, atau membungkuk.
- Empat arah render, .blend, GLB, dan catatan kostum.

## 4. Production workflow
1. Tentukan pekerjaan harian dan hierarki dari folder.
2. Pisahkan seragam kepala/pengawas dari pelayan junior.
3. Buat blockout bentuk, topi, jubah, ikat pinggang, dan props.
4. Rig dengan pose kerja dan ekspresi tubuh sederhana.
5. Dokumentasikan perbedaan dan batasan data sejarah.

## 5. Blender and technical requirements
- Gaya voxel sama dengan pejabat dan keluarga kekaisaran.
- Properti seperti nampan, dokumen, stempel, atau kotak disimpan terpisah.
- Jangan membuat aksesori yang menyiratkan pangkat tanpa referensi.

## 6. Acceptance criteria
- [ ] NPC dapat dibedakan berdasarkan fungsi.
- [ ] Tidak ada klaim nama historis palsu.
- [ ] Props terpisah dan dapat dipakai ulang.

## 7. Risks / decisions to record
Nama kategori saja mungkin tidak cukup untuk menentukan bentuk kostum historis. Claude must state uncertainty and use generic role design if no reliable source is found.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
