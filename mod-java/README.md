# Empires of the Lost World: mod Minecraft Java

Memunculkan 112 karakter Qing dari `CHARACTER_PRODUCTION/` sebagai NPC di Minecraft Java 1.21.1 (Fabric + GeckoLib), dan memasang blueprint istana yang sudah disetujui.

## Mencoba di mode pengembangan

Perlu JDK 21. Jalankan dari folder `mod-java`:

```powershell
$env:JAVA_HOME = "C:\Program Files\Microsoft\jdk-21.0.13.103-hotspot"
```
```powershell
.\gradlew.bat runClient
```

Buat dunia baru dengan cheat aktif, lalu di chat:

- `/empires spawn CHR-47D84D76` memunculkan Kaisar Qianlong. Tekan Tab untuk melihat semua ID.
- `/empires list` atau `/empires list imperial_family` menampilkan daftar.
- `/empires info @e[type=empires:qing_npc,limit=1,sort=nearest]` menampilkan identitas.
- `/empires action @e[type=empires:qing_npc,limit=1,sort=nearest] bow` memainkan aksi.
- Klik kanan NPC untuk menyapa.

## Blok istana

Tab kreatif **Istana Qing** berisi 8 genteng kuning, 115 blok istana, dan jubah naga. Semua perabot bisa dipakai dengan klik kanan: ranjang untuk duduk dan tidur, cermin yang memantulkan, peti, lampu, tungku, pintu, dan lainnya. Tabel lengkapnya ada di bagian 4 `JINGREN-GONG-BLUEPRINT.md`. Bentuk dan teksturnya dibuat di folder blueprint (`palace_blocks.py`, `palace_textures.py`); jangan menyunting hasilnya dengan tangan.

## Memasang blueprint di dunia uji

Alat konstruksi terkunci sampai dunia itu dinamai sebagai dunia uji. **Jangan memakainya di dunia utama sebelum pemilik memberi izin.**

- `/empires construct testworld <nama dunia>`
- `/empires construct preview jingren_gong <x> 64 <z>` menampilkan bangunan hanya untuk Anda dan memberi sebuah kode.
- `/empires construct start <kode>` membuat backup, lalu memasang.
- `/empires construct rollback <proyek>` mengembalikan lahan semula.

Gladi bersih lengkap pada salinan dunia: `python tools/rehearse.py <dunia> <folder hasil>`. Dunia bernama EMPIRES OF THE LOST WORLD ditolak alat konstruksi, jadi salinannya diganti nama lebih dulu. Lokasinya diberikan dengan `--building`; tanpa itu dipakai bangunan simulasi. Bangunan yang sudah berdiri ikut disalin dan harus tetap sama.

Dunia produksi: `python tools/production_build.py check` memeriksa kesiapan tanpa mengubah apa pun. `build` hanya berjalan bila izin pemilik tercatat di `17_MAIN_WORLD/CONSTRUCTION-PERMISSION.json`. Satu izin untuk satu percobaan; bila gagal, alat berhenti dan memulihkan footprint hanya kalau terbukti aman. `rollback` tidak memerlukan izin. `python tools/recheck_building.py` membaca ulang setiap blok tanpa mengubah apa pun. **Jangan membuka dunia ini tanpa mod proyek:** blok kustomnya akan hilang. `rehearse <bangunan>` menjalankan semuanya di salinan. Sebelum bangunan baru: `python tools/site_check.py <bangunan>`. Urutan lengkapnya: [laporan alat konstruksi untuk bangunan berikutnya](../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/17_MAIN_WORLD/NEXT-BUILDING-PIPELINE-REPORT.md).

Survei lahan tanpa membangun, pada salinan dunia: `python tools/survey_site.py "<folder dunia>"`. Dunia aslinya hanya dibaca.

Dunia proyek dibuat dengan `python tools/create_main_world.py` dari `17_MAIN_WORLD/WORLD-CONFIG.json`, di folder `MAIN_WORLD_CANDIDATE` di sebelah repositori. Sejak 25 Desember 2026 itu **dunia produksi**: jangan membangun atau mengubah medan di sana tanpa izin pemilik, dan jangan mendaftarkannya sebagai dunia uji.

Backup dan catatan tiap proyek ada di folder `empires_construction` di dalam folder dunia. Panduan lengkap dan hasil uji: `JINGREN-GONG-CONSTRUCTION-TOOL-REPORT.md` di folder blueprint.

## Memasang di Minecraft biasa

1. Pasang Fabric Loader untuk 1.21.1.
2. Masukkan ke folder `mods`: Fabric API 0.116.19+1.21.1, GeckoLib 4.9.3 untuk Fabric 1.21.1, dan `release/empires-lost-world-0.3.0+1.21.1.jar`.

Server juga memerlukan ketiga berkas itu.

## Build dan uji

```powershell
.\gradlew.bat build
```
```powershell
.\gradlew.bat runGametest
```

Uji klien otomatis (Git Bash): `tools/run_qa.sh slice|all|actions|persist1|persist2|perf|construct|palace|crash1|crash2`. Jendela Minecraft terbuka, berjalan sendiri, lalu tertutup.

Uji jar rilis di Minecraft produksi: lihat `QA/RELEASE_BUILD_REPORT.md`.

## Dokumen

`TECHNICAL_ARCHITECTURE.md`, `ASSET_CONVERSION_PIPELINE.md`, `CHARACTER_RESOURCE_SPECIFICATION.md`, `DEPENDENCY_VERSIONS.md`, `PRODUCTION_PROGRESS.md`, dan laporan di `QA/`, mulai dari `QA/FINAL_ACCEPTANCE_REPORT.md`.
