# Status Dunia Produksi

Tanggal: 25 Desember 2026. **EMPIRES OF THE LOST WORLD adalah dunia produksi utama**, ditetapkan oleh pemilik pada tanggal ini.

## 1. Status sekarang

| Hal | Status |
|---|---|
| Dunia | **Produksi** |
| Bangunan | **Jingren Gong**, dibangun 25 Desember 2026: [laporan](JINGREN-GONG-FIRST-CONSTRUCTION-REPORT.md) |
| Izin konstruksi | **Tidak ada izin yang berlaku.** Izin Jingren Gong sudah terpakai; bangunan lain memerlukan izin baru |
| Perubahan medan | **Tidak diizinkan**; rencana medan yang masih usulan tidak diterapkan |
| Koordinat pusat **aula utama** Jingren Gong (24009, −2359) | **Ditetapkan pemilik**, [ADR-018](../../../docs/decisions/ADR-018-JINGREN-GONG-PLACEMENT.md) |
| Isi dunia | Kompleks Jingren Gong; selebihnya sama persis dengan saat dibuat |
| Backup lokal dan backup awan | Keduanya dipertahankan, hash cocok. Backup 0002 dan 0003 dibuat sebelum konstruksi, 0004 sesudahnya. Di awan ada 0001 dan 0004 |
| Data kanonis dan ADR Accepted | Tidak berubah |

Penetapan sebagai dunia produksi hanya mengubah status di dokumen. Konstruksi pertama dilakukan sesudahnya, dengan izin tersendiri.

## 2. Identitas dunia

| Hal | Nilai |
|---|---|
| Path | `D:\EMPIRES_OF_THE_LOST_WORLD_CONSTRUCTION_PRD_PACK_v3.0\MAIN_WORLD_CANDIDATE\saves\EMPIRES_OF_THE_LOST_WORLD` |
| Versi | Minecraft Java 1.21.1, mod proyek 0.8.0 |
| Seed | 1790 |
| Permukaan | Rumput di Y 64, lapisan khusus |
| Envelope Qing | X 19000 sampai 29000, Z −15000 sampai 15000 |
| Sidik jari saat dibuat | `1335aff6490e68d70bd2ef7513e6fd9b44405cab2071c85d0305e4e50acef1ad` |
| Sidik jari setelah konstruksi | `96f793d17bb7ec90b87518a37a4dcfe723d872dbdf51fd77151b039655385b09` |
| SHA-256 backup 0001 sampai 0003 | `b55fa1f97d53b3572c29f42d62ed2b78724ba1c5c10deb1bb700ced7718dccc0` |
| SHA-256 backup 0004, lokal dan awan | `4069c5c25996fcc1801f2b688fba139ed4c3f5bfcf0c4f5aff5affe9db21f612` |

Sidik jari berubah setiap kali dunia dibuka, karena waktu di dalamnya berjalan.

Nama folder `MAIN_WORLD_CANDIDATE` sengaja tidak diganti, agar path dan catatan backup tetap cocok. Yang berlaku adalah status di laporan ini dan di [`WORLD-STATUS.json`](WORLD-STATUS.json).

## 3. Aturan yang berlaku

1. Seed, konfigurasi, dan envelope tidak diubah.
2. Semua backup tidak dihapus atau ditimpa. Backup baru memakai nomor berikutnya.
3. Survei dan percobaan dijalankan di **salinan**, bukan di dunia ini.
4. Tidak ada blok atau medan yang diubah tanpa izin tertulis dari pemilik.
5. Dunia ini **tidak boleh didaftarkan sebagai dunia uji** pada alat konstruksi. Pendaftaran itulah yang membuka kunci pemasangan. Sejak mod 0.7.0 alat menolaknya berdasarkan nama dunia.
6. Pembangunan hanya lewat [`production_build.py`](../../../mod-java/tools/production_build.py), dan hanya untuk bangunan yang izinnya tercatat di [`CONSTRUCTION-PERMISSION.json`](CONSTRUCTION-PERMISSION.json).

## 4. Syarat sebelum Jingren Gong dibangun, semuanya terpenuhi

| # | Syarat | Siapa | Status |
|---|---|---|---|
| 1 | Koordinat ditetapkan | Pemilik | **Selesai**, ADR-018. Data kanonis lama menunggu paket migrasi tersendiri (ADR-002) dan tidak menghalangi |
| 2 | Alat menolak tanah yang tidak rata di Y 64 | Proyek | **Selesai**, mod 0.7.0 |
| 3 | Alat punya izin khusus untuk dunia produksi. Tanpa izin itu alat menolak dunia ini | Proyek | **Selesai**, mod 0.8.0; terkunci lagi sesudahnya |
| 4 | Gladi bersih di salinan dunia ini, termasuk rollback | Proyek | **Lulus**: [laporan](../09_BLUEPRINTS/JINGREN_GONG/REHEARSAL/JINGREN-GONG-FULL-REHEARSAL-REPORT.md) |
| 5 | Backup terbaru | Proyek | **Selesai**, backup 0003. Alat memeriksanya lagi tepat sebelum memasang |
| 6 | **Izin konstruksi** | Pemilik | **Diberikan** 25 Desember 2026, untuk satu kali, dan sudah terpakai |

Gladi bersih tidak menyentuh dunia produksi. Bila koordinatnya berubah, survei dan gladi bersih diulang di titik yang baru.

## 5. Menuju seluruh Forbidden City

Alat konstruksi sudah siap untuk dunia yang berisi bangunan: [laporan](NEXT-BUILDING-PIPELINE-REPORT.md).

Urutannya mengikuti [laporan kesiapan Forbidden City](../16_FORBIDDEN_CITY_READINESS/FORBIDDEN-CITY-CONSTRUCTION-READINESS-REPORT.md): Jingren Gong sebagai prototipe, tiga aula utama, poros upacara, tembok dan moat, istana dalam, lalu kompleks lainnya. Sekarang baru **satu dari 64 bagian**, yaitu Jingren Gong, yang sudah dibangun. Bagian lain belum punya blueprint siap bangun.

Rincian sebelumnya: [laporan kesiapan dunia](MAIN-WORLD-READINESS-REPORT.md), [survei dan konfigurasi](MAIN-WORLD-CANDIDATE-REPORT.md), [catatan backup](BACKUP-RECORD.json).
