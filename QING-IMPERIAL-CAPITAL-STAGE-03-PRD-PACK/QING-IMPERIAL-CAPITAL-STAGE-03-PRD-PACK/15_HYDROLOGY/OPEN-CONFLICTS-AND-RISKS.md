# Konflik dan risiko yang belum selesai

Status: **PROPOSED**. 23 Desember 2026, versi rekonsiliasi. Pemilik sudah memilih Sistem C sebagai dasar. Daftar terbaru ada di [laporan cadangan banjir](SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md) dan [laporan rancangan Sistem C](SYSTEM_C_FLOOD_RELIEF/SYSTEM-C-DESIGN-REPORT.md).

## Perlu keputusan pemilik

| # | Konflik | Saran |
|---|---|---|
| 1 | Sistem muka air | Sistem C. Sistem D hanya bila sungai kanonis dan air di hilir peta boleh turun ke Y 61. Lihat [perbandingan](SYSTEM_C_VS_D/C-VS-D-COMPARATIVE-REPORT.md) |
| 2 | Sungai Timur tidak punya arah, dan garisnya berhenti di dalam batas kota | Utara ke selatan; sambungkan kedua ujungnya lewat diff terpisah |
| 3 | Standar banjir | 100 mm dengan pintu tertutup; 200 mm hanya dengan pintu terbuka |
| 4 | Lima jembatan tidak bisa memenuhi ruang bebas 5 blok | Pengecualian untuk lantai rendah tanpa perahu |
| 5 | Dinding Jingshan di ADR-008 gagal pada daya dukung | Sudah direvisi menjadi dinding bertangga; penurunan dan survei tanah masih **BLOCKER** |
| 6 | Halaman Shouhuang belum punya drainase di ADR-008 | Tambahkan dua saluran tertutup |
| 7 | Kedalaman kompleks bawah tanah | Paling dalam Y 32; putuskan di ADR-004 |
| 8 | Arti "muka air Y": bidang atau lapisan blok | Tetapkan sebelum blueprint mana pun |
| 8b | `scripts/validate_pack.py` hanya menerima muka air Y 62, jadi Shichahai Y 63 dan reservoir Y 64 akan ditolak | Perluas aturan lewat persetujuan terpisah |

## Belum diselesaikan

| # | Masalah | Status |
|---|---|---|
| 9 | Moat terputus di Wumen. Alirannya terbukti, bentuknya belum diputuskan | `UNRESOLVED` |
| 10 | Dua jembatan di moat kota selatan tumpang tindih | `UNRESOLVED` |
| 11 | Tanggul reservoir Y 66 perlu survei dan jalur bila jebol | `UNRESOLVED` |
| 12 | Tanah alami di bawah Y 64 di sekitar kota | `UNRESOLVED` |
| 13 | Got jalan, sumur, dan pengumpul baru di titik yang jauh dari saluran | `UNRESOLVED` |
| 14 | Jalur Air Emas Dalam: 2.988 blok, padahal setara aslinya 3.360 | `UNRESOLVED` |
| 15 | Bentuk danau, Temple of Heaven, dan Altar Pertanian | `WORKING VALUE` |
| 16 | Catatan kanonis taman meminta kolam retensi; rancangan ini mengalirkannya ke Yuhe | `UNRESOLVED` |

## Risiko

| Risiko | Akibat | Penanganan |
|---|---|---|
| Pintu satu arah macet terbuka saat sungai Y 64 | 2,3 juta m³ air sungai masuk, kota tergenang sampai setinggi tanah | Pintu sorong cadangan di belakang setiap pintu |
| Hujan 200 mm saat pintu tertutup | Moat Y 64,02 dan genangan tipis di seluruh kota | Lantai dan ambang pintu masuk di Y 65 |
| Got jalan tersumbat | Sebagian besar jalan basah | Jalur perawatan dan jeruji |
| Lumpur, karena air bergerak sangat lambat | Kanal mendangkal | Jadwal pengerukan |
| Tanah lebih lemah daripada asumsi | Dinding gagal | Survei sebelum blueprint |
| Lapisan kedap bawah tanah rusak | Rembesan 100 kali lipat | Ruang periksa dan dua jalur angkat |

## Batas bukti
- Tidak ada yang diuji di Minecraft.
- Elevasi mutlak muka air asli tidak ditemukan, dan semua sumber sejarahnya sekunder.
- Hujan, debit, tanah, rembesan, dan kekasaran adalah asumsi.
