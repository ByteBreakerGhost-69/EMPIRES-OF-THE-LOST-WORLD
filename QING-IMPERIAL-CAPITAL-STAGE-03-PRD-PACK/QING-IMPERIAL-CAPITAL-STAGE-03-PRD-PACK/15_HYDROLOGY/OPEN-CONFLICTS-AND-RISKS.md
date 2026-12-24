# Konflik dan risiko yang belum selesai

Status: **PROPOSED**. 23 Desember 2026, versi rekonsiliasi. Pemilik sudah memilih Sistem C sebagai dasar. **Yang terbaru: [audit akhir ADR-007](SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md), hasilnya REQUIRES REVISION.** Daftar sebelumnya ada di [laporan cadangan banjir](SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md) dan [laporan rancangan Sistem C](SYSTEM_C_FLOOD_RELIEF/SYSTEM-C-DESIGN-REPORT.md).

## Perlu keputusan pemilik

| # | Konflik | Saran |
|---|---|---|
| 1 | Sistem muka air | Sistem C. Sistem D hanya bila sungai kanonis dan air di hilir peta boleh turun ke Y 61. Lihat [perbandingan](SYSTEM_C_VS_D/C-VS-D-COMPARATIVE-REPORT.md) |
| 2 | Sungai Timur tidak punya arah, dan garisnya berhenti di dalam batas kota | Utara ke selatan; sambungkan kedua ujungnya lewat diff terpisah |
| 3 | Standar banjir | **200 mm dalam 24 jam**, juga dengan semua pintu tertutup, menurut arahan pemilik setelah perbandingan C dan D. Saran lama, 100 mm dengan pintu tertutup, tidak berlaku lagi. Durasi 6 jam dan jarak antarbadai belum diputuskan |
| 3b | X2, klep O1–O3, serta W24, W27, dan W28 | `MITIGATED IN PROPOSED REVISION — PENDING OWNER REVIEW`. Lihat [revisi 1](SYSTEM_C_REVISION_1/REVISION-REPORT.md) |
| 3c | **BLOCKER ADR-007 yang terbuka:** hujan 200 mm dalam 6 jam, badai kedua, katup sungai dan redundansinya, kapasitas Sungai Timur dan pengalihan banjirnya | Keputusan pemilik; lihat audit akhir, bagian 13 |
| 3d | Debit Sungai Timur | **Ditetapkan pemilik, 24 Desember 2026:** normal 15 dan puncak 250 m³/detik; uji Sungai Y 64 tetap wajib. Lihat [laporan debit](EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md) |
| 3e | Banjir di atas 250 m³/detik dan batas luar peta | Alternatif D direkomendasikan, **belum disahkan**. Lahan 121,0 km² (luas bersih tepat 120,995: tampungan 109,780, koridor dan jalur limpasan 11,215) **dicadangkan sementara oleh pemilik**, hanya di dunia Java ([proposal](FLOOD_RESERVATION_PROPOSAL/FLOOD-RESERVATION-PROPOSAL.md)). Patokan survei diterima pemilik: tanah tampungan paling banyak 1 blok di atas andaian. Masih terbuka: surveinya sendiri, dua skenario wajib, pengesahan [penerima di hilir](SOUTHERN_RECEIVER/SOUTHERN-RECEIVER-PROPOSAL.md), dan batas Bedrock. Lihat [studi pengalihan](EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md) |
| 3f | Lahan pengalihan berpotensi berbenturan dengan rencana 24–36 permukiman Java yang belum punya koordinat | Rencananya tetap utuh. Penempatan final ditunda di 210,68 km²; calon lokasi boleh dicari di 39,32 km² |
| 3g | Penerima hilir memakai 53,8 km² dari lahan calon permukiman di barat daya | **Dicadangkan sementara oleh pemilik**, terpisah dari 121,0 km². Lahan ambang masuk, 3,33 km², juga dicadangkan tersendiri. Jumlah ketiga reservasi tepat 178,075 km², dibulatkan 178,1. Lihat [proposal](SOUTHERN_RECEIVER/SOUTHERN-RECEIVER-PROPOSAL.md) |
| 3h | Aliran normal Sungai Timur tidak bisa berakhir di dalam dunia Java | **Diputuskan pemilik:** batas keluar terkendali 17 m³/detik, yaitu 15 dari Sungai Timur dan 2 dari drainase kota. Penumpukan normal di penerima berhenti selama hilir eksternal sekitar Y 62,05 atau lebih rendah |
| 3i | Hilir eksternal di atas sekitar Y 62,05 mengurangi aliran keluar; pada Y 62,5 berhenti | Penerima penuh sampai Y 63 dalam 104 hari dari keadaan kosong, atau 43 hari sesudah banjir. Sistem eksternal tidak ada datanya |
| 3j | Batas 17 m³/detik dan kegagalan hulu total | Moat 63,03, bukan 62,92. Pembukaan darurat diterima sebagai usulan, bukan izin operasi. **Tetap BLOCKER:** sungai di kota meluap 63 jam dan tujuan pembuangan belum terbukti |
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
| Hujan 200 mm saat pintu tertutup | Tanpa pengaman: moat Y 64,02. Dengan pengaman: 62,62 | Pengaman banjir; lantai dan ambang pintu masuk di Y 65 |
| Rancangan lama: pintu X2 tidak terbuka saat badai | Moat 63,50 | Revisi 1: sambungan terbuka tanpa pintu |
| Rancangan lama: klep pelimpah O1–O3 macet atau bocor | Moat 63,38–63,47 | Revisi 1: ketiganya dihapus |
| Katup W21 macet, X2 terbuka | Air sungai ke arah istana, 80 m³/detik; 64,00 tanpa cadangan | Dua katup berurutan; balok penutup hanya mengulur waktu |
| Kelima mulut sungai tertutup pada badai kedua | Moat 63,32 tanpa O1–O3 | Pintu sorong W17 dan W21 terbuka sebagai keadaan biasa |
| Moat kota timur laut tersumbat penuh | Moat 63,13 | Jeruji, pemeriksaan sebelum musim hujan |
| Debit sungai di atas 99 m³/detik sesudah badai | Petak utara tidak bisa dikosongkan lewat W27 | Debit normal 15 memenuhi syarat; W27 menunggu sungai surut |
| Sungai melewati kapasitasnya, 231 sampai 365 m³/detik | Luapan mulai di ujung utara; pada Y 64,3 seluruh kota tergenang 29 cm | Puncak rancangan 250; sisanya dialihkan di luar peta |
| Pengalihan banjir 2.200 di luar peta gagal | 130,5 juta m³ dalam 42 jam, atau 156,8 dalam 168 jam, harus pergi ke timur; bila tidak bisa, seluruh kota terendam | Alternatif D sebagai rekomendasi; kegagalan total belum teratasi |
| Puncak sungai bersamaan dengan hujan 6 jam | Moat 63,11 | Selang waktunya asumsi; tetap BLOCKER |
| Got jalan tersumbat | Sebagian besar jalan basah | Jalur perawatan dan jeruji |
| Lumpur, karena air bergerak sangat lambat | Kanal mendangkal | Jadwal pengerukan |
| Tanah lebih lemah daripada asumsi | Dinding gagal | Survei sebelum blueprint |
| Lapisan kedap bawah tanah rusak | Rembesan 100 kali lipat | Ruang periksa dan dua jalur angkat |

## Batas bukti
- Tidak ada yang diuji di Minecraft.
- Elevasi mutlak muka air asli tidak ditemukan, dan semua sumber sejarahnya sekunder.
- Hujan, debit, tanah, rembesan, dan kekasaran adalah asumsi.
