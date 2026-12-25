# Laporan Kesiapan Dunia Utama

Tanggal: 25 Desember 2026. Status dunia: **KANDIDAT**. Belum ditetapkan sebagai dunia produksi.

> **Pembaruan, 25 Desember 2026:** pemilik menetapkan dunia ini sebagai **dunia produksi utama**. Status yang berlaku ada di [status dunia produksi](PRODUCTION-WORLD-STATUS.md). Laporan ini adalah keadaan sebelum penetapan.

## 1. Ringkasan

| Syarat | Status |
|---|---|
| Backup pertama | Utuh, tidak diubah |
| Backup kedua di media terpisah | Ada, di penyimpanan awan |
| Uji pemulihan kedua backup | Lulus, isinya sama persis |
| Dunia kandidat | Tidak berubah |
| Survei Forbidden City | Selesai, tanpa temuan |
| Tes dan validator di klon bersih | Lulus |
| Data kanonis dan ADR Accepted | Tidak berubah |
| Konstruksi | **Belum ada konstruksi** |
| Rencana medan yang masih usulan | Tidak diterapkan |

**Kesimpulan: siap diajukan sebagai dunia produksi.** Keputusannya di tangan pemilik.

## 2. Dunia kandidat

| Hal | Nilai |
|---|---|
| Nama | EMPIRES OF THE LOST WORLD |
| Path | `D:\EMPIRES_OF_THE_LOST_WORLD_CONSTRUCTION_PRD_PACK_v3.0\MAIN_WORLD_CANDIDATE\saves\EMPIRES_OF_THE_LOST_WORLD` |
| Versi | Minecraft Java 1.21.1, mod proyek 0.6.0 |
| **Seed** | **1790** |
| Jenis dunia | Lapisan khusus, bukan Superflat standar |
| Lapisan | Bedrock Y −64; deepslate −63 sampai −1; batu 0 sampai 54; tanah 55 sampai 63; rumput Y 64 |
| Bioma | Dataran |
| Struktur, danau alami, pohon | Tidak ada |
| Titik lahir | (0, 65, 0) |
| Mode | Kreatif, damai, perintah diizinkan |
| Aturan yang diubah | Tanpa makhluk, pedagang keliling, patroli, dan raid |
| Envelope Qing | 10.000 × 30.000 blok, tidak diubah |
| Sidik jari isi dunia | `1335aff6490e68d70bd2ef7513e6fd9b44405cab2071c85d0305e4e50acef1ad` |

## 3. Backup

Kedua backup memakai berkas yang sama, `EMPIRES_OF_THE_LOST_WORLD-0001-pristine.zip`.

SHA-256: `b55fa1f97d53b3572c29f42d62ed2b78724ba1c5c10deb1bb700ced7718dccc0`

| | Backup pertama | Backup kedua |
|---|---|---|
| Tempat | `MAIN_WORLD_CANDIDATE\backups` di D: | Penyimpanan awan pribadi pemilik, di folder baru tersendiri |
| Terpisah dari drive dunia | Tidak | **Ya** |
| Hash cocok | Ya | Ya, setelah diunduh kembali |
| Dipulihkan ke folder terpisah | Ya, 14 berkas sama persis | Ya, 14 berkas sama persis |
| Hasil pemulihan dibuka di Minecraft 1.21.1 | – | Ya, tanah Y 64, tanpa benturan |

- **C: tidak dipakai**, karena C: dan D: hanya dua partisi pada satu SSD. Bila SSD itu rusak, keduanya hilang bersama.
- **Bukti backup kedua ada di awan:** isi lokalnya dilepas sampai 0 byte, lalu diunduh kembali 381.954 byte. Hash berkas unduhan itulah yang dicocokkan.
- Backup kedua bergantung pada akun awan pemilik. Salinan tambahan di diska lepas tetap disarankan sebelum bangunan besar pertama.

Catatan lengkap: [`BACKUP-RECORD.json`](BACKUP-RECORD.json).

## 4. Survei Forbidden City

| Pemeriksaan | Hasil |
|---|---|
| Area | Istana beserta moat: X 23145 sampai 24611, Z −2868 sampai −1066 |
| Chunk, dihitung per blok | 10.602 |
| Permukaan | Rata di Y 64 |
| Chunk yang menyimpang, air, struktur, makhluk | 0 |
| Lokasi Jingren Gong | 7.505 kolom rata, 0 benturan |

Survei berjalan di salinan. Titik Jingren Gong (24009, −2359) tetap calon. Rincian dan gambar: [laporan kandidat](MAIN-WORLD-CANDIDATE-REPORT.md).

## 5. Commit yang dipublikasikan

Cabang `stage-03-docs`, berurutan di atas `288c111`:

| Commit | Isi |
|---|---|
| `25f74dde78d0a196dead87c9f46ae2329375325b` | Persetujuan tampilan Jingren Gong dicatat |
| `7d6864e25bfe65076bcc1b7ecc4ada3237028783` | Survei lokasi Jingren Gong |
| `944e2ceab0db56875baf6b91eac199e92d8d956b` | Dunia kandidat dan survei Forbidden City |

Laporan ini berada di commit berikutnya. Sebuah commit tidak bisa memuat hash dirinya sendiri; hash itu terlihat di riwayat cabang.

**Hasil audit:** 0 berkas kanonis, ADR, atau blueprint JSON yang berubah; 0 berkas kode mod rilis; tidak ada berkas dunia, backup, rahasia, atau path pribadi di repositori.

## 6. Pengujian di klon bersih

| Pemeriksaan | Hasil |
|---|---|
| Uji Python | 387 lulus, di 20 kelompok |
| Validator paket | 466 pemeriksaan lulus |
| Validator usulan Stage 03 | Lulus |
| Uji di server Minecraft | 34 lulus |
| Jar mod | Sama dengan yang diuji di gim |

## 7. Konfirmasi

- **Belum ada konstruksi.** Tidak ada bangunan, medan, atau NPC di dunia kandidat.
- Danau, kanal, moat, dan Jingshan yang masih usulan **tidak diterapkan**.
- Data kanonis dan ADR Accepted tidak diubah.

## 8. Yang diminta dari pemilik

**Persetujuan untuk menetapkan dunia ini sebagai dunia produksi.** Persetujuan itu tidak termasuk izin membangun Jingren Gong, dan tidak menetapkan koordinatnya.
