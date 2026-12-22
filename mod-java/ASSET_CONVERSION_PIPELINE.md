# ASSET_CONVERSION_PIPELINE

`.blend` asli → pembuktian → `.geo.json` + `.animation.json` + `.png` → `CHARACTER_REGISTRY.json` → Minecraft.

`CHARACTER_PRODUCTION/` hanya dibaca. GLB tidak dipakai sebagai masukan karena GLB hanya berisi segitiga; struktur kubusnya sudah hilang di sana. File `.blend` dan skrip produksi masih menyimpannya.

## Langkah `tools/convert_character_assets.py`

1. Menjalankan skrip produksi di memori sambil mencatat setiap balok (ukuran, rotasi, tulang, area tekstur).
2. Membuka `.blend` asli dan membandingkan setiap mesh: titik sudut, UV, dan tulang. Satu perbedaan saja menghentikan konversi karakter itu.
3. Balok lurus menjadi kubus yang sama persis, dengan UV per sisi.
4. Balok meruncing (lengan, rok, tepi topi) tidak didukung format kubus. Bagian ini dipecah menjadi 2 sampai 6 kubus bertumpuk; ujung atas dan bawahnya tetap berukuran asli dan teksturnya ikut dipecah.
5. Bibir topi yang berongga menjadi kubus pipih satu sisi.
6. Tekstur adalah atlas asli yang dipotong di bagian kosongnya. Tidak ada penskalaan atau kompresi yang mengubah piksel.
7. Setiap aksi dibaca dari pose di `.blend` tiap 2 frame (24 fps), lalu keyframe yang tidak perlu dibuang (toleransi 0,12° dan 0,012 px).
8. File hasil dihitung ulang dengan rumus pemuatan GeckoLib dan dibandingkan dengan Blender. Selisihnya dicatat di `QA/conversion/<id>.json`.

## Sumbu

| Blender | File GeckoLib | Saat dimuat GeckoLib |
|---|---|---|
| x (kiri karakter = +) | x | -x |
| z (atas) | y | y |
| y (belakang = +) | z | z |

Karakter menghadap utara di file. 1 satuan = 1 piksel model = 1/16 balok. Titik pada nama tulang menjadi garis bawah (`upper_arm.L` → `upper_arm_L`).

## Perintah (dari `mod-java/`)

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b --python tools/convert_character_assets.py -- ALL
```
```powershell
..\.venv\Scripts\python.exe -X utf8 tools/build_character_registry.py
```
```powershell
..\.venv\Scripts\python.exe -X utf8 tools/validate_gecko_resources.py
```

Ganti `ALL` dengan satu atau beberapa ID untuk mengonversi sebagian.
