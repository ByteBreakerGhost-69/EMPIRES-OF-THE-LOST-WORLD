# CHR-47D84D76: Kaisar Qianlong (乾隆帝)

**Status: FINALIZED** (22 Des 2026). Lolos pemeriksaan teknis dan visual menurut Master Production Directive; menjadi acuan gaya koleksi.
Referensi: SOURCE_013 (`reference/SOURCE_013.jpeg`, salinan identik). PRD: SRC-013.

## Desain per sisi
- **Depan:** topi merah berbibir emas dengan plakat, alis tebal, kumis dan janggut, kalung merah, naga dada, sabuk dengan giok, tali sabuk, rok naga-ombak-gunung.
- **Belakang:** bulu merak bermata biru, rantai emas, kepang dengan ikat merah, kerah bahu lebih rendah, sepasang naga.
- **Kiri/kanan:** topi miring 8 derajat, cambang dan garis rambut bertangga, medali naga di lengan, belahan rok biru tua.
- **Tiga perempat:** kubah topi bertingkat di dalam bibir berongga.

## Dari mana detailnya
| Detail | Asal |
|---|---|
| Proporsi, siluet, topi, bulu, kalung, kepang, kerah, sepatu | Diukur dari lembar referensi |
| Motif rok, dada, punggung, ombak lengan | Diambil dari piksel lembar lalu disederhanakan ke palet |
| Naga lengan, gulungan awan kerah | Digambar ulang: terlalu kecil di lembar (`VISUAL INTERPRETATION`) |
| Warna | Dipilih mendekati lembar |

## PERLU VERIFIKASI (diikuti karena ada di referensi)
- Bulu merak di topi kaisar: lazimnya dikenal sebagai anugerah untuk pejabat dan bangsawan.
- Topi merah berbibir emas: tidak cocok dengan topi istana musim dingin berbulu yang ditemukan pada riset v1.
- Kecocokan seluruh kostum dengan tahun 1790.

## Cacat yang ditemukan dan diperbaiki
Plakat, bulu, kalung, dan tali sabuk melayang; naga lengan terbaca seperti angka 2; pose bocor antar-aksi; kaki terbenam 0,63 u saat berjalan; sisi bawah bibir topi kotor.

## Batasan
- Bibir dan mahkota topi, lengan, dan rok memakai prisma miring. Model Java standar hanya mengenal balok, jadi bagian ini perlu disederhanakan saat adaptasi ke Minecraft.
- Baru 3 aksi: IDLE, WALK, COURT_AUDIENCE. Titah, takhta, inspeksi, dan kuda di lembar belum dibuat.
- Belum diuji di Blender 5.3 (hanya 5.2.0 LTS terpasang).
- Saat lengan menekuk, bagian siku memperlihatkan balok pengisi.

## Bangun ulang
`blender -b --python characters/CHR-47D84D76/scripts/build.py` dari folder utama proyek.
