# ADR-015 — Batas selatan Inner City

- Status: **Proposed**. Z 5483 adalah kandidat utama; belum disetujui dan belum kanonis
- Tanggal: 2026-12-23, direvisi pada hari yang sama setelah audit
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 02, 08, 14; ADR-001, ADR-002, ADR-005, ADR-016, ADR-017

## Konteks
Batas ini menentukan letak Zhengyangmen, panjang jalur upacara, dan pembagian seluruh kota. Istana diperbesar (ADR-001) dan Vault lama tetap di tempatnya, sehingga Duanmen dan Tian'anmen harus berada di selatan Vault. Sumbu utama sudah ditetapkan 2,2° (ADR-005), dan istana lama serta tembok luar lama sudah diarsipkan.

## Definisi
**Garis batas adalah muka dalam (utara) tembok selatan Inner City.** Baris terakhir Inner City adalah Z − 1. Tembok dan badan gerbang berdiri di selatan garis, jadi tebal tembok bisa diputuskan kemudian tanpa menggeser batas. Koordinat lokal: +X timur, +Z selatan; dunia = X + 21500, Z − 5000.

## Pilihan yang dipertimbangkan

| | **A. Z 5483 (kandidat utama)** | B. Z 4550 | B2. Z 4514, versi utara terbaik |
|---|---|---|---|
| Plaza Tian'anmen – Zhengyangmen | 1.003 blok | 106 blok | 70 blok |
| Plaza T dan Daqingmen | Muat | Tidak muat | Tidak muat |
| Lebar dibanding kedalaman Inner City; survei 1,24 | 0,94 | 1,22 | 1,24 |
| Letak istana dari utara; survei 0,64 | 0,40 | 0,52 | 0,52 |
| Luas Inner City | 15,7 juta blok² | 12,1 juta | 12,0 juta |
| Luas Perluasan Selatan | 12,7 juta blok² | 17,2 juta | 17,4 juta |
| Tumpang tindih setelah ADR-016/017 | **3** | 12 | 8 |
| Situs lama terpotong tembok kota | **0** | 5 | 3 |
| Panjang tembok Inner City | 15.866 | 14.000 | 13.928 |
| Target 5.000 × 10.000 | Terpenuhi | Terpenuhi | Terpenuhi |

Untuk semua pilihan, Outer City diberi kedalaman 1.767 blok dan aturan pengukurannya sama. Draf sebelumnya menulis 39 blok untuk plaza pilihan B; angka itu memakai aturan gerbang yang berbeda dan dikoreksi menjadi 106.

## Usulan keputusan
**Pilihan A, Z 5483 (dunia Z 483),** dengan zona berikut:

| Zona | X | Z | Luas (blok²) |
|---|---|---|---:|
| Perluasan Utara | 100–4900 | 100–1400 | 6.240.000 |
| Inner City | 600–4450 | 1400–5483 | 15.719.550 |
| Perluasan Barat / Timur | 100–600 / 4450–4900 | 1400–5483 | 2.041.500 / 1.837.350 |
| Outer City | 400–4540 | 5483–7250 | 7.315.380 |
| Penghubung Barat / Timur | 100–400 / 4540–4900 | 5483–7250 | 530.100 / 636.120 |
| Perluasan Selatan | 100–4900 | 7250–9900 | 12.720.000 |

**Syarat yang melekat:**
1. Letak batas, kedalaman, dan jarak antargerbang berlabel `EXPANDED_CANON`. Hanya susunan dan urutannya yang rekonstruksi historis.
2. Gerbang di tembok utara, barat, dan timur ditempatkan sebelum zona perluasan dirancang.
3. Jalan lama yang terpotong tembok diselesaikan lewat ADR jalan.
4. Barbikan Zhengyangmen memakai skala kota. Skala istana tidak muat.
5. Keputusan ditinjau ulang bila parcel Administrasi atau History Hall dipindahkan.

## Alasan dan bukti
- **Ruang.** Dengan parcel lama tetap, garis yang berjarak 32 blok dari semuanya dan bebas dari jalan silang lama hanya Z 5483–5577 (dan celah sempit Z 5627–5632). Nilai paling utara dipilih karena paling dekat dengan proporsi historis.
- **Asal angka.** 5483 = 5451 + 32, tepi selatan Administrasi dan History Hall ditambah jarak aman. Ini **bukan** angka dari peta sejarah.
- **Jalur upacara.** Urutan pada peta 1747–1776 hanya muat pada pilihan A.
- **Proporsi.** Pilihan B lebih setia pada survei Uno (2008). Pilihan A sengaja melepas kesetiaan itu demi plaza dan parcel yang utuh.
- **Kepastian.** Selisih kedua pilihan 933 blok, jauh di atas ketidakpastian peta sekitar 80–125 blok.

![Batas ibu kota](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/11_MAP_GEOREFERENCE/INNER-CITY-BOUNDARY-TOPDOWN.svg)

![Perbandingan](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/11_MAP_GEOREFERENCE/INNER-CITY-BOUNDARY-COMPARISON.svg)

## Akibat
- Zhengyangmen berpusat di (2473, 5501), dan Yongdingmen di (2541, 7265). Keduanya berada di sumbu 2,2°; arah badannya belum diputuskan.
- Tembok Inner City 13% lebih panjang daripada pilihan B, dan luas yang harus diisi 30% lebih besar.
- Perluasan Selatan 26% lebih kecil daripada pilihan B.
- Empat jalan lama melintasi tembok tanpa gerbang: lingkar barat, lingkar timur, akses Administrasi, dan lingkar utara. Jalan upacara selatan bertemu Zhengyangmen tetapi tidak lurus dengan bukaannya.
- Masih tersisa: jalan Qianmen dengan Pasar, dan kawasan Temple of Heaven dengan Pasar serta Permukiman Timur.

## Yang tidak diputuskan di sini
Tebal tembok, enam gerbang lain Inner City, parit luar kota, letak altar, rute jalan, arah badan gerbang, dan status Kandidat C.

## Migrasi dan rollback
Tidak ada data kanonis yang berubah. Bila disetujui, zona ini masuk ke file usulan Stage 03 lebih dulu, bukan ke master JSON. Rollback: kembali ke `ZONE_LAYOUT.csv` asli, yang tetap disimpan.

## Kriteria penerimaan
- Zona menutup 47.040.000 blok² tanpa tumpang tindih, dengan margin 100 blok di tepi.
- Tidak ada situs yang dipertahankan terpotong tembok kota.
- Pusat gerbang di poros berjarak paling jauh 1 blok dari garis 2,2°.
- Label `EXPANDED_CANON` tercatat di data dan teks.

## Rujukan
- `11_MAP_GEOREFERENCE/INNER_CITY_BOUNDARY_AUDIT_REPORT.md`, `inner_city_boundary_audit.py`, `INNER_CITY_BOUNDARY_ZONES.csv`, `INNER_CITY_BOUNDARY_GATES.csv`
- `11_MAP_GEOREFERENCE/CAPITAL_S2_IMPACT_REPORT.md`
- Uno Takao (2008), https://doi.org/10.15055/00005195
