# ADR-018 — Letak Jingren Gong

- Status: **Accepted**, ditetapkan pemilik pada 25 Desember 2026. Berlaku hanya untuk letak dan ukuran area Jingren Gong
- Tanggal: 2026-12-25
- Pemilik keputusan: pemilik proyek
- Terkait: ADR-002 (lokasi Forbidden City), ADR-005 (sumbu), ADR-012 (pembulatan ke blok), blueprint Jingren Gong revisi 3

## Konteks
Titik ini sudah dihitung, disurvei di salinan dunia produksi, dan lulus gladi bersih lengkap. Statusnya selama itu masih kandidat.

## Keputusan
**(24009, −2359) adalah koordinat pusat aula utama Jingren Gong, bukan pusat geometris kompleks. Areanya 79 × 95 blok, dan blueprint revisi 3 menjadi acuan konstruksi.**

| Hal | Lokal ibu kota | Dunia |
|---|---|---|
| Blok pusat aula utama, titik yang ditetapkan | (2509, 2641) | **(24009, −2359)** |
| Area kerja, minimum inklusif | X 2470, Z 2593 | X 23970, Z −2407 |
| Area kerja, maksimum eksklusif | X 2549, Z 2688 | X 24049, Z −2312 |
| Halaman | Y 64 | Y 64 |
| Arah | Sejajar grid, gerbang di selatan | Sama |

**Arti kata "pusat", ditegaskan pemilik pada 25 Desember 2026.** Titik ini adalah blok pusat **aula utama**, sesuai blueprint revisi 3. Tengah geometris area 79 × 95 berada satu blok di utaranya, di Z −2360, karena halaman depan dan belakang tidak sama dalam. Arti menurut blueprint yang dipakai, sehingga area ini persis sama dengan yang sudah disurvei dan digladi.

### Yang ditetapkan dan yang tidak

| Hal | Status |
|---|---|
| Letak, ukuran area, tinggi halaman, dan arah Jingren Gong | `ACCEPTED` |
| Koordinat bangunan Forbidden City lain | Tidak berubah |
| 12 kotak rencana Gerbang Chengqian di lorong utara | Diselesaikan saat **gerbang itu** digambar. Jingren Gong tidak digeser |
| Pengecualian jarak 32 blok di dalam istana (konflik K5) | Tetap terbuka |
| Izin konstruksi di dunia produksi | **Tidak diberikan oleh keputusan ini** |

## Alasan dan bukti
- Lahannya rata di Y 64, tanpa air dan tanpa benturan.
- Dari 90 geseran kecil yang dihitung, tidak ada yang lebih baik di semua sisi.
- Gladi bersih di titik ini lulus, termasuk rollback.

## Akibat
- Bangunan tetangga menyesuaikan diri dengan area ini.
- Z −2407 sampai −2405 adalah tempat tembok tetangga, dan tidak disentuh saat membangun.
- `AXIS_ANGLE_COORDINATES.csv` memuat (24009, −2360) untuk Jingren Gong. Itu titik tengah garis peta dalam perbandingan sudut sumbu, bukan letak bangunan, sehingga tidak diubah.

## Data
Satu-satunya sumber angkanya adalah [`FORBIDDEN_CITY_PLACEMENT_MANIFEST.json`](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/08_DATA/FORBIDDEN_CITY_PLACEMENT_MANIFEST.json). Blueprint, survei, dan alat konstruksi membacanya dari sana.

`SITE_PLACEMENT_MASTER.json` dan registri lama **tidak diubah**. Keduanya masih memuat Forbidden City lama di (24000, 0), dan ADR-002 mensyaratkan paket migrasi tersendiri yang disetujui pemilik.

## Rollback
Beri keputusan ini status `Superseded`, tetapkan letak baru di manifest, lalu ulangi survei dan gladi bersih di titik baru. Setelah bangunan berdiri, letaknya hanya bisa berubah lewat rollback bangunan.

## Kriteria penerimaan
- Blueprint, manifest, dan laporan memuat angka yang sama; diperiksa oleh `test_jingren.py`.
- Koordinat tidak tersimpan di kode mod.

## Rujukan
- [Blueprint](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/09_BLUEPRINTS/JINGREN_GONG/JINGREN-GONG-BLUEPRINT.md)
- [Survei lokasi](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/09_BLUEPRINTS/JINGREN_GONG/SITE_SURVEY/JINGREN-GONG-SITE-FEASIBILITY-REPORT.md)
- [Gladi bersih](../../QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/09_BLUEPRINTS/JINGREN_GONG/REHEARSAL/JINGREN-GONG-FULL-REHEARSAL-REPORT.md)
