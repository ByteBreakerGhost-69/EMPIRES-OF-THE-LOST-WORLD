# DEPENDENCY_VERSIONS

Diperiksa 22 Desember 2026 ke meta.fabricmc.net, maven.fabricmc.net, repositori Maven GeckoLib, Modrinth, dan services.gradle.org. Versi dipasang di `gradle.properties`.

| Komponen | Versi | Alasan |
|---|---|---|
| Minecraft Java | 1.21.1 | Keputusan pemilik proyek (16 Des 2026). Bukan versi terbaru; yang terbaru 26.4.1. GeckoLib dan Fabric API masih merilis pembaruan untuk 1.21.1. |
| Java | 21 | Syarat Minecraft 1.21.1 (`majorVersion` 21). Terpasang: Microsoft OpenJDK 21.0.13. |
| Fabric Loader | 0.20.1 | Rilis stabil terbaru untuk 1.21.1. |
| Fabric API | 0.116.19+1.21.1 | Rilis terbaru untuk 1.21.1. |
| Fabric Loom | 1.17.21 | Seri terakhir yang berjalan di Java 21. Loom 1.18 ke atas meminta Java 25. |
| Gradle | 9.5.1 | Loom 1.17 meminta API plugin Gradle 9.5. Checksum distribusi dikunci di `gradle-wrapper.properties`. |
| GeckoLib | 4.9.3 | Rilis terbaru yang dibuat dengan Loom 1.17. Versi 4.9.4 sampai 4.9.6 dibuat dengan Loom 1.19 dan ditolak Loom 1.17 ("Mod was built with a newer version of Loom"). Pemain boleh memakai 4.9.3 atau yang lebih baru untuk 1.21.1; hanya 4.9.3 yang diuji. |
| Pemetaan nama | Mojang resmi | Minecraft 26.x memakai nama yang sama, jadi peningkatan versi nanti lebih mudah. |
| Blender | 5.2.0 LTS | Sumber model; menjalankan konverter. |
| Blockbench | 5.2.4 (opsional) | Tidak dipakai di jalur konversi. File `.geo.json` memakai format Bedrock 1.12.0, tetapi belum dibuka di Blockbench. |

## Menaikkan versi

1. Pasang JDK 25, naikkan Loom dan Gradle bersama-sama.
2. Ubah `minecraft_version`, Fabric API, dan GeckoLib ke versi yang dirilis untuk Minecraft yang sama.
3. GeckoLib 5 mengubah API renderer; yang perlu disesuaikan hanya `src/client` dan `registerControllers` di `QingNpcEntity`.
4. Jalankan `./gradlew build runGametest` dan `tools/run_qa.sh slice`.
