# SRC-053 — Konversi referensi 053 ke model 3D — 福崧 jiangsu

**Status:** READY FOR AUDIT → MODELING  
**Sumber tunggal:** `SOURCE_ASSETS/asset project/Struktur NPC untuk forbidden city/Pemerintahan Daerah/Gubernur Provinsi (巡抚)/Jiangsu (江苏) sudah/福崧/福崧 jiangsu.jpeg`  
**Panduan file:** `DOCUMENTATION/ASSET_FILE_GUIDES/SOURCE_053_jiangsu.md`  
**Kategori:** Pemerintahan Daerah  
**ID karakter awal:** `CHR-F4DD3C86`

## 1. Tujuan
Mengubah referensi 2D ini menjadi aset karakter 3D Minecraft/voxel yang dapat dibuka dan diedit di Blender. Pekerjaan harus mempertahankan bahasa bentuk, kostum, warna, siluet, dan status visual yang terlihat pada gambar. Jangan mengasumsikan bahwa tulisan kecil pada lembar sudah benar secara historis; verifikasi terpisah.

## 2. Interpretasi sumber
- File sumber: `福崧 jiangsu.jpeg` (3.31 MB).
- Folder menyatakan kategori `Pemerintahan Daerah` dan peran umum `Provincial or regional government official`.
- Klasifikasi file: character turnaround / pose sheet.
- Periksa panel depan, belakang, samping, pose, dan detail kepala/aksesori pada gambar resolusi penuh sebelum modeling.
- Konflik atau catatan: Tidak ada konflik metadata yang nyata dari path.

## 3. Ruang lingkup produksi
1. Buat folder output `OUTPUTS/CHARACTERS/pemerintahan_daerah/CHR-F4DD3C86/` dan satu file `CHR-F4DD3C86.blend`.
2. Buat mesh voxel modular: kepala, torso, pelvis, lengan, tangan, kaki, sepatu, topi/mahkota, jubah/armor, sabuk, emblem, dan aksesori relevan. Gabungkan bagian hanya bila mempermudah rigging; jangan kehilangan kemampuan mengubah warna/material per bagian.
3. Buat material palette berbasis warna yang diambil dari gambar. Gunakan material datar atau tekstur pixel-art resolusi rendah; hindari PBR fotorealistik.
4. Buat rig humanoid ringan dengan nama bone konsisten (root, pelvis, spine, neck, head, upper_arm.L/R, forearm.L/R, hand.L/R, thigh.L/R, shin.L/R, foot.L/R).
5. Buat render front/back/left/right dengan kamera ortografis, ukuran karakter konsisten, latar putih.
6. Tambahkan 2–4 pose/aksi hanya jika sesuai peran dan referensi. Jika sumber adalah pose sujud, implementasikan sebagai Action pada rig induk.
7. Simpan catatan desain dan ketidakpastian di `OUTPUTS/CHARACTERS/pemerintahan_daerah/CHR-F4DD3C86/CHARACTER_NOTES.md`.

## 4. Spesifikasi teknis
- Tinggi karakter target: 1.8 Blender Units (BU), boleh berbeda untuk tokoh/proporsi yang jelas berbeda; dokumentasikan skalanya.
- Geometri: bentuk kubus/prisma, hard edges, silhouette readable dari jarak game camera. Bevel dekoratif sangat kecil dan opsional; jangan menghilangkan ciri blocky.
- Origin: root pada pusat telapak kaki di ground level; forward axis +Y atau -Y ditetapkan sekali pada project config dan dipakai konsisten.
- Object naming: `CHR-F4DD3C86_BODY`, `CHR-F4DD3C86_HEAD`, `CHR-F4DD3C86_CLOTHING_*`, `CHR-F4DD3C86_PROP_*`, `CHR-F4DD3C86_ARMATURE`.
- Collection: `CHARACTERS/Pemerintahan Daerah/CHR-F4DD3C86`.
- Materials: nama `MAT_QING_*`, gunakan palette bersama bila sesuai.
- Jangan gunakan modifier/subdivision yang membuat bentuk menjadi bulat/realistis.

## 5. Batasan
- Jangan menambahkan insignia, pangkat, senjata, atau ornamen yang tidak terlihat/terverifikasi.
- Jangan membuat nama Mandarin/pinyin atau klaim jabatan baru.
- Jangan menimpa file sumber, jangan mengubah file karakter lain tanpa dependency review.
- Jika gambar memuat beberapa versi/pose dari orang yang sama, satukan ke satu master model dengan variasi Action/Collection, jangan buat banyak karakter identik.

## 6. Kriteria penerimaan
- File `.blend` dapat dibuka tanpa error dan menyimpan objek di collections yang benar.
- Empat render arah tersedia, tidak terpotong, berskala sama, dan latar putih.
- Siluet, pakaian, topi, warna dominan, serta aksesori utama cocok dengan referensi.
- Rig dapat menggerakkan kepala, lengan, kaki, dan torso tanpa patah visual yang tidak disengaja.
- File GLB diekspor untuk preview/game pipeline; FBX opsional bila diperlukan.
- Notes menjelaskan keputusan, asumsi, dan hal yang belum pasti.

## 7. Validasi
Jalankan Blender dalam background untuk membuka file, render empat kamera, cek missing textures, cek armature, dan pastikan file output tidak kosong. Bandingkan hasil dengan sumber 2D secara visual sebelum menyatakan selesai.
