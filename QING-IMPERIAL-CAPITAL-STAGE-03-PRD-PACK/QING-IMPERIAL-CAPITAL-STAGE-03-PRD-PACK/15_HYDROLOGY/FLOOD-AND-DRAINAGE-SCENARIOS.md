# Skenario banjir, limpasan, dan daya tampung

Status: **PROPOSED**. Hitungan dengan asumsi, bukan ramalan banjir. Hasil ini belum memakai pengaman banjir; versi dengan pengaman ada di [laporan cadangan banjir](SYSTEM_C_RESERVE/FLOOD-RESERVE-REPORT.md), dan muka sungai yang dihitung ada di [audit akhir](SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md).

**Kesimpulan:** dengan pintu terbuka dan sungai normal, hujan 200 mm tertangani. Dengan semua pintu tertutup, hujan 100 mm sudah melewati Y 63, dan hujan 200 mm membuat air keluar ke tanah.

![Peta risiko](FLOOD-RISK-MAP.svg)

## 1. Hasil untuk sistem C

| Skenario | Danau dan moat | Moat kota | Kolam selatan | Moat di atas Y 63 | Batas Y 63 |
|---|---|---|---|---|---|
| 100 mm / 24 jam, pintu terbuka | 62,50 dan 62,30 | 62,11 | 62,09 | 0 jam | Terjaga |
| 200 mm / 24 jam, pintu terbuka | 62,50 dan 62,30 | 62,11 | 62,09 | 0 jam | Terjaga |
| 100 mm / 3 jam, pintu terbuka | 62,50 dan 62,30 | 62,11 | 62,09 | 0 jam | Terjaga |
| 200 mm / 6 jam, pintu terbuka | 62,50 dan 62,30 | 62,11 | 62,09 | 0 jam | Terjaga |
| **100 mm, semua pintu tertutup** | **63,43** | 63,43 | 62,73 | 26 jam | **Terlewati** |
| **200 mm, semua pintu tertutup** | **64,02** | 64,02 | 63,54 | 31 jam | **Terlewati, air ke tanah** |
| 100 mm, sungai Y 63 | 63,00 | 63,00 | 62,67 | 25 jam, kurang dari 1 cm | Tepat di batas |
| **200 mm, sungai Y 63** | **63,02** | 63,00 | 63,00 | 31 jam | **Terlewati tipis** |
| **100 mm, sungai Y 64** | **63,40** | 63,40 | 62,71 | 26 jam | **Terlewati** |
| **200 mm, sungai Y 64** | **64,00** | 64,00 | 63,41 | 31 jam | **Terlewati, setinggi tanah** |
| **200 mm, sungai naik ke Y 64 lalu surut** | **63,80** | 63,81 | 63,14 | 15 jam | **Terlewati** |
| **100 mm, sungai Y 64, pintu macet terbuka** | **64,00** | 64,00 | 64,00 | 41 jam | **Terlewati**; 2,3 juta m³ air sungai masuk |

**Draf pertama menulis 62,78 dan 63,55 untuk kasus pintu tertutup. Angka itu terlalu rendah dan tidak berlaku lagi.**

## 2. Penanganan yang diuji, semua pintu tertutup

| Tindakan | 100 mm | 200 mm |
|---|---|---|
| Tanpa tindakan | 63,43 | 64,02 |
| Pelimpah darurat W22 | 63,19 | Tidak diuji |
| Pasokan dihentikan, tingkat bawah diturunkan paling banyak 0,3 | 63,13 | 64,01 |
| **Semuanya** | **62,91** | **63,85** |

- Hujan 100 mm bisa ditahan di bawah Y 63 di danau dan moat istana. Moat kota dan Shichahai mencapai 63,03.
- Hujan 200 mm dengan semua pintu tertutup **tidak bisa** ditahan tanpa kolam baru yang sangat luas.
- Menurunkan danau harus selesai sebelum sungai naik. Tanpa pompa, air tidak bisa turun di bawah muka sungai Y 62, dan hitungan ini sudah memperhitungkannya.

Perbandingan dengan sistem D pada skenario yang sama: [laporan C dan D](SYSTEM_C_VS_D/C-VS-D-COMPARATIVE-REPORT.md).

## 3. Daya tampung, ribu m³

| Kelompok | Luas, ribu m² | A sampai Y 63 | **C sampai Y 63** | C sampai Y 64 | D sampai Y 63 |
|---|---|---|---|---|---|
| Shichahai | 263 | 263 | **0** | 263 | 0 |
| Danau kekaisaran | 498 | 498 | **249** | 748 | 498 |
| Moat istana dan Air Emas Dalam | 506 | 506 | **381** | 887 | 597 |
| Air Emas Luar, Yuhe, taman, kanal | 170 | 170 | **143** | 313 | 231 |
| Moat kota | 349 | 349 | **314** | 662 | 523 |
| Drainase dan kolam selatan | 888 | 888 | **799** | 1.686 | 1.553 |
| Irigasi | 155 | 155 | **139** | 294 | 279 |
| **Jumlah** | **2.829** | **2.829** | **2.025** | **4.853** | **3.681** |

Limpasan hujan 100 mm adalah 2,47 juta m³, ditambah 0,30 juta m³ yang jatuh langsung ke air.

## 4. Jalan dan bangunan
- Di tanah yang rata, genangan paling dalam sekitar **5 cm**, dan paling lama lebih dari 30 jam.
- Titik yang basah pada hujan 100 mm walau semuanya bekerja: sudut timur laut Forbidden City, tengah Outer City, dan Perluasan Selatan, serta dua titik kecil di barat Inner City. Semuanya jauh dari saluran dan memerlukan got pengumpul baru.
- Dengan got jalan tersumbat, 69–85% luas istana, Inner City, dan Outer City basah lebih dari 2 cm.
- Bangunan dengan lantai Y 65 ke atas tetap kering di semua skenario. Pintu masuk yang rata dengan tanah Y 64 bisa kemasukan air.
- **Risiko terbesar belum tergambar.** Data kanonis membolehkan tanah alami serendah Y 60. Setiap cekungan di bawah muka air banjir bisa tergenang beberapa blok, bukan beberapa sentimeter.

## 5. Asumsi dan batas
- Limpasan: istana 80%, Imperial dan Inner City 75%, Outer City 65%, perluasan 35%. Got jalan 50 mm per jam di kota dan 10 di luar.
- Debit puncak limpasan pada 200 mm / 6 jam sekitar 458 m³/detik, lebih besar daripada kemampuan sungai. Skenario pintu terbuka dengan sungai tetap Y 62 karena itu **terlalu optimistis**. Kasus sungai naik lalu surut lebih mendekati kenyataan.
- Tembok kota menahan aliran di tanah; gerbang tidak dihitung sebagai jalan air.
- Neraca air menutup di semua skenario. Grid 100, 50, dan 25 blok memberi muka air yang sama dalam 1 cm.

Data: [FLOOD_SCENARIOS.csv](FLOOD_SCENARIOS.csv), [STORAGE_CAPACITY.csv](STORAGE_CAPACITY.csv), [OUTLET_CAPACITY.csv](OUTLET_CAPACITY.csv), [RIVER_LEVELS.csv](RIVER_LEVELS.csv).
