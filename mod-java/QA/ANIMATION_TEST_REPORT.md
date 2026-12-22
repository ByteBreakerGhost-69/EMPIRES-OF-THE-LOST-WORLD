# ANIMATION_TEST_REPORT

782 animasi dikonversi dari aksi di file Blender: 112 `idle`, 112 `walk`, dan 558 aksi lain. Tidak ada aksi yang ditambahkan.

| Pemeriksaan | Cakupan | Hasil |
|---|---|---|
| Hasil konversi dihitung ulang dan dibandingkan dengan pose Blender | 782 animasi | Selisih terbesar 0,081 px |
| Termuat di klien Minecraft | 782 animasi | Lolos |
| `idle` tampil | 112 karakter | Lolos, dilihat |
| `walk` dilihat dari samping | 12 karakter dijalankan; semuanya berpindah 2,7 sampai 2,9 balok, sebagian tertutup di gambar | Lolos |
| Aksi diputar sampai selesai dan kembali ke pose normal | 14 jenis aksi pada 12 karakter dari 6 kategori | Lolos setelah dua perbaikan, dilihat |

Semua jenis aksi sudah dilihat di game: `aim`, `bow`, `court_audience`, `curtsy`, `draw`, `greet`, `guard`, `kowtow`, `point`, `present`, `ride`, `salute_kneel`, `strike`, `work`. Pada 100 karakter lain, aksi dengan nama yang sama sudah termuat tetapi tidak dilihat satu per satu.

## Cacat yang ditemukan dan diperbaiki

1. NPC hanya ditahan 2 detik, padahal `kowtow` 3,3 detik dan `draw` 2,2 detik. NPC bisa mulai berjalan sebelum gerakan selesai. Kini lama penahanan diambil dari panjang aksi di registry (`action_seconds`), dan ada game test untuk ini.
2. `ride` berulang tanpa henti setelah dipicu. Kini semua aksi yang dipicu diputar sekali.

Barang di tangan disembunyikan selama hormat, seperti di Blender, lalu muncul kembali dengan cepat setelah aksi selesai.

`walk` diputar 1,45 kali agar cocok dengan kecepatan jalan sekitar 1,2 balok per detik. Dalam `walk` tidak ada root motion; perpindahan diatur Minecraft.
