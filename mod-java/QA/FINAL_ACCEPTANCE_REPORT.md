# FINAL_ACCEPTANCE_REPORT: Stage 02, NPC Minecraft Java

23 Desember 2026. Berkas yang dinilai: `release/empires-lost-world-0.3.0+1.21.1.jar`. Semua uji di bawah dijalankan pada berkas ini.

## Keputusan

**PARTIALLY VERIFIED.** Semua yang bisa diuji di PC ini lolos. Pemilik proyek menyetujui tampilan 112 karakter pada 23 Desember 2026. Dua uji masih terhalang dan memerlukan pemilik proyek: Minecraft Launcher dan server khusus. Karena itu Stage 02 belum dinyatakan selesai penuh.

## 1. Yang sudah dibuat

- 112 karakter sebagai NPC dengan model, tekstur, dan animasinya sendiri, dari satu jenis entitas.
- Perintah `/empires spawn`, `list`, `info`, `action`, dan sapaan dengan klik kanan.
- Identitas yang disimpan di dunia dan disinkronkan dari server.
- Penggambar NPC yang lebih cepat, dengan tiga tingkat detail.
- Konverter, validator, dan rangkaian uji yang bisa diulang.

## 2. Yang lolos uji

| Bidang | Hasil |
|---|---|
| Jar rilis di Minecraft produksi bersih | Dimuat, tanpa crash |
| Karakter | 112 dari 112 (`CHARACTER_VALIDATION_MATRIX.md`) |
| Aksi | 334 dari 334 terputar; gambarnya dilihat |
| Simpan-muat, chunk, restart | 112 dari 112 |
| Dua pemain | 117 dari 117 NPC sama di kedua klien |
| Performa, 100 NPC | 47.0 menjadi **101.5 FPS** |
| Performa, 50 NPC | 73.3 menjadi **160.1 FPS** |
| Game test server | 9 dari 9 |

## 3. Yang baru teruji sebagian

- Rilis: lingkungannya setara, tetapi belum lewat launcher resmi.
- Multiplayer: dua klien di satu PC dengan server bawaan; bukan server khusus atau internet.
- LOD: kesamaan gambar diukur piksel demi piksel pada 4 karakter; 108 lainnya hanya dilihat.

## 4. Yang masih perlu diperbaiki

Tidak ada cacat yang diketahui. Daftar yang belum diuji dan batasannya ada di `REMAINING_ISSUES.md`.

Audit ini menemukan dan memperbaiki:

1. NPC tanpa AI hanya membalas satu sapaan, lalu diam selamanya.
2. Pemain yang menyapa NPC sibuk tidak mendapat jawaban.
3. Hambatan CPU pada penggambaran NPC.
4. Laporan 22 Desember menyebut 782 animasi. Yang benar **558**: 112 `idle`, 112 `walk`, dan 334 aksi.
5. Laporan 22 Desember menguji mode pengembangan saja. Bukti uji buka ulang game waktu itu hanya berupa log. Keduanya kini diulang pada jar rilis.

Satu uji chunk gagal pada putaran pertama ("client disagrees"). Penyebabnya skrip uji memeriksa sebelum klien selesai menerima NPC. Skrip dibuat menunggu, dan uji ulangnya lolos untuk 112 karakter. Jar tidak diubah untuk ini.

## 5. Yang memerlukan persetujuan pemilik

1. ~~Tampilan 112 karakter~~: disetujui 23 Desember 2026.
2. Percobaan di Minecraft Launcher, langkahnya di `RELEASE_BUILD_REPORT.md`.
3. EULA Minecraft, bila server khusus akan dipakai.
4. Lisensi mod.

## 6. Apakah jar rilis siap?

Siap untuk dicoba pemilik proyek dan untuk pengembangan berikutnya. Belum disarankan untuk dibagikan ke umum sebelum lolos di launcher.

## 7. Apakah siap ke Stage 03?

**Siap dengan syarat.** Fondasi teknisnya cukup kuat. Tampilan karakter sudah disetujui. Sebelum mulai, pemilik proyek perlu mencoba jar di launcher. Server khusus hanya menjadi syarat bila multiplayer daring termasuk rencana dekat.

Hal pertama yang perlu diukur di Stage 03 adalah performa NPC di dalam bangunan, karena NPC di balik tembok masih digambar.
