# ADR-015 — Batas selatan Inner City

- Status: **Accepted**, pilihan A (Z 5483), disetujui pemilik pada 23 Desember 2026. Berlaku hanya untuk garis batas selatan Inner City dan selama syarat di bagian Keputusan terpenuhi
- Riwayat: Proposed, direvisi setelah audit, lalu Accepted; semuanya 23 Desember 2026
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 02, 08, 14; ADR-001, ADR-002, ADR-005, ADR-016, ADR-017

## Konteks
Batas ini menentukan letak Zhengyangmen, panjang jalur upacara, dan pembagian seluruh kota. Istana diperbesar (ADR-001) dan Vault lama tetap di tempatnya, sehingga Duanmen dan Tian'anmen harus berada di selatan Vault. Sumbu utama sudah ditetapkan 2,2° (ADR-005), dan istana lama serta tembok luar lama sudah diarsipkan.

## Definisi dan koordinat
**Garis batas adalah muka dalam (utara) tembok selatan Inner City.** Tembok dan badan gerbang berdiri di selatan garis, jadi tebal tembok bisa diputuskan kemudian tanpa menggeser batas.

| | Lokal | Dunia |
|---|---:|---:|
| Baris terakhir Inner City | Z 5482 | Z 482 |
| **Garis batas, baris pertama tembok** | **Z 5483** | **Z 483** |

**Transformasi:** `X dunia = X lokal + 21500` dan `Z dunia = Z lokal − 5000`, jadi 5483 − 5000 = 483. Sumbu +X ke timur, +Z ke selatan, dan utara = −Z. Batas memakai minimum inklusif dan maksimum eksklusif. Transformasi ini berasal dari paket Stage 03 dan belum menjadi data kanonis.

## Pilihan yang dipertimbangkan

| | **A. Z 5483 (dipilih)** | B. Z 4550 (ditolak) | B2. Z 4514, versi utara terbaik (ditolak) |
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

**Z 4550 disimpan sebagai alternatif historis yang ditolak.** Proporsinya lebih dekat ke survei, tetapi temboknya memotong lima parcel dan plaza upacara tidak muat. Seluruh analisisnya tetap ada di laporan audit dan tidak boleh dihapus.

## Keputusan
**Batas selatan Inner City ditetapkan di Z lokal 5483, setara Z dunia 483, sebagai muka dalam tembok selatan.**

**Dasarnya** adalah dua parcel yang dipertahankan, Administrasi dan History Hall. Tepi selatan keduanya berada di Z lokal 5451 (dunia 451). Ditambah margin 32 blok, hasilnya 5483.

**Syarat berlaku:** keputusan ini hanya berlaku selama kedua parcel tidak dipindahkan. Bila posisi atau ukuran salah satunya berubah, **ADR-015 wajib dibuka kembali**.

### Yang disetujui dan yang tidak

| Hal | Status |
|---|---|
| Letak dan definisi garis batas selatan Inner City | `ACCEPTED` |
| Batas zona lain (Z 1400, X 600 dan 4450, Z 7250, dan seterusnya) serta luas zona | `PROPOSED`, angka kerja |
| Tebal, tinggi, dan bentuk tembok kota | `UNRESOLVED` |
| Letak, ukuran, dan arah badan semua gerbang | `PROPOSED` atau `UNRESOLVED` |
| Rute jalan, parit luar kota, dan geometri distrik | `UNRESOLVED` |

- Garis di Z tetap berarti batas ini lurus timur–barat. Sudut 2,2° dari ADR-005 **tidak** memutar tembok kota atau bangunan mana pun.
- Letak batas dan jarak antargerbang adalah ekspansi desain (`EXPANDED_CANON`). Hanya susunan dan urutannya yang rekonstruksi historis.
- History Hall, Imperial Vault, keenam distrik, dan bangunan lama lain tidak dipindahkan.

### Zona kerja yang mengikuti batas ini

| Zona | X | Z | Luas (blok²) |
|---|---|---|---:|
| Perluasan Utara | 100–4900 | 100–1400 | 6.240.000 |
| Inner City | 600–4450 | 1400–5483 | 15.719.550 |
| Perluasan Barat / Timur | 100–600 / 4450–4900 | 1400–5483 | 2.041.500 / 1.837.350 |
| Outer City | 400–4540 | 5483–7250 | 7.315.380 |
| Penghubung Barat / Timur | 100–400 / 4540–4900 | 5483–7250 | 530.100 / 636.120 |
| Perluasan Selatan | 100–4900 | 7250–9900 | 12.720.000 |

## Alasan dan bukti
- **Ruang.** Dengan parcel lama tetap, garis yang berjarak 32 blok dari semuanya dan bebas dari jalan silang lama hanya Z 5483–5577 (dan celah sempit Z 5627–5632). Nilai paling utara dipilih karena paling dekat dengan proporsi historis.
- **Asal angka.** 5483 = 5451 + 32, tepi selatan Administrasi dan History Hall ditambah jarak aman. Ini **bukan** angka dari peta sejarah.
- **Jalur upacara.** Urutan pada peta 1747–1776 hanya muat pada pilihan A.
- **Proporsi.** Pilihan B lebih setia pada survei Uno (2008). Pilihan A sengaja melepas kesetiaan itu demi plaza dan parcel yang utuh.
- **Kepastian.** Selisih kedua pilihan 933 blok, jauh di atas ketidakpastian peta sekitar 80–125 blok.

![Batas ibu kota](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/11_MAP_GEOREFERENCE/INNER-CITY-BOUNDARY-TOPDOWN.svg)

![Perbandingan](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/11_MAP_GEOREFERENCE/INNER-CITY-BOUNDARY-COMPARISON.svg)

## Akibat
- Dengan sumbu 2,2°, letak kerja pusat Zhengyangmen adalah (2473, 5501) dan Yongdingmen (2541, 7265).
- Tembok Inner City 13% lebih panjang daripada pilihan B, dan luas yang harus diisi 30% lebih besar.
- Perluasan Selatan 26% lebih kecil daripada pilihan B.

## Pekerjaan yang belum terselesaikan
Penerimaan ADR ini tidak menyelesaikan satu pun hal berikut.

| No. | Pekerjaan | Keadaan |
|---:|---|---|
| 1 | Tumpang tindih: jalan Qianmen dengan Pasar | `UNRESOLVED` |
| 2 | Tumpang tindih: kawasan Temple of Heaven dengan Pasar | `UNRESOLVED` |
| 3 | Tumpang tindih: kawasan Temple of Heaven dengan Permukiman Timur | `UNRESOLVED` |
| 4 | Jalan lingkar barat (X 560) terpotong tembok selatan | `UNRESOLVED` |
| 5 | Jalan lingkar timur (X 4440) terpotong tembok selatan | `UNRESOLVED` |
| 6 | Akses Administrasi (X 1150) terpotong tembok selatan | `UNRESOLVED` |
| 7 | Jalan lingkar utara (Z 3465) terpotong tembok barat | `UNRESOLVED` |
| 8 | Gerbang sisi kota: tembok utara, barat, dan timur belum punya gerbang | `UNRESOLVED` |
| 9 | Barbikan Zhengyangmen: sekitar 80 blok pada skala kota muat; 226 blok pada skala istana tidak | `UNRESOLVED` |
| 10 | Letak dan luas Temple of Heaven serta Altar of Agriculture | `UNRESOLVED` |
| 11 | Jalan upacara selatan lama tidak lurus dengan bukaan Zhengyangmen | `UNRESOLVED` |

Kandidat C tetap `PROVISIONAL` (ADR-002).

## Migrasi dan rollback
Tidak ada data kanonis, parcel, atau blueprint yang berubah karena keputusan ini. File usulan Stage 03, termasuk `ZONE_LAYOUT.csv` dan `CAPITAL_MASTERPLAN_PROPOSAL.json`, masih memakai batas lama dan hanya diselaraskan dengan persetujuan terpisah. Rollback: `git revert` commit penerimaan, lalu ubah status menjadi `Superseded`.

## Kriteria penerimaan
- Muka dalam tembok selatan berada di Z lokal 5483, dan tidak ada bagian tembok di utaranya.
- Jarak dari garis ke parcel Administrasi dan History Hall minimal 32 blok.
- Zona menutup 47.040.000 blok² tanpa tumpang tindih, dengan margin 100 blok di tepi.
- Tidak ada situs yang dipertahankan terpotong tembok kota.
- Pusat gerbang di poros berjarak paling jauh 1 blok dari garis 2,2°.
- Label `EXPANDED_CANON` tercatat di data dan teks.

## Rujukan
- `11_MAP_GEOREFERENCE/INNER_CITY_BOUNDARY_AUDIT_REPORT.md`, `inner_city_boundary_audit.py`, `INNER_CITY_BOUNDARY_ZONES.csv`, `INNER_CITY_BOUNDARY_GATES.csv`
- `11_MAP_GEOREFERENCE/CAPITAL_S2_IMPACT_REPORT.md`
- Uno Takao (2008), https://doi.org/10.15055/00005195
