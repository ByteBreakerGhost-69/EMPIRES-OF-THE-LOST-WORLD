# TECHNICAL_ARCHITECTURE

Satu jenis entitas, `empires:qing_npc`, dipakai seluruh koleksi. ID karakter menentukan model, tekstur, dan animasinya. GeckoLib 4 meminta ketiga sumber daya itu lewat metode yang menerima entitasnya (`getModelResource`, `getTextureResource`, `getAnimationResource`), jadi pemilihan per entitas adalah cara pakai resminya dan tidak perlu 112 kelas.

| Kelas | Tugas |
|---|---|
| `EmpiresMod`, `EmpiresClient` | Titik masuk |
| `character/CharacterDefinition` | Data satu karakter |
| `character/CharacterRegistry` | Membaca registry, menolak ID ganda, mencari ID |
| `registry/ModEntities` | Pendaftaran jenis entitas dan atribut |
| `entity/QingNpcEntity` | Identitas, penyimpanan, perilaku, interaksi, pengendali animasi, `spawn()` |
| `command/EmpiresCommand` | `/empires spawn, list, info, action` (tingkat operator 2) |
| `render/QingNpcModel`, `render/QingNpcRenderer` | Pemilihan sumber daya, arah kepala, skala, bayangan, tingkat detail |
| `render/NpcMesh` | Model GeckoLib yang diratakan menjadi array; satu matriks per tulang tiap frame |
| `render/NpcPose` | Pose terakhir setiap NPC dan kapan perlu dihitung ulang |

Dari nama yang disarankan brief, `CharacterResourceResolver`, `CharacterAnimationController`, dan `NpcEntityFactory` tidak dibuat sebagai kelas sendiri. Isinya hanya beberapa baris dan berada di `QingNpcModel` dan `QingNpcEntity`.

## Identitas

- Server memegang ID di `SynchedEntityData`; klien hanya menerimanya. `setCharacterId` menolak panggilan dari klien.
- Disimpan di NBT sebagai `CharacterId`.
- ID yang tidak dikenal disimpan apa adanya dan karakternya tidak digambar. Tidak pernah diganti dengan karakter lain.
- Tidak ada paket jaringan buatan sendiri: sinkronisasi memakai entity data Minecraft dan paket animasi GeckoLib.

## Animasi

- Pengendali `main`: `idle` atau `walk`. `walk` diputar 1,45 kali agar langkah kaki sesuai kecepatan jalan.
- Pengendali `action`: aksi sekali jalan yang dipicu server. Semua aksi diputar sekali, dan NPC tidak berjalan sampai aksinya selesai.
- Kepala mengikuti arah pandang, dibatasi 35° ke samping dan 20° ke atas atau bawah.

## Penggambaran

GeckoLib tetap memuat model dan menghitung animasi. Setelah itu `NpcMesh` menyalin pose tulang dan menggambar sendiri. Tingkat detail dipilih dari jumlah piksel layar per piksel model: 3 atau lebih memakai model penuh, 1,5 sampai 3 sedang, di bawahnya jauh. Untuk membandingkan dengan penggambaran asli GeckoLib, jalankan Java dengan `-Dempires.classicRendering=true`. Lapisan render GeckoLib per tulang tidak didukung oleh penggambar ini.

## Pengujian

`src/qa` adalah mod pengembangan terpisah (`empires_qa`). Isinya game test server dan skenario klien yang membuka dunia, menaruh karakter, dan menyimpan tangkapan layar. Kode ini tidak ikut di jar rilis.

## Untuk fase berikutnya

Profesi, perdagangan, dan jadwal bisa ditambahkan sebagai data per `character_id` dan goal AI baru di `QingNpcEntity`. Tidak ada yang mengharuskan perubahan model atau registry.
