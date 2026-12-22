# Empires of the Lost World: mod Minecraft Java

Memunculkan 112 karakter Qing dari `CHARACTER_PRODUCTION/` sebagai NPC di Minecraft Java 1.21.1 (Fabric + GeckoLib).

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

Uji klien otomatis (Git Bash): `tools/run_qa.sh slice|all|actions|persist1|persist2|perf`. Jendela Minecraft terbuka, berjalan sendiri, lalu tertutup.

Uji jar rilis di Minecraft produksi: lihat `QA/RELEASE_BUILD_REPORT.md`.

## Dokumen

`TECHNICAL_ARCHITECTURE.md`, `ASSET_CONVERSION_PIPELINE.md`, `CHARACTER_RESOURCE_SPECIFICATION.md`, `DEPENDENCY_VERSIONS.md`, `PRODUCTION_PROGRESS.md`, dan laporan di `QA/`, mulai dari `QA/FINAL_ACCEPTANCE_REPORT.md`.
