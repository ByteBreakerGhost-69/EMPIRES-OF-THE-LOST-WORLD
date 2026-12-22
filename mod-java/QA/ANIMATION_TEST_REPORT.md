# ANIMATION_TEST_REPORT

> Koreksi 23 Des 2026: jumlah yang benar 558, bukan 782. Uji lanjutan pada jar rilis mencakup 334 aksi dan jalan semua karakter; lihat `CHARACTER_VALIDATION_MATRIX.md`.

558 animasi dikonversi dari aksi di file Blender: 112 `idle`, 112 `walk`, dan 334 aksi lain. Tidak ada aksi yang ditambahkan.

| Pemeriksaan | Cakupan | Hasil |
|---|---|---|
| Hasil konversi dihitung ulang dan dibandingkan dengan pose Blender | 558 animasi | Selisih terbesar 0,081 px |
| Termuat di klien Minecraft | 558 animasi | Lolos |
| `idle` tampil | 112 karakter | Lolos, dilihat |
| `walk` dilihat dari samping | 12 karakter dijalankan; semuanya berpindah 2,7 sampai 2,9 balok, sebagian tertutup di gambar | Lolos |
| Aksi diputar sampai selesai dan kembali ke pose normal | 14 jenis aksi pada 12 karakter dari 6 kategori | Lolos setelah dua perbaikan, dilihat |

Semua jenis aksi sudah dilihat di game: `aim`, `bow`, `court_audience`, `curtsy`, `draw`, `greet`, `guard`, `kowtow`, `point`, `present`, `ride`, `salute_kneel`, `strike`, `work`. Aksi 100 karakter lainnya dilihat pada 23 Desember.

## Cacat yang ditemukan dan diperbaiki

1. NPC hanya ditahan 2 detik, padahal `kowtow` 3,3 detik dan `draw` 2,2 detik. NPC bisa mulai berjalan sebelum gerakan selesai. Kini lama penahanan diambil dari panjang aksi di registry (`action_seconds`), dan ada game test untuk ini.
2. `ride` berulang tanpa henti setelah dipicu. Kini semua aksi yang dipicu diputar sekali.

Barang di tangan disembunyikan selama hormat, seperti di Blender, lalu muncul kembali dengan cepat setelah aksi selesai.

`walk` diputar 1,45 kali agar cocok dengan kecepatan jalan sekitar 1,2 balok per detik. Dalam `walk` tidak ada root motion; perpindahan diatur Minecraft.
