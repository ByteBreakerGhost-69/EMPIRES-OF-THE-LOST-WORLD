# Rencana induk hidrologi ibu kota Qing

Status: **PROPOSED**. 23 Desember 2026, versi rekonsiliasi. Dasar draf [ADR-007](../../../docs/decisions/ADR-007-CAPITAL-HYDROLOGY.md).

Air masuk di barat laut dan turun bertahap ke Sungai Timur. Kota tidak memakai satu muka air yang sama. Yang belum pasti adalah arah sungai di data kanonis, mutu tanah, dan perilaku air di Minecraft.

![Peta](CAPITAL-WATER-MAP.svg)

## Dokumen
- **[Sistem C revisi 1](SYSTEM_C_REVISION_1/REVISION-REPORT.md)**, rancangan draf yang terbaru
- **[Debit dan luapan Sungai Timur](EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md)**, dengan keputusan pemilik
- **[Pengalihan banjir ekstrem dan batas luar peta](EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md)**, rekomendasi rancangan
- **[Penerima air di hilir dan batas keluar terkendali](SOUTHERN_RECEIVER/SOUTHERN-RECEIVER-PROPOSAL.md)**, proposal
- **[Audit akhir dan kesiapan ADR-007](SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md): REQUIRES REVISION**
- [Cadangan banjir yang diperbesar](SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md), rancangan yang diaudit
- [Rancangan Sistem C dan pengaman banjir pertama](SYSTEM_C_FLOOD_RELIEF/SYSTEM-C-DESIGN-REPORT.md)
- [Perbandingan Sistem C dan D](SYSTEM_C_VS_D/C-VS-D-COMPARATIVE-REPORT.md)
- [Sistem muka air, arah sungai, dan bukti aliran](WATER-LEVEL-COMPARISON.md)
- [Rencana moat dan kanal](MOAT-AND-CANAL-ENGINEERING-PLAN.md)
- [Skenario banjir dan daya tampung](FLOOD-AND-DRAINAGE-SCENARIOS.md)
- [Audit lima jembatan](FIVE-BRIDGE-AUDIT.md)
- [Drainase Jingshan](JINGSHAN-DRAINAGE-PLAN.md) dan [dinding penahannya](RETAINING-WALL-HYDROLOGY-ASSESSMENT.md)
- [Pembuangan air bawah tanah](UNDERGROUND-DRAINAGE-OPTIONS.md)
- [Konflik dan risiko](OPEN-CONFLICTS-AND-RISKS.md)

## Susunan jaringan

| Bagian | Isi | Fungsi |
|---|---|---|
| Sumber | Masukan simulasi di tepi barat (W01) | Menggantikan Yuquan dan Changhe di luar peta |
| Penampungan | Reservoir Barat Laut, 300 × 460, Y 64 | Mengendapkan air dan menjaga pasokan |
| Tingkat atas, Y 63 | Jishuitan, Houhai, Qianhai | Membagi air ke danau istana dan Yuhe |
| Tingkat bawah, Y 62 | Danau istana, moat, Air Emas, Yuhe, moat kota | Air upacara, pertahanan, dan pembuangan hujan |
| Ladang | I01, I02, I03 | Pengairan Perluasan Utara dan Selatan |
| Air kotor | D01–D06 dan kolam selatan 900 × 850 | Diendapkan sebelum ke sungai |
| Banjir | X2 terbuka, W22, W25, W26, tiga padang kering, dan saluran pengosongan W24, W27, W28 | [Revisi 1](SYSTEM_C_REVISION_1/REVISION-REPORT.md). Daftar rancangan lama: [FINAL_LINKS.csv](SYSTEM_C_FINAL_REVIEW/FINAL_LINKS.csv) |

Rincian jaringan normal ada di [WATER_REGISTER.csv](WATER_REGISTER.csv). Untuk pengaman banjir, pakai daftar akhir; register itu masih memuat W22 yang lama.

## Fakta, asumsi, dan usulan

| | Isi |
|---|---|
| **Fakta dari sumber sekunder** | Urutan aliran: parit utara, Tielingzha, Shichahai, Sanhaizha, Beihai, Shuangpaiguanzha, moat, lalu Changpu dan Tonghui |
| | Pintu Chengqing atas berada di Jembatan Wanning; ruas sampai pintu bawah turun sekitar 2 m |
| | Kota miring dari barat laut ke tenggara; tanah istana turun dari 46,05 m ke 44,28 m |
| **Keputusan pemilik** | Debit Sungai Timur: normal 15 dan puncak 250 m³/detik |
| **Asumsi desain** | Pasokan kota 2 m³/detik, bentuk gelombang banjir, kekasaran, penguapan 5 mm dan rembesan 2 mm per hari, bentuk kotak danau |
| **Usulan proyek** | Reservoir bertanggul, sekat moat di Shenwumen, irigasi, kolam selatan, pelimpah darurat, buangan ke Sungai Timur |

Elevasi mutlak muka air danau dan moat yang asli **tidak ditemukan**. Selisih antartingkat di sini adalah rancangan, bukan rekonstruksi.

## Perputaran air
Moat istana berganti air dalam 55 hari di sisi barat dan 94 hari di sisi timur, danau istana dalam 20–48 hari, dan kolam selatan dalam 286 hari. Kecepatan airnya hanya beberapa milimeter per detik, jadi lumpur akan mengendap dan pengerukan harus direncanakan. Data: [WATER_TURNOVER.csv](WATER_TURNOVER.csv).

## Sumur
Istana asli punya 72 sumur. Letaknya di proyek `UNRESOLVED`. Usulan: dasar sumur Y 56, air Y 58, dan jarak dari saluran kotor paling sedikit 32 blok (asumsi).

## Sumber
- Beijing News, 29 Juli 2026: https://c.m.163.com/news/a/L30ECUST0512D3VJ.html
- Beijing Daily, 5 Desember 2026: https://news.bjd.com.cn/2026/12/05/12055638.shtml
- Beijing Daily, 14 Maret 2023: https://news.sina.cn/2023-03-14/detail-imykvqxv8342110.d.html
- Deng Hui, 2023: https://sxyk.henu.edu.cn/info/1014/3746.htm
- The Paper, 2016: https://www.thepaper.cn/newsDetail_forward_1503957
- Beijing Daily, 2021: https://xinwen.bjd.com.cn/content/s61c3d215e4b07de68788b5bb.html
- Pompa rantai: https://en.wikipedia.org/wiki/Chain_pump

Naskah Museum Istana tentang drainase tidak bisa dibaca saat studi ini dibuat.
