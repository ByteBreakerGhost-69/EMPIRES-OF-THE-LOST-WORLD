# INTEGRATION_TEST_REPORT

> Catatan 22 Desember 2026 untuk versi 0.2.0. Keadaan terbaru ada di `FINAL_ACCEPTANCE_REPORT.md`.

22 Desember 2026. Minecraft 1.21.1, Fabric Loader 0.20.1, GeckoLib 4.9.3, Java 21, Intel Graphics, mode pengembangan Gradle.

| Uji | Hasil | Bukti |
|---|---|---|
| Build Gradle | Lolos | `logs/build-and-gametest.log` |
| Minecraft terbuka dan mod dimuat | Lolos, 112 karakter | log `qa-*.log` |
| Tiga karakter contoh: 5 sudut, kepala, semua aksi, berjalan | Lolos, gambar dilihat | `screenshots/slice/` |
| 112 karakter tampil: model, tekstur, animasi termuat, ID di klien benar | 112 dari 112, gambar depan dan belakang dilihat | `screenshots/all/`, `screenshots/sheet_*.jpg` |
| Identitas setelah chunk dilepas lalu dimuat lagi | 112 dari 112, server dan klien | `screenshots/persist1/after_chunk_reload.jpg` |
| Identitas setelah game ditutup dan dibuka lagi | 112 dari 112 | `logs/qa-persist2.log`; lihat catatan 2 |
| Aksi: 14 jenis pada 12 karakter dari 6 kategori | Lolos setelah dua perbaikan, gambar dilihat | `screenshots/actions/`, `ANIMATION_TEST_REPORT.md` |
| Game test server | 8 dari 8 | `logs/gametest-junit.xml` |

Tiga karakter contoh: Kaisar Qianlong (`CHR-47D84D76`), Mingliang dari Kementerian Hukum (`CHR-98F45FC6`), Garda Elite Istana (`GEN-MIL-10`).

Isi game test: semua karakter muncul dengan ID dan nama sendiri, identitas bertahan setelah simpan-muat NBT, ID tak dikenal tidak diganti karakter lain, perintah menolak ID salah, aksi yang tidak dimiliki ditolak, pemain bisa menyapa, NPC berjalan ke tujuan, NPC tetap di tempat sampai aksinya selesai.

## Percobaan yang gagal dan perbaikannya

1. GeckoLib 4.9.6 ditolak Loom 1.17. Diganti 4.9.3.
2. Enam karakter gagal dikonversi karena dibuat dengan revisi skrip produksi yang lebih lama. Konverter kini mengenali kedua revisi dan tetap mencocokkan hasilnya dengan `.blend`.
3. Validator menandai 52 tekstur berbeda. Pembandingnya salah; kini dibandingkan langsung dengan atlas asli, piksel demi piksel, dan 112 cocok.
4. Gambar pertama terganggu gerakan mouse dan partikel kematian. Kamera dikunci dan karakter dihapus tanpa animasi.
5. Uji chunk pertama habis waktu karena karakter berada di area spawn, yang tidak pernah dilepas Minecraft. Diulang di koordinat 1000.

## Catatan

1. Pengulangan uji simpan-muat dihentikan setelah tahap chunk selesai, sebelum laporannya ditulis. Buktinya adalah tangkapan layar, yang hanya diambil bila semua identitas cocok.
2. Uji buka ulang game lolos pada pukul 17:20 (`verified: 112`). Tangkapan layar dan laporan JSON-nya terhapus saat pengulangan disiapkan; yang tersisa hanya log.

## Belum diuji

Daftar lengkap ada di `KNOWN_ISSUES.md`.
