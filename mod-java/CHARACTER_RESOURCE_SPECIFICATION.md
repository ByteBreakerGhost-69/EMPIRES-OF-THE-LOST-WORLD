# CHARACTER_RESOURCE_SPECIFICATION

`CHARACTER_REGISTRY.json` dibuat oleh `tools/build_character_registry.py`; jangan disunting dengan tangan. Gradle menyalinnya ke `data/empires/character_registry.json` di dalam mod. Nama dan peran berasal dari registry produksi.

| Kolom | Isi |
|---|---|
| `character_id` | ID tetap dari produksi, huruf besar. Disimpan di dunia; jangan pernah diganti. |
| `name`, `name_zh`, `pinyin` | Dari registry produksi |
| `identity` | `NAMED` atau `GENERIC_FICTIONAL` |
| `category`, `role`, `variant_of` | Kategori, jabatan, dan tokoh induk untuk varian kostum |
| `model`, `texture`, `animation` | Sumber daya `empires:`; satu set per karakter, tidak pernah dipakai bersama |
| `scale` | Pengali ukuran; 1.0 = setinggi pemain |
| `actions` | Aksi yang benar-benar dimiliki karakter, di luar `idle` dan `walk` |
| `action_seconds` | Lama setiap aksi dalam detik, dari hasil konversi |
| `greeting` | Aksi yang dimainkan saat pemain menyapa |
| `status` | `audited`, `converted`, `integrated`, `tested_in_game`, `owner_approved`, terpisah satu sama lain |
| `source` | `.blend`, GLB, atlas, dan gambar referensi asal |

Aturan nama: `CHR-5B7E4CDE-V2` → `chr_5b7e4cde_v2`.

- `assets/empires/geo/<nama>.geo.json`: Bedrock 1.12.0, `geometry.empires.<nama>`, tulang induk selalu lebih dulu.
- `assets/empires/animations/<nama>.animation.json`: `idle` dan `walk` berulang; aksi lain diputar sekali oleh mod.
- `assets/empires/textures/entity/<nama>.png`: lebar 1024, tinggi kelipatan 16, tanpa transparansi.
