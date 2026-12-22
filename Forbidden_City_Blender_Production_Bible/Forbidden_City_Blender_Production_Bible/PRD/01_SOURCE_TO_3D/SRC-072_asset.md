# SRC-072 — Konversi referensi 072 ke model 3D — 阿桂

**Status:** READY FOR AUDIT → MODELING  
**Sumber tunggal:** `SOURCE_ASSETS/asset project/Struktur NPC untuk forbidden city/Penasihat Kekaisaran/Grand Councillors (军机大臣)/阿桂/阿桂.jpeg`  
**Panduan file:** `DOCUMENTATION/ASSET_FILE_GUIDES/SOURCE_072_asset.md`  
**Kategori:** Penasihat Kekaisaran  
**ID karakter awal:** `CHR-6DC42B47`

## 1. Tujuan
Mengubah referensi 2D ini menjadi aset karakter 3D Minecraft/voxel yang dapat dibuka dan diedit di Blender. Pekerjaan harus mempertahankan bahasa bentuk, kostum, warna, siluet, dan status visual yang terlihat pada gambar. Jangan mengasumsikan bahwa tulisan kecil pada lembar sudah benar secara historis; verifikasi terpisah.

## 2. Interpretasi sumber
- File sumber: `阿桂.jpeg` (1.22 MB).
- Folder menyatakan kategori `Penasihat Kekaisaran` dan peran umum `Grand Council / Grand Secretariat official`.
- Klasifikasi file: character turnaround / pose sheet.
- Periksa panel depan, belakang, samping, pose, dan detail kepala/aksesori pada gambar resolusi penuh sebelum modeling.
- Konflik atau catatan: Nama karakter berada di folder komandan senior; karakter 阿桂 juga memiliki referensi di kategori Penasihat Kekaisaran. Gunakan master character ID lintas kategori setelah identitas dan kostum diverifikasi.

## 3. Ruang lingkup produksi
1. Buat folder output `OUTPUTS/CHARACTERS/penasihat_kekaisaran/CHR-6DC42B47/` dan satu file `CHR-6DC42B47.blend`.
2. Buat mesh voxel modular: kepala, torso, pelvis, lengan, tangan, kaki, sepatu, topi/mahkota, jubah/armor, sabuk, emblem, dan aksesori relevan. Gabungkan bagian hanya bila mempermudah rigging; jangan kehilangan kemampuan mengubah warna/material per bagian.
3. Buat material palette berbasis warna yang diambil dari gambar. Gunakan material datar atau tekstur pixel-art resolusi rendah; hindari PBR fotorealistik.
4. Buat rig humanoid ringan dengan nama bone konsisten (root, pelvis, spine, neck, head, upper_arm.L/R, forearm.L/R, hand.L/R, thigh.L/R, shin.L/R, foot.L/R).
5. Buat render front/back/left/right dengan kamera ortografis, ukuran karakter konsisten, latar putih.
6. Tambahkan 2–4 pose/aksi hanya jika sesuai peran dan referensi. Jika sumber adalah pose sujud, implementasikan sebagai Action pada rig induk.
7. Simpan catatan desain dan ketidakpastian di `OUTPUTS/CHARACTERS/penasihat_kekaisaran/CHR-6DC42B47/CHARACTER_NOTES.md`.

## 4. Spesifikasi teknis
- Tinggi karakter target: 1.8 Blender Units (BU), boleh berbeda untuk tokoh/proporsi yang jelas berbeda; dokumentasikan skalanya.
- Geometri: bentuk kubus/prisma, hard edges, silhouette readable dari jarak game camera. Bevel dekoratif sangat kecil dan opsional; jangan menghilangkan ciri blocky.
- Origin: root pada pusat telapak kaki di ground level; forward axis +Y atau -Y ditetapkan sekali pada project config dan dipakai konsisten.
- Object naming: `CHR-6DC42B47_BODY`, `CHR-6DC42B47_HEAD`, `CHR-6DC42B47_CLOTHING_*`, `CHR-6DC42B47_PROP_*`, `CHR-6DC42B47_ARMATURE`.
- Collection: `CHARACTERS/Penasihat Kekaisaran/CHR-6DC42B47`.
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
