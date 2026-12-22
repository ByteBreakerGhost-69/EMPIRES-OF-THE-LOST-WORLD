# mod-java: petunjuk untuk Claude Code

Mod Fabric 1.21.1 yang memunculkan karakter Qing sebagai NPC. Baca `TECHNICAL_ARCHITECTURE.md` dan `ASSET_CONVERSION_PIPELINE.md` sebelum mengubah kode.

- `CHARACTER_PRODUCTION/` dan `Forbidden_City_Blender_Production_Bible/` hanya dibaca. Ubah desain di sana lewat alur produksinya, lalu konversi ulang.
- Jangan menyunting `geo/`, `animations/`, `textures/`, atau `CHARACTER_REGISTRY.json` dengan tangan; semuanya hasil skrip di `tools/`.
- Setelah konversi: `build_character_registry.py`, lalu `validate_gecko_resources.py`, lalu build.
- Sebelum menyatakan sesuatu berfungsi di game, jalankan `tools/run_qa.sh` dan lihat tangkapan layarnya. Status `tested_in_game` hanya berasal dari `QA/ingame_results.json`.
- Pernyataan tentang jar rilis harus berasal dari `tools/run_prod.py`, bukan mode pengembangan. `gradlew clean` menghapus `build/prod/args.json`; jalankan `--learn` lagi. Membangun ulang mengubah checksum jar di `release/`.
- `JAVA_HOME` harus JDK 21. PC ini berspesifikasi rendah: satu Gradle atau Minecraft pada satu waktu, dan periksa sisa disk.
- Jangan membuat `eula.txt` atas nama pemilik proyek; pada 23 Des 2026 ia memilih tidak menyetujui EULA. Uji server memakai `runGametest`, yang tidak memerlukannya.
- Di luar cakupan sampai diminta: worldgen, bangunan, perdagangan, ekonomi, jadwal, Bedrock.
