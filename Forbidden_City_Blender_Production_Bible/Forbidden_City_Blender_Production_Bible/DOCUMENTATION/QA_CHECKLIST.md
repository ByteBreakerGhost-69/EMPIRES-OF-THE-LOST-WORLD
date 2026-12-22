# QA_CHECKLIST — sebelum aset dinyatakan selesai

## Source integrity
- [ ] Semua file sumber yang ada di `SOURCE_ASSETS/` memiliki hash yang sama dengan ZIP asli.
- [ ] Tidak ada script yang menulis ke `SOURCE_ASSETS/`.
- [ ] Semua 78 gambar memiliki panduan file dan PRD SRC tersendiri.

## Model
- [ ] Siluet voxel konsisten dengan style guide.
- [ ] Skala/origin/forward axis sesuai standard.
- [ ] Semua objek memiliki nama stabil dan collection yang benar.
- [ ] Mesh tidak memiliki bagian lepas atau intersect yang tidak disengaja.
- [ ] Material tidak hilang dan warna sesuai referensi.

## Rig and animation
- [ ] Rig memiliki bone set standar atau mencatat alasan varian.
- [ ] Aksi tidak membuat kaki melayang/terseret dan props tidak terlepas.
- [ ] Setiap Action punya nama, frame range, dan looping status.

## Render and export
- [ ] Front/back/left/right render tersedia dengan skala sama.
- [ ] Turntable preview tersedia.
- [ ] GLB berhasil diimpor kembali ke scene bersih.
- [ ] Texture paths resolved; no missing images.
- [ ] Output log dan version record tersedia.

## Historical and documentation
- [ ] Nama, jabatan dan periode diverifikasi atau diberi label.
- [ ] File guide dan CHARACTER_NOTES menjelaskan keputusan model.
- [ ] Missing assets report menyatakan semua slot dibuat, ditunda atau dikecualikan beserta alasannya.
