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

## Alat konstruksi (`construction/`)

| Kelas | Tugas |
|---|---|
| `Blueprint` | Membaca berkas voxel, 36 berkas NBT, dan daftar CSV; menolak bila ada yang tidak cocok |
| `Site` | Tempat dan putaran bangunan |
| `Survey` | Memeriksa lahan: benturan, kolom yang sudah dipakai bangunan lain, dan kolom yang tidak rata di Y 64, berair, atau berongga. Lahan seperti itu ditolak |
| `Snapshot` | Backup blok dan isi peti; ditulis, dipaksa ke disk, lalu dibaca ulang |
| `Project` | Satu bangunan di satu dunia: pemasangan, pemeriksaan, catatan, rollback |
| `ConstructionManager` | Menjalankan satu pekerjaan, 25 milidetik per tick. Menolak dunia yang namanya ada di `data/empires/production_worlds.json`, kecuali untuk satu bangunan yang disebut dalam izinnya. Mengenal setiap bangunan yang sudah berdiri dan menolak menimpanya. Di dunia produksi, pekerjaan yang terputus tidak pernah dilanjutkan |
| `ProductionPermit` | Membaca `empires_construction/PRODUCTION_PERMIT.json` di folder dunia lalu mengambilnya dari dunia saat pekerjaan dimulai. Izin cocok hanya untuk satu blueprint, satu titik, satu arah, satu folder dunia, dan **satu kali permainan berjalan** (`-Dempires.construction.session`). Rollback tidak memerlukannya, dan baru disebut selesai setelah setiap sel dibaca ulang |

Alat Python di `tools/`: `buildings.py` membaca bangunan yang berdiri dan yang direncanakan, `site_check.py` memeriksa lokasi, `compare_worlds.py` membandingkan dua dunia blok demi blok, dan `production_build.py` memakai ketiganya. Dunia asal boleh berisi bangunan
| `GhostPreview` | Preview yang hanya dikirim ke satu pemain |
| `ConstructionCommand` | Perintah `/empires construct` |

Urutan di disk selalu backup, berkas proyek, blok, lalu catatan. Setelah crash, isi dunia yang menentukan apa yang sudah selesai. Blok dipasang tanpa pembaruan tetangga, sehingga setiap keadaan tetap seperti di blueprint. Sumber blueprint dan aset genteng adalah folder `09_BLUEPRINTS/JINGREN_GONG`; `build.gradle` menyalinnya ke dalam jar.

## Blok istana (`palace/` dan `render/`)

| Kelas | Tugas |
|---|---|
| `PalaceBlocks` | Mendaftarkan blok dari `data/empires/palace_blocks.json`: bentuk, cahaya, bunyi, dan kegunaan (`use`) |
| `PalaceBlock` | Satu kelas untuk hampir semua blok; keadaannya `lit`, `open`, atau `servings`, tergantung kegunaan. `Bed` mewarisi `BedBlock` Minecraft |
| `PalaceUse` | Akibat klik kanan di server, serta pintu, sekat, dan kelambu yang bergerak sebagai satu kelompok |
| `PalaceEntities` | Isi lemari, tungku, meja, cermin; jubah naga |
| `SeatEntity` | Tempat duduk sementara, tidak pernah disimpan |
| `MirrorRenderer` | Pantulan: ruangan dan makhluk digambar sekali lagi, dibalik di bidang kaca, ke gambar tersendiri; dibaca oleh shader `core/mirror` |
| `PalaceClient` | Barang di atas meja, layar buku, dan jubah panjang |

- **Kegunaan baru** cukup ditambahkan di `USE` pada `palace_blocks.py`, lalu satu `case` di `PalaceUse`.
- **Pencari jalan NPC:** perabot adalah rintangan; pintu tertutup didaftarkan sebagai pintu kayu. `QingNpcEntity` membukanya, dan pintunya sendiri yang menutup setelah 3 detik lewat tick terjadwal.
- **Alat konstruksi** memakai `PalaceBlocks.sameApartFromUse`: lampu padam atau pintu tertutup masih dianggap blok yang sama.
- **Uji:** `PalaceGameTests` di server; tahap `palace` di klien, dengan pemain survival yang menekan klik kanan.
