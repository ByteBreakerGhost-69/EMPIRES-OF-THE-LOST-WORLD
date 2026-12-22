# RELEASE_BUILD_REPORT

23 Desember 2026.

| Berkas | `release/empires-lost-world-0.3.0+1.21.1.jar` (2,7 MB) |
|---|---|
| SHA-256 | `b1964d2f1985516c9f99ca72e5bed3244c45c9875d000bf8f4038268cdf21984` |
| Untuk | Minecraft Java 1.21.1, Fabric Loader 0.19.3 atau lebih baru, Java 21 |
| Wajib dipasang bersama | Fabric API 0.116.19+1.21.1, GeckoLib 4.9.3 untuk Fabric 1.21.1 |
| Diuji dengan | Fabric Loader 0.20.1 |

Jar dibangun sebelum pemilik proyek menyetujui tampilan karakter, jadi registry di dalamnya masih menulis `owner_approved: false`. Mod tidak memakai kolom itu. Build berikutnya akan memuat nilai baru dan checksum-nya berubah.

## Cara diuji

Minecraft Launcher **tidak terpasang di PC ini**, dan masuk ke akun Microsoft harus dilakukan pemilik akun. Karena itu jar diuji di lingkungan yang setara: Minecraft 1.21.1 asli dan Fabric Loader dijalankan langsung dengan Java, folder game baru yang kosong, dan folder `mods` berisi berkas jar. Tidak ada kelas pengembangan atau Gradle yang ikut berjalan. Yang tidak tercakup hanya program launchernya, pemasang Fabric, dan akun sungguhan.

Mod uji otomatis (`empires-qa`) ditambahkan ke folder `mods` untuk mengambil gambar dan angka. Satu putaran dijalankan tanpa mod itu, hanya dengan tiga jar yang dipasang pemain.

## Hasil

| Pemeriksaan | Hasil | Bukti |
|---|---|---|
| Build dari nol dan 9 game test server | PASSED | `logs/build-and-gametest.log`, `logs/gametest-junit.xml` |
| Isi jar: 112 geo, 112 animasi, 112 tekstur, tanpa kelas uji | PASSED | diperiksa pada build |
| Versi Minecraft dan Fabric Loader dikenali | PASSED | baris pertama `logs/prod-*.log` |
| Dependensi terpenuhi, mod dimuat | PASSED | sama |
| Registry: "Loaded 112 characters" | PASSED | sama |
| Karakter, tekstur, animasi | PASSED, 112 dari 112 | `CHARACTER_VALIDATION_MATRIX.md` |
| Dunia disimpan, game ditutup, dibuka lagi | PASSED, 112 dari 112 | `acceptance/persist1`, `acceptance/persist2` |
| Hanya tiga jar pemain, membuka dunia yang berisi 117 NPC | PASSED, 75 detik tanpa galat; diperiksa lewat log | `logs/prod-host.log` |
| Laporan crash dari semua putaran | PASSED, tidak ada | - |
| Launcher resmi dengan akun pemilik | **BLOCKED** | perlu pemilik proyek, langkah di bawah |

Peringatan yang muncul di log berasal dari Minecraft dan GeckoLib sendiri: suara `goat_horn`, sampler shader, dan `geckolib.refmap.json`.

## Langkah untuk pemilik proyek

1. Pasang Minecraft Launcher, masuk dengan akunmu, dan jalankan Minecraft 1.21.1 satu kali.
2. Pasang Fabric Loader untuk 1.21.1 dari fabricmc.net.
3. Taruh tiga jar di folder `%APPDATA%\.minecraft\mods`: Fabric API, GeckoLib, dan berkas dari folder `release/`.
4. Jalankan profil Fabric, buat dunia kreatif dengan cheat aktif, lalu ketik `/empires spawn CHR-47D84D76`.
5. Klik kanan Kaisar, simpan dan keluar, lalu buka lagi dunianya. Kaisar harus masih ada.

## Mengulang uji (dari `mod-java/`)

```
gradlew.bat clean build runGametest prodMods remapQaJar
python tools/run_prod.py --learn
python tools/run_prod.py clean --fresh --qa all        (juga: lod, perf, animations, persist1, persist2)
python tools/run_multiplayer.py
```
